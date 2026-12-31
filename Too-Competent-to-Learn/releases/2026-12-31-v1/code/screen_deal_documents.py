"""Fetch bounded set of deal-related filing candidates and fingerprint relevant blocks.
Document selection is based on issuer, timing and form; text match does not prove scope."""
import csv, pathlib, os, urllib.request, time, json, hashlib,re,datetime
from concurrent.futures import ThreadPoolExecutor
from proxy_parser import Blocks
ROOT=pathlib.Path(__file__).resolve().parents[1];D=ROOT/'data';CACHE=pathlib.Path(os.getenv('TCTL_CACHE',str(ROOT.parent/'competence_cache')));CACHE.mkdir(exist_ok=True)
def read(n):return list(csv.DictReader((D/n).open()))
def write(n,r,cols=None):
 with (D/n).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=cols or list(r[0]));w.writeheader();w.writerows(r)
def day(d):return datetime.date.fromisoformat(d)
def select():
 fs=read('sec_filing_events.csv');deals=read('deal_register.csv');out=[]
 for d in deals:
  id=d['deal_id'];sg=day(d['agreement_date']);te=day(d['terminal_date'])
  for role in ('acquirer','target'):
   rows=[r for r in fs if r['cik']==d[role+'_cik']]
   selected={}
   for anchor,label in [(sg,'signing'),(te,'terminal')]:
    candidates=[r for r in rows if r['form'] in ('8-K','8-K/A','6-K') and abs((day(r['report_date'] or r['filing_date'])-anchor).days)<=8]
    for r in candidates:
     selected.setdefault(r['accession'],[r,[]])[1].append(label+'_window')
   # All annual/quarterly disclosures filed within 16mo following terminal, capped at 2025.
   # Restrict to max 5 first reports each side (fixed rule, not outcome-selected).
   periods=sorted([r for r in rows if r['form'] in ('10-K','10-Q','20-F') and te<=day(r['filing_date'])<=te+datetime.timedelta(days=490)],key=lambda r:r['filing_date'])[:5]
   for r in periods:selected.setdefault(r['accession'],[r,[]])[1].append('post_terminal_first_5_periodics')
   # First periodic report after signing: original strategic context.
   periods=sorted([r for r in rows if r['form'] in ('10-K','10-Q','20-F') and day(r['filing_date'])>=sg],key=lambda r:r['filing_date'])[:1]
   for r in periods:selected.setdefault(r['accession'],[r,[]])[1].append('first_periodic_after_agreement')
   for acc,(r,why) in selected.items():out.append(dict(deal_id=id,role=role,accession=acc,selection_reason='|'.join(why),**{k:r[k] for k in ('cik','form','filing_date','document_url','items')},deal_linkage='candidate_issuer_date_form_not_substantive'))
 return out
TERMS={'MSA':['Activision','Blizzard'],'AIR':['iRobot'],'AVM':['VMware'],'ADF':['Figma'],'NVA':['Arm Limited','Arm Holdings','Arm Share Purchase','Arm acquisition','Arm from SoftBank'],'KRA':['Albertsons'],'TPC':['Capri Holdings','Capri merger','Capri acquisition','Tapestry merger'],'HPJ':['Juniper'],'ILG':['GRAIL'],'JBS':['JetBlue','Spirit Airlines'],'FRS':['Frontier','Spirit Airlines'],'SNA':['Ansys'],'IBH':['HashiCorp'],'BSA':['Spirit AeroSystems']}
PAT={
 'rationale':r'synerg|strategic rationale|strategic benefit|expand.{0,40}capabilit|combined company',
 'correction':r'restructur|remediat|amendment|renegotiat|revised (?:terms|projections|forecast)|divest|mitigat|termination|write.off|impairment',
 'cost':r'integration.{0,30}cost|acquisition.{0,30}(?:cost|expense|charge)|termination fee|severance|restructuring.{0,30}(?:cost|expense|charge)',
 'realized':r'net impact|results of operations|revenue|operating (?:income|loss)|cash flow|realized|actual',
 'scope':r'purchase price|consideration|completed|closed|hold.separate|merger agreement|spin.off',
 'portability':r'transfer|dependen|integration|capabilit|licen[cs]|geograph'
}
def fetch(r):
 acc=r['accession'];loc=CACHE/(acc+'.html')
 for i in range(2):
  try:
   if loc.exists():b=loc.read_bytes()
   else:
    req=urllib.request.Request(r['document_url'],headers={'User-Agent':os.getenv('SEC_CONTACT','Academic research project https://imoenang.com'),'Accept-Encoding':'identity'})
    with urllib.request.urlopen(req,timeout=40) as h:b=h.read()
    loc.write_bytes(b)
   p=Blocks();p.feed(b.decode('utf-8',errors='replace'));p.flush()
   return acc,dict(accession=acc,url=r['document_url'],status='ok',document_sha256=hashlib.sha256(b).hexdigest(),bytes=len(b),block_count=len(p.blocks)),p.blocks
  except Exception as e:
   if i==0:time.sleep(1)
 return acc,dict(accession=acc,url=r['document_url'],status=type(e).__name__ if 'e' in locals() else 'fetch_error',document_sha256='',bytes=0,block_count=0),[]
def main():
 selection=select();write('deal_filing_selection.csv',selection);groups={}
 for r in selection:groups.setdefault(r['accession'],[]).append(r)
 statuses=[];out=[];j=0
 with ThreadPoolExecutor(max_workers=4) as ex:
  for acc,s,blocks in ex.map(fetch,[v[0] for v in groups.values()]):
   statuses.append(s);j+=1
   if blocks:
    for r in groups[acc]:
     terms=TERMS[r['deal_id']]
     for i,t in enumerate(blocks,1):
      if len(t)<60 or not any(k.lower() in t.lower() for k in terms):continue
      labels=[k for k,v in PAT.items() if re.search(v,t,re.I)]
      if labels:out.append(dict(deal_id=r['deal_id'],role=r['role'],accession=acc,block_ordinal=i,block_sha256=hashlib.sha256(t.encode()).hexdigest(),candidate_labels='|'.join(labels),text_length=len(t),filing_date=r['filing_date'],source_url=r['document_url'],review='machine_screen_requires_human_review'))
   if j%10==0:print(j,len(groups),len(out),flush=True)
 write('deal_document_status.csv',statuses);write('deal_document_candidates.csv',out)
 print('final',len(selection),len(statuses),sum(x['status']=='ok' for x in statuses),len(out),flush=True)
if __name__=='__main__':main()
