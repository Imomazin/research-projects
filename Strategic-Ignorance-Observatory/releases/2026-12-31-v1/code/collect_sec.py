"""Acquire issuer-level filing metadata for explicit discovery cohort, not a deal census.
Use SEC's submissions API. Requires SEC_CONTACT (real analyst contact) for production runs.
The discovery cohort was chosen for variation in regulatory history, not hypothesis testing.
"""
import csv, datetime, json, os, pathlib, re, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
ROOT=pathlib.Path(__file__).resolve().parents[1]; DATA=ROOT/'data'
TODAY=datetime.datetime.now(datetime.timezone.utc).date().isoformat()
CONTACT=os.getenv('SEC_CONTACT','Academic replication project https://imoenang.com')
COHORT=[
('Microsoft','MSFT',789019),('Activision Blizzard','ATVI',718877),
('Adobe','ADBE',796343),('NVIDIA','NVDA',1045810),('Arm Holdings','ARM',1973239),
('Amazon','AMZN',1018724),('iRobot','IRBT',1159167),
('Broadcom','AVGO',1730168),('VMware','VMW',1124610),
('Kroger','KR',56873),('Albertsons','ACI',1646972),
('Tapestry','TPR',1116132),('Capri Holdings','CPRI',1530721),
('Hewlett Packard Enterprise','HPE',1645590),('Juniper Networks','JNPR',1043604),
('Illumina','ILMN',1110803),('Grail','GRAL',1699031),
('JetBlue','JBLU',1158463),('Spirit Airlines','SAVE',1498710),
('Synopsys','SNPS',883241),('Ansys','ANSS',1013462),
('IBM','IBM',51143),('HashiCorp','HCP',1720671),
('Boeing','BA',12927),('Spirit AeroSystems','SPR',1364885),
('Meta Platforms','META',1326801),('Alphabet','GOOGL',1652044)
]
FORMS={'8-K','8-K/A','10-K','10-K/A','10-Q','10-Q/A','DEFM14A','PREM14A','S-4','S-4/A','F-4','F-4/A','SC TO-T','SC TO-T/A','SC 14D9','SC 14D9/A','425','DEFA14A'}
def fetch(url):
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':CONTACT,'Accept-Encoding':'identity'}),timeout=25) as r:return json.load(r)
        except (OSError,ValueError):
            if i==2:raise
            time.sleep(2**i)
def issuer(row):
    requested,ticker,cik=row; root=f'https://data.sec.gov/submissions/CIK{cik:010d}.json'
    try:
        a=fetch(root); out=[]; seen=set(); files=[(root,a['filings']['recent'])]
        for f in a['filings'].get('files',[]):
            if f.get('filingTo','')<'2020-01-01' or f.get('filingFrom','')>'2025-12-31':continue
            url='https://data.sec.gov/submissions/'+f['name'];files.append((url,fetch(url)));time.sleep(.25)
        for url,rows in files:
            for i,acc in enumerate(rows.get('accessionNumber',[])):
                form=rows['form'][i];date=rows['filingDate'][i]
                if acc in seen or form not in FORMS or not '2020-01-01'<=date<='2025-12-31':continue
                seen.add(acc); doc=rows['primaryDocument'][i]
                out.append({'cik':f'{cik:010d}','issuer_name':a['name'],'accession':acc,'form':form,'filing_date':date,'report_date':rows.get('reportDate',['']*len(rows['form']))[i],'primary_document':doc,'document_url':f'https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace("-","")}/{doc}','source_api_url':url,'retrieved_date':TODAY,'linkage_status':'issuer_only_unverified_deal'})
        status={'requested_name':requested,'ticker_hint':ticker,'cik':f'{cik:010d}','returned_name':a['name'],'records':len(out),'status':'review_issuer_identity','source_url':root}
        return status,out
    except Exception as e:return {'requested_name':requested,'ticker_hint':ticker,'cik':f'{cik:010d}','returned_name':'','records':0,'status':'fetch_error:'+type(e).__name__,'source_url':root},[]
def write(name,rows,cols):
    with (DATA/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(rows)
def main():
    status=[];filings=[]
    with ThreadPoolExecutor(max_workers=3) as ex:
        for s,r in ex.map(issuer,COHORT):
            status.append(s);filings.extend(r);print(s,flush=True)
    write('sec_issuer_discovery.csv',status,['requested_name','ticker_hint','cik','returned_name','records','status','source_url'])
    write('sec_filing_manifest.csv',filings,['cik','issuer_name','accession','form','filing_date','report_date','primary_document','document_url','source_api_url','retrieved_date','linkage_status'])
    print('filings',len(filings),flush=True)
if __name__=='__main__':main()
