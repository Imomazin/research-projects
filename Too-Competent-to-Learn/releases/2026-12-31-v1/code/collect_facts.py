"""Download SEC companyfacts and submissions records. No issuer aggregates are deal outcomes."""
import csv,json,hashlib,time,os,urllib.request,pathlib,datetime,re
from concurrent.futures import ThreadPoolExecutor
ROOT=pathlib.Path(__file__).resolve().parents[1]; DATA=ROOT/'data'; CACHE=pathlib.Path(os.environ.get('TCTL_CACHE',str(ROOT.parent/'competence_cache'))); CACHE.mkdir(exist_ok=True)
CONTACT=os.getenv('SEC_CONTACT','Academic research project https://imoenang.com')
DATE='2026-12-31'
def fetch(url,cache):
 p=CACHE/cache
 if p.exists(): return json.loads(p.read_bytes())
 for i in range(3):
  try:
   req=urllib.request.Request(url,headers={'User-Agent':CONTACT,'Accept-Encoding':'identity'})
   with urllib.request.urlopen(req,timeout=40) as r:b=r.read()
   d=json.loads(b);p.write_bytes(b);return d
  except Exception:
   if i==2:raise
   time.sleep(2**i)
def read(name):return list(csv.DictReader((DATA/name).open()))
def write(name,rows,fields=None):
 with (DATA/name).open('w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=fields or list(rows[0]),extrasaction='ignore');w.writeheader();w.writerows(rows)
CORE={'Revenues','RevenueFromContractWithCustomerExcludingAssessedTax','SalesRevenueNet','RevenueFromContractWithCustomerIncludingAssessedTax','OperatingIncomeLoss','NetIncomeLoss','ProfitLoss','Assets','CashAndCashEquivalentsAtCarryingValue','OperatingExpenses','NetCashProvidedByUsedInOperatingActivities','PaymentsToAcquirePropertyPlantAndEquipment','Goodwill','IntangibleAssetsNetExcludingGoodwill','Liabilities','LongTermDebt','LongTermDebtCurrent','LongTermDebtNoncurrent','StockholdersEquity','ResearchAndDevelopmentExpense','InterestExpense','IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest'}
SPECIAL=re.compile(r'(BusinessAcqui|BusinessCombination|Acquisition|^PaymentsToAcquireBusinesses|^ProceedsFromDivestiture|^Restructuring|^Goodwill|^AssetImpairment|^ImpairmentOf|^IntegrationRelated|^Merger|^DiscontinuedOperation|^Divestiture)',re.I)
def process(r):
 cik=r['cik'];url=f'https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json';facts=[];filings=[];errors=[];tag_rows=[]
 status={'cik':cik,'issuer_name':r['returned_name'],'facts_status':'','fact_count':0,'tag_count':0,'filing_status':'','filings':0,'source_url':url,'facts_sha256':'','retrieved_date':DATE}
 try:
  a=fetch(url,cik+'-facts.json');status['facts_sha256']=hashlib.sha256((CACHE/(cik+'-facts.json')).read_bytes()).hexdigest()
  for namespace,tagdict in a.get('facts',{}).items():
   if namespace not in ('us-gaap','ifrs-full'):continue
   for tag,entry in tagdict.items():
    if tag not in CORE and not SPECIAL.search(tag):continue
    n=0
    for unit,observations in entry.get('units',{}).items():
     for z in observations:
      if not '2018-01-01'<=z.get('end','')<='2025-12-31' or not z.get('filed','')<= '2026-12-31' or not z.get('accn'):continue
      key='|'.join(str(z.get(k,'')) for k in ('start','end','val','accn','form','filed','fy','fp','frame'))
      facts.append(dict(fact_id=hashlib.sha256((cik+'|'+namespace+'|'+tag+'|'+unit+'|'+key).encode()).hexdigest()[:24],cik=cik,namespace=namespace,tag=tag,unit=unit,start=z.get('start',''),end=z['end'],value=z['val'],accession=z['accn'],form=z.get('form',''),filed=z['filed'],fy=z.get('fy',''),fp=z.get('fp',''),frame=z.get('frame',''),fact_group='core' if tag in CORE else 'acquisition_recovery_screen',source_url=url,scope='issuer_level_unallocated'))
      n+=1
    if n:tag_rows.append(dict(cik=cik,namespace=namespace,tag=tag,label=entry.get('label',''),fact_group='core' if tag in CORE else 'acquisition_recovery_screen',count=n,source_url=url))
  facts=list({x['fact_id']:x for x in facts}.values());status.update(facts_status='ok',fact_count=len(facts),tag_count=len(tag_rows))
 except Exception as e:status['facts_status']=type(e).__name__+':'+str(e)[:180]
 try:
  u=f'https://data.sec.gov/submissions/CIK{cik}.json';a=fetch(u,cik+'-submission.json');pages=[(u,a['filings']['recent'])]
  for f in a['filings'].get('files',[]):
   if f.get('filingTo','')>='2018-01-01' and f.get('filingFrom','')<='2025-12-31':
    sub='https://data.sec.gov/submissions/'+f['name'];pages.append((sub,fetch(sub,f['name'])))
  seen=set()
  for source,rr in pages:
   for i,acc in enumerate(rr.get('accessionNumber',[])):
    date=rr['filingDate'][i];form=rr['form'][i]
    if acc in seen or not '2018-01-01'<=date<='2025-12-31' or form not in ('8-K','8-K/A','10-K','10-K/A','10-Q','10-Q/A','20-F','6-K','DEFM14A','PREM14A','S-4','S-4/A','F-4','F-4/A','SC 14D9','SC TO-T','425'):continue
    seen.add(acc);doc=rr['primaryDocument'][i]
    filings.append(dict(cik=cik,issuer_name=a['name'],accession=acc,form=form,filing_date=date,report_date=rr.get('reportDate',['']*len(rr['form']))[i],items=rr.get('items',['']*len(rr['form']))[i],document_url=f'https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc.replace("-","")}/{doc}',source_api_url=source,scope='issuer_only'))
  status.update(filing_status='ok',filings=len(filings),issuer_name=a['name'])
 except Exception as e:status['filing_status']=type(e).__name__+':'+str(e)[:180]
 return status,facts,tag_rows,filings
def main():
 ss=[];ff=[];tt=[];fil=[]
 with ThreadPoolExecutor(max_workers=4) as ex:
  for s,f,t,l in ex.map(process,read('issuer_cohort.csv')):
   ss.append(s);ff+=f;tt+=t;fil+=l;print(s['issuer_name'],s['facts_status'],len(f),s['filing_status'],len(l),flush=True)
 for n,rr in [('sec_collection_status.csv',ss),('sec_companyfacts.csv',ff),('sec_fact_tags.csv',tt),('sec_filing_events.csv',fil)]:write(n,rr)
if __name__=='__main__':main()
