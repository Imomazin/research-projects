"""Reproducible acquisition of public CMA register metadata and document manifests.
No confidential material, no PDF content, no inferred managerial ignorance.
Run from project root: python code/collect_cma.py --detail-limit 120
"""
import argparse, csv, datetime as dt, hashlib, json, pathlib, time, urllib.parse, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
from collections import Counter, defaultdict

ROOT=pathlib.Path(__file__).resolve().parents[1]
DATA=ROOT/'data'
NOW=dt.datetime.now(dt.timezone.utc).date().isoformat()
FIELDS='title,link,format,public_timestamp,case_type,case_state,market_sector,outcome_type,opened_date,closed_date'
API='https://www.gov.uk/api/search.json'
START='2010-01-01'; END='2025-12-31'
def get(url):
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Academic research replication / CMA public case metadata'}),timeout=30) as r:
                return json.load(r)
        except (OSError,ValueError) as e:
            if attempt==3: raise
            time.sleep(2**attempt)
def csvout(name, rows, fields):
    with (DATA/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(rows)
def key(v):
    return hashlib.sha256(v.encode()).hexdigest()[:16]
def flatten(v):
    return '|'.join(v) if isinstance(v,list) else (v or '')
def date(v):
    return v[:10] if v else ''
def fetch_index():
    rows={}; start=0; totals=[]
    while True:
        url=API+'?'+urllib.parse.urlencode({'filter_format':'cma_case','filter_case_type':'mergers','count':500,'start':start,'order':'-public_timestamp','fields':FIELDS})
        a=get(url); totals.append(a['total'])
        rr=a['results'];print('index',start,len(rr),a['total'],flush=True)
        for x in rr:
            if 'mergers' not in x.get('case_type',[]): continue
            path=x['link']
            rows[path]={'case_id':key(path),'case_title':x['title'],'case_path':path,'opened_date':date(x.get('opened_date')),'closed_date':date(x.get('closed_date')),'case_state':flatten(x.get('case_state')),'sector':flatten(x.get('market_sector')),'outcome':flatten(x.get('outcome_type')),'public_updated':x.get('public_timestamp',''),'source_url':'https://www.gov.uk'+path,'source_api_url':url,'retrieved_date':NOW}
        start+=len(rr)
        if not rr or start>=a['total']: break
        time.sleep(.25)
    return sorted(rows.values(),key=lambda x:x['case_id']),totals
def choose(rows, limit):
    eligible=[r for r in rows if START<=r['opened_date']<=END]
    # Exploratory stratified document-enrichment sample. Preserve full frame separately.
    groups=defaultdict(list)
    for r in eligible: groups[r['outcome'] or 'missing'].append(r)
    for g in groups.values():g.sort(key=lambda r:key('sio-v1:'+r['case_id']))
    selected=[]
    while len(selected)<limit and any(groups.values()):
        for category in sorted(groups):
            if groups[category] and len(selected)<limit:selected.append(groups[category].pop(0))
    return selected
def classify(title):
    t=title.lower()
    if 'parties' in t or 'party' in t or 'submission' in t or 'response' in t or 'hearing summary' in t:return 'candidate_party_or_third_party'
    if 'provisional' in t:return 'candidate_provisional_decision'
    if 'issues statement' in t:return 'candidate_issues'
    if 'final report' in t or 'final decision' in t:return 'candidate_final_decision'
    if 'decision' in t:return 'candidate_decision'
    if 'remed' in t or 'undertaking' in t:return 'candidate_remedy'
    return 'other'
def detail(r):
    url='https://www.gov.uk/api/content'+r['case_path']
    try:
        a=get(url);d=a['details'];docs=[];updates=[]
        for x in d.get('attachments',[]):
            if not x.get('url') or not x.get('id'):continue
            docs.append({'document_id':x['id'],'case_id':r['case_id'],'title':x.get('title',''),'document_url':x['url'],'media_type':x.get('content_type',''),'created_at':x.get('created_at',''),'updated_at':x.get('updated_at',''),'candidate_type':classify(x.get('title','')),'source_api_url':url,'case_url':r['source_url'],'retrieved_date':NOW,'coding_status':'metadata_only'})
        for x in d.get('change_history',[]):
            if not x.get('public_timestamp'):continue
            # Count update-history entries without republishing narrative text.
            updates.append({'update_id':key(r['case_id']+x['public_timestamp']+x.get('note','')),'case_id':r['case_id'],'public_timestamp':x['public_timestamp'],'source_api_url':url,'case_url':r['source_url'],'retrieved_date':NOW})
        return r['case_id'],docs,updates,'ok'
    except Exception as e:return r['case_id'],[],[],'error:'+type(e).__name__
def main():
    global DATA
    p=argparse.ArgumentParser();p.add_argument('--detail-limit',type=int,default=120);a=p.parse_args()
    DATA.mkdir(exist_ok=True)
    rows,totals=fetch_index(); eligible=[r for r in rows if START<=r['opened_date']<=END]
    cols=list(rows[0])
    csvout('cma_case_register.csv',rows,cols)
    csvout('cma_analysis_frame.csv',eligible,cols)
    selected=choose(rows,a.detail_limit)
    docs=[];updates=[];status=[]
    with ThreadPoolExecutor(max_workers=5) as ex:
        for i,(cid,d,u,s) in enumerate(ex.map(detail,selected),1):
            docs.extend(d);updates.extend(u);status.append({'case_id':cid,'status':s,'documents':len(d),'update_entries':len(u),'selection':'outcome_stratified_exploratory'})
            if i%10==0: print('detail',i,len(docs),len(updates),flush=True)
    docs=list({(x['case_id'],x['document_id']):x for x in docs}.values())
    updates=list({x['update_id']:x for x in updates}.values())
    csvout('cma_document_manifest.csv',docs,['document_id','case_id','title','document_url','media_type','created_at','updated_at','candidate_type','source_api_url','case_url','retrieved_date','coding_status'])
    csvout('cma_update_events.csv',updates,['update_id','case_id','public_timestamp','source_api_url','case_url','retrieved_date'])
    csvout('cma_enrichment_status.csv',status,['case_id','status','documents','update_entries','selection'])
    summary={'retrieved_date':NOW,'api_reported_totals':totals,'index_unique_cases':len(rows),'analysis_frame':len(eligible),'date_rule':[START,END],'missing_opened_date':sum(not r['opened_date'] for r in rows),'outcomes':dict(Counter(r['outcome'] or 'missing' for r in eligible)),'details_selected':len(selected),'details_ok':sum(s['status']=='ok' for s in status),'documents':len(docs),'updates':len(updates),'limits':'Case entries are not unique deals; closed case does not mean completed transaction; attachments and update entries are not verified substantive claims.'}
    (ROOT/'validation'/'cma_collection.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2),flush=True)
if __name__=='__main__':main()
