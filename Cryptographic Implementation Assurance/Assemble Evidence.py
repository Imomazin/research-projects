"""Reconstruct the frozen record-level evidence corpus from archived API responses."""
from pathlib import Path
from collections import defaultdict
import csv, hashlib, json, zipfile
ROOT=Path(__file__).resolve().parent
START='2010-01-01'; END='2026-12-31'
QUERIES={'NVD ElGamal.json':'elgamal','NVD El Gamal.json':'el_gamal','NVD OpenPGP.json':'openpgp','NVD Diffie Hellman.json':'diffie_hellman'}
def write_csv(name, rows, fields=None):
 path=ROOT/'Data'/name;path.parent.mkdir(exist_ok=True)
 with path.open('w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=fields or list(rows[0]));w.writeheader();w.writerows(rows)
def select_cvss(c):
 # Prefer CVSS 3.1 over 3.0; within selected version prefer NVD, then Primary, then lexicographic source.
 for key in ('cvssMetricV31','cvssMetricV30'):
  values=c.get('metrics',{}).get(key,[])
  if values:
   v=sorted(values,key=lambda a:(a.get('source')!='nvd@nist.gov',a.get('type')!='Primary',a.get('source',''),a.get('cvssData',{}).get('vectorString','')))[0]
   m=v['cvssData']
   return m.get('version'),m.get('baseScore'),m.get('baseSeverity'),v.get('source'),v.get('type')
 return '', '', '', '', ''
def main():
 source=ROOT/'Sources'
 manifest=list(csv.DictReader((source/'Source Manifest.csv').open(encoding='utf-8')))
 with zipfile.ZipFile(source/'Frozen Source Records.zip') as z:
  archive={}
  for row in manifest:
   raw=z.read(row['archive_member'])
   assert len(raw)==int(row['bytes']) and hashlib.sha256(raw).hexdigest()==row['sha256']
   archive[row['archive_member']]=json.loads(raw)
 records={};membership=defaultdict(set);rawhits=[]
 for name,query in QUERIES.items():
  response=archive[name]; assert response['startIndex']==0 and response['totalResults']==len(response['vulnerabilities']),f'incomplete query {name}'
  for item in response['vulnerabilities']:
   c=item['cve']; cid=c['id']; membership[cid].add(query)
   rawhits.append(dict(cve_id=cid,query=query,published=c['published'][:10]))
   if cid not in records or c['lastModified']>records[cid]['lastModified']:records[cid]=c
 keyword_ids=set(records)
 comparator=archive['NVD comparator.json']['vulnerabilities'][0]['cve']
 if comparator['id'] not in records:records[comparator['id']]=comparator
 membership[comparator['id']].add('preselected_comparator')
 epss={}
 for name,doc in archive.items():
  if name.startswith('EPSS '):
   assert doc['total']==len(doc['data'])
   for row in doc['data']:
    assert row['date']=='2026-12-30'
    epss[row['cve']]=row
 kevblob=archive['CISA KEV.json']; assert kevblob['count']==len(kevblob['vulnerabilities'])
 kev={r['cveID']:r for r in kevblob['vulnerabilities']}
 cna={}
 for name,record in archive.items():
  if name.startswith('CVE Program '):cna[record['cveMetadata']['cveId']]=(record['cveMetadata']['state'],record['containers']['cna']['providerMetadata'].get('shortName',''))
 rows=[];weaknesses=[];excluded=[]
 for cid,c in sorted(records.items()):
  tags=membership[cid];published=c['published'][:10]
  if c['vulnStatus']=='Rejected' or not START<=published<=END:
   excluded.append(dict(cve_id=cid,publication_date=published,status=c['vulnStatus'],query_membership=';'.join(sorted(tags)),reason='NVD rejected' if c['vulnStatus']=='Rejected' else 'outside publication date window'))
   continue
  cohort=('ElGamal direct' if {'elgamal','el_gamal'}&tags else 'OpenPGP context' if 'openpgp' in tags else 'Diffie-Hellman context' if 'diffie_hellman' in tags else 'Additional ECC comparator')
  cv,score,sev,scorer,scoretype=select_cvss(c)
  ep=epss.get(cid,{})
  state,cna_name=cna.get(cid,('',''))
  codes=set()
  for weakness in c.get('weaknesses',[]):
   for desc in weakness.get('description',[]):
    if desc.get('lang')=='en':
     code=desc['value'];codes.add(code)
     weaknesses.append(dict(cve_id=cid,cohort=cohort,weakness=code,source=weakness.get('source',''),source_type=weakness.get('type','')))
  rows.append(dict(cve_id=cid,cohort=cohort,publication_date=published,id_year=cid.split('-')[1],last_modified=c['lastModified'],nvd_status=c['vulnStatus'],query_elgamal=int('elgamal'in tags),query_el_gamal=int('el_gamal'in tags),query_openpgp=int('openpgp'in tags),query_diffie_hellman=int('diffie_hellman'in tags),preselected_comparator=int('preselected_comparator'in tags),cvss_version=cv,cvss_base_score=score,cvss_severity=sev,cvss_provider=scorer,cvss_source_type=scoretype,weakness_codes=';'.join(sorted(codes)),epss=ep.get('epss',''),epss_percentile=ep.get('percentile',''),epss_date=ep.get('date',''),kev_listed=int(cid in kev),kev_date_added=kev.get(cid,{}).get('dateAdded',''),cna_state=state,cna_provider=cna_name,reference_count=len(c.get('references',[])),source_url='https://nvd.nist.gov/vuln/detail/'+cid))
 write_csv('Evidence Records.csv',rows)
 write_csv('Query Hits.csv',sorted(rawhits,key=lambda x:(x['query'],x['cve_id'])))
 write_csv('Excluded Records.csv',excluded)
 write_csv('Weakness Assignments.csv',weaknesses)
 assert len({r['cve_id'] for r in rows})==len(rows)
 assert len(rawhits)==sum(len(archive[n]['vulnerabilities']) for n in QUERIES)
 print('unique search hits',len(keyword_ids),'query rows',len(rawhits),'included',len(rows),'excluded',len(excluded),'weakness rows',len(weaknesses),'EPSS match',sum(bool(r['epss_date']) for r in rows))
if __name__=='__main__':main()
