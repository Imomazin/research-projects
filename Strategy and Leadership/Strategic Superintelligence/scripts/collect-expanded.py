"""Collect reusable bibliographic metadata, model data and public financial facts.
No abstracts or filing text committed. API failures logged, never imputed."""
import csv, json, io, os, pathlib, time, urllib.parse, urllib.request, datetime, hashlib
ROOT=pathlib.Path(__file__).resolve().parents[1]
DATA=ROOT/'datasets'
LOG=[]
EMAIL=os.environ.get('SSI_CONTACT_EMAIL','')
AGENT='SSI research (https://github.com/Imomazin/research-projects'+ ('; '+EMAIL if EMAIL else '')+')'
def get(url):
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':AGENT,'Accept-Encoding':'identity'}),timeout=30) as r: b=r.read()
  LOG.append({'url':url,'status':'downloaded','bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
  return b
 except Exception as e:
  LOG.append({'url':url,'status':'failed','error':str(e)})
  print('Failed:',url.split('?')[0],type(e).__name__,flush=True)
  return None
def write(path, fields, rows):
 if not rows: return
 p=DATA/path;p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('w',newline='',encoding='utf-8') as f:
  w=csv.writer(f);w.writerow(fields);w.writerows(rows)
 print(path,len(rows),flush=True)
def crossref():
 terms=['strategic superintelligence','artificial intelligence strategic decision making','AI competitive advantage','organizational intelligence','collective intelligence','strategic cognition','algorithmic management','AI governance','human AI collaboration','strategic convergence','decision intelligence','dynamic capabilities artificial intelligence']
 records={}; matches={}
 for term in terms:
  cursor='*'
  for page in range(5):
   query={'query.bibliographic':term,'filter':'from-pub-date:2000-01-01,until-pub-date:2026-12-06','rows':200,'cursor':cursor,'select':'DOI,title,published,container-title,type,is-referenced-by-count'}
   url='https://api.crossref.org/works?'+urllib.parse.urlencode(query)
   b=get(url)
   if not b: break
   d=json.loads(b)['message'];items=d['items']
   for x in items:
    doi=x.get('DOI','').lower()
    if not doi: continue
    year=(x.get('published',{}).get('date-parts') or [[]])[0]
    records[doi]=[doi,(x.get('title') or [''])[0],year[0] if year else '',(x.get('container-title') or [''])[0],x.get('type',''),x.get('is-referenced-by-count',0)]
    matches.setdefault(doi,set()).add(term)
   cursor=d.get('next-cursor')
   if not cursor or len(items)<200: break
   time.sleep(.4)
 rows=[v+['; '.join(sorted(matches[k]))] for k,v in sorted(records.items())]
 for i in range(0,len(rows),500): write(f'bibliometric/crossref-records-{i//500+1:02}.csv',['doi','title','publication_year','source_name','type','citation_count','matched_terms'],rows[i:i+500])
def epoch():
 url='https://epoch.ai/data/all_ai_models.csv';b=get(url)
 if not b: return
 try:
  rows=list(csv.reader(io.StringIO(b.decode('utf-8-sig'))))
  if len(rows)<100 or len(rows[0])<4 or not all(len(x)==len(rows[0]) for x in rows[1:]): raise ValueError('Unexpected CSV structure')
  write('AI capability/epoch-all-ai-models.csv',rows[0],rows[1:])
 except Exception as e: LOG.append({'url':url,'status':'invalid','error':str(e)})
def sec():
 if not EMAIL:
  LOG.append({'source':'SEC','status':'skipped','reason':'No contact email configured'});return
 peers={'MSFT':789019,'GOOGL':1652044,'META':1326801,'AMZN':1018724,'AAPL':320193,'IBM':51143,'INTC':50863,'ORCL':1341439,'NVDA':1045810,'WMT':104169,'COST':909832,'JPM':19617,'BAC':70858,'GS':886982,'PFE':78003,'JNJ':200406,'KO':21344,'PEP':77476,'F':37996,'GM':1467858,'TSLA':1318605,'T':732717,'VZ':732712}
 concepts=['ResearchAndDevelopmentExpense','PaymentsToAcquirePropertyPlantAndEquipment','PaymentsToAcquireBusinessesNetOfCashAcquired','Revenues','RevenueFromContractWithCustomerExcludingAssessedTax','OperatingIncomeLoss','NetIncomeLoss']
 factrows=[];filings=[]
 for ticker,cik in peers.items():
  url=f'https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json'; b=get(url)
  if b:
   j=json.loads(b)
   for tag in concepts:
    values=j.get('facts',{}).get('us-gaap',{}).get(tag,{}).get('units',{}).get('USD',[])
    selected={}
    for v in values:
     if v.get('form')!='10-K' or not v.get('start') or not v.get('end') or not v.get('filed'):continue
     start=datetime.date.fromisoformat(v['start']);end=datetime.date.fromisoformat(v['end'])
     if not (2015<=end.year<=2025 and 350<=(end-start).days<=380):continue
     key=(v['start'],v['end']); old=selected.get(key)
     if old is None or v['filed']<old['filed']:selected[key]=v
    for v in selected.values(): factrows.append([ticker,cik,j.get('entityName'),tag,v['start'],v['end'],v['val'],v['filed'],v['accn'],url])
  time.sleep(.25)
  url=f'https://data.sec.gov/submissions/CIK{cik:010d}.json'; b=get(url)
  if b:
   d=json.loads(b); f=d['filings']; extra=[f['recent']]
   for x in f.get('files',[]):
    if x.get('filingTo','')<'2015-01-01':continue
    bb=get('https://data.sec.gov/submissions/'+x['name'])
    if bb: extra.append(json.loads(bb))
    time.sleep(.25)
   seen=set()
   for j in extra:
    for form,acc,fd,rd,doc in zip(j['form'],j['accessionNumber'],j['filingDate'],j['reportDate'],j['primaryDocument']):
     if form!='10-K' or not rd or rd[:4]<'2015' or rd[:4]>'2025' or acc in seen:continue
     seen.add(acc);filings.append([ticker,cik,rd,fd,acc,f'https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace("-","")}/{doc}'])
  time.sleep(.25)
 write('corporate/sec-annual-financial-facts.csv',['ticker','cik','entity','tag','period_start','period_end','usd_value','filed','accession','source_url'],factrows)
 write('corporate/sec-annual-report-index.csv',['ticker','cik','report_date','filing_date','accession','source_url'],filings)
for fn in (epoch,crossref,sec):
 try: fn()
 except Exception as e: LOG.append({'source':fn.__name__,'status':'failed','error':str(e)})
(DATA/'expanded-acquisition-log.json').write_text(json.dumps(LOG,indent=2))
