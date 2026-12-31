"""Extend the historical date-known CMA frame; resume on existing status. Do not infer deal outcome."""
from cma_api import *
import concurrent.futures
def read(n):return list(csv.DictReader((DATA/n).open()))
def save(ss,docs,updates):
 csvout('cma_document_manifest.csv',list({(x['case_id'],x['document_id']):x for x in docs}.values()),['document_id','case_id','title','document_url','media_type','created_at','updated_at','candidate_type','source_api_url','case_url','retrieved_date','coding_status'])
 csvout('cma_update_events.csv',list({x['update_id']:x for x in updates}.values()),['update_id','case_id','public_timestamp','source_api_url','case_url','retrieved_date'])
 csvout('cma_enrichment_status.csv',list(ss.values()),['case_id','status','documents','update_entries','selection'])
def main():
 frame=read('cma_analysis_frame.csv'); ss={r['case_id']:r for r in read('cma_enrichment_status.csv')};docs=read('cma_document_manifest.csv');updates=read('cma_update_events.csv')
 todo=[r for r in frame if ss.get(r['case_id'],{}).get('status')!='ok']
 # prioritize matched focal cases before broad enrichment
 linked={r['case_id'] for r in read('deal_cma_links.csv')}
 todo.sort(key=lambda r:(r['case_id'] not in linked,r['case_id']))
 with ThreadPoolExecutor(max_workers=6) as ex:
  for i,(cid,d,u,s) in enumerate(ex.map(detail,todo),1):
   ss[cid]={'case_id':cid,'status':s,'documents':len(d),'update_entries':len(u),'selection':'full_date_known_frame_extension'}
   docs.extend(d);updates.extend(u)
   if i%15==0:save(ss,docs,updates);print(i,len(todo),len(docs),flush=True)
 save(ss,docs,updates)
 print('final',len(ss),sum(r['status']=='ok' for r in ss.values()),len(docs),len(updates),flush=True)
if __name__=='__main__':main()
