"""Fetch & fingerprint precise cited public sources; status concerns access, not truth."""
import csv,hashlib,pathlib,urllib.request,urllib.parse,os,time,re
from concurrent.futures import ThreadPoolExecutor
ROOT=pathlib.Path(__file__).resolve().parents[1];D=ROOT/'data';CACHE=pathlib.Path(os.getenv('TCTL_CACHE',str(ROOT.parent/'competence_cache')));CACHE.mkdir(exist_ok=True)
def read(n):return list(csv.DictReader((D/n).open()))
def fetch(r):
 url=r['source_url'];fetch_url=urllib.parse.urldefrag(url).url
 # reuse primary-document cache only when exact accession/URL matches.
 if fetch_url in primary:
  loc=CACHE/(primary[fetch_url]+'.html')
 else:loc=CACHE/('src-'+hashlib.sha256(fetch_url.encode()).hexdigest()+'.bin')
 for i in range(2):
  try:
   if loc.exists():b=loc.read_bytes();status='cached_verified_bytes';content_type=''
   else:
    with urllib.request.urlopen(urllib.request.Request(fetch_url,headers={'User-Agent':os.getenv('SEC_CONTACT','Academic research project https://imoenang.com'),'Accept-Encoding':'identity'}),timeout=30) as h:
     b=h.read();content_type=h.headers.get('Content-Type',''); status='http_'+str(h.status)
    loc.write_bytes(b)
   return dict(**r,fetch_url=fetch_url,access_status=status,content_type=content_type,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),retrieved_date='2026-12-31',verification='bytes_fingerprint_not_independent_substantive_review')
  except Exception as exc:
   err=str(exc)[:150];time.sleep(1)
 return dict(**r,fetch_url=fetch_url,access_status='fetch_error:'+err,content_type='',bytes=0,sha256='',retrieved_date='2026-12-31',verification='web_review_or_prior_source_only')
primary={r['document_url']:r['accession'] for r in read('sec_filing_events.csv')}
sources={}
for n,col in [('reviewed_evidence.csv','evidence_id'),('repeat_acquisition_history.csv','history_id')]:
 for r in read(n):
  u=r['source_url'];sources.setdefault(u,[]).append(n+':'+r[col])
rows=[dict(source_id=hashlib.sha256(u.encode()).hexdigest()[:16],source_url=u,references='|'.join(v)) for u,v in sorted(sources.items())]
out=[]
with ThreadPoolExecutor(max_workers=4) as ex:
 for r in ex.map(fetch,rows):out.append(r);print(r['source_id'],r['access_status'],r['bytes'],flush=True)
with (D/'reviewed_source_manifest.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
print('final',len(out),sum(r['bytes']>0 for r in out),flush=True)
