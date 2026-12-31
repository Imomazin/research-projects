"""Screen merger proxy documents for review candidates (not validated constructs).
Re-fetch public filings by accession; store fingerprints and block positions, not document text.
Run after collect_sec.py, with optional SEC_CONTACT identifying the actual analyst.
"""
import csv, hashlib, html.parser, json, os, pathlib, re, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
ROOT=pathlib.Path(__file__).resolve().parents[1];DATA=ROOT/'data'
PATTERNS={
 'alternatives':r'\b(strategic alternatives?|alternative transaction|alternative proposal|competing proposal|standalone|stand-alone|other potential acquirers?)\b',
 'due_diligence':r'\b(due diligence|diligence process)\b',
 'integration':r'\b(integration|integrat(?:e|ing) (?:the |our |their )?(?:business|operations))\b',
 'risk':r'\b(regulatory risk|antitrust risk|competition concerns?|integration risks?|uncertaint(?:y|ies)|execution risk)\b',
 'reassessment':r'\b(reconsider(?:ed|ation)?|reassess(?:ed|ment)?|revis(?:ed|ion)|updated (?:assessment|analysis|forecast|projections?)|changed circumstances)\b',
 'governance':r'\b(special committee|board of directors|financial advisors?|independent directors?)\b',
 'termination':r'\b(termination fee|terminate the merger|termination of the merger agreement|abandon(?:ed|ment)?)\b'
}
class Blocks(html.parser.HTMLParser):
    def __init__(self):super().__init__(convert_charrefs=True);self.blocks=[];self.buf=[];self.skip=0
    def flush(self):
        s=' '.join(' '.join(self.buf).split());self.buf=[]
        if s:self.blocks.append(s)
    def handle_starttag(self,t,a):
        if t in {'script','style'}:self.skip+=1
        if t in {'p','div','li','tr','br','h1','h2','h3','h4'}:self.flush()
    def handle_endtag(self,t):
        if t in {'script','style'}:self.skip=max(0,self.skip-1)
        if t in {'p','div','li','tr','h1','h2','h3','h4'}:self.flush()
    def handle_data(self,d):
        if not self.skip:self.buf.append(d)
def analyze(r):
    url=r['document_url'];acc=r['accession']
    try:
        req=urllib.request.Request(url,headers={'User-Agent':os.getenv('SEC_CONTACT','Academic replication project https://imoenang.com')})
        with urllib.request.urlopen(req,timeout=45) as response:b=response.read()
        p=Blocks(); p.feed(b.decode('utf-8',errors='replace'));p.flush()
        sha=hashlib.sha256(b).hexdigest();out=[]
        # local text cache optional, NEVER commit
        if os.getenv('LOCAL_REVIEW_DIR'):
            loc=pathlib.Path(os.environ['LOCAL_REVIEW_DIR']); loc.mkdir(parents=True,exist_ok=True)
            (loc/(acc+'.txt')).write_text('\n'.join(f'{i+1}\t{t}' for i,t in enumerate(p.blocks)),encoding='utf-8')
        for i,t in enumerate(p.blocks,1):
            if len(t)<70:continue
            labels=[k for k,v in PATTERNS.items() if re.search(v,t,re.I)]
            if labels:
                out.append({'candidate_id':acc+':'+str(i),'accession':acc,'cik':r['cik'],'filing_date':r['filing_date'],'block_ordinal':i,'block_sha256':hashlib.sha256(t.encode()).hexdigest(),'label_candidates':'|'.join(labels),'text_length':len(t),'document_url':url,'review_status':'machine_screen_not_validated'})
        return {'accession':acc,'cik':r['cik'],'form':r['form'],'source_url':url,'fetch_status':'ok','document_sha256':sha,'bytes':len(b),'blocks':len(p.blocks),'candidates':len(out)},out
    except Exception as e:return {'accession':acc,'cik':r['cik'],'form':r['form'],'source_url':url,'fetch_status':'error:'+type(e).__name__,'document_sha256':'','bytes':0,'blocks':0,'candidates':0},[]
def save(name,rows,cols):
    with (DATA/name).open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(rows)
def main():
    rr=[r for r in csv.DictReader((DATA/'sec_filing_manifest.csv').open()) if r['form'] in {'DEFM14A','PREM14A'}]; statuses=[]; candidates=[]
    with ThreadPoolExecutor(max_workers=2) as ex:
        for s,c in ex.map(analyze,rr):statuses.append(s);candidates.extend(c);print(s,flush=True)
    save('sec_proxy_screen_status.csv',statuses,list(statuses[0]))
    save('sec_proxy_review_candidates.csv',candidates,['candidate_id','accession','cik','filing_date','block_ordinal','block_sha256','label_candidates','text_length','document_url','review_status'])
if __name__=='__main__':main()
