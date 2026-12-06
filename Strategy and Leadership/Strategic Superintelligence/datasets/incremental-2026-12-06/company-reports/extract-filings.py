import csv,json,subprocess,pathlib,concurrent.futures,re,hashlib
from html.parser import HTMLParser
from collections import defaultdict
root=pathlib.Path(__file__).resolve().parent; raw=root/'annual-filing-html';raw.mkdir(exist_ok=True)
class P(HTMLParser):
 def __init__(self):super().__init__(convert_charrefs=True);self.text=[];self.ign=0
 def handle_starttag(self,tag,attrs):
  if tag in ('script','style','ix:hidden'):self.ign+=1
 def handle_endtag(self,tag):
  if tag in ('script','style','ix:hidden') and self.ign>0:self.ign-=1
 def handle_data(self,data):
  if not self.ign:self.text.append(data)
terms={'artificial_intelligence':r'\bartificial intelligence\b','generative_ai':r'\bgenerative (?:ai|artificial intelligence)\b','machine_learning':r'\bmachine learning\b','ai_infrastructure':r'\b(?:ai|artificial intelligence)[ -]?(?:enabled[ -])?infrastructure\b','ai_investment':r'\b(?:ai|artificial intelligence)[ -]?(?:related[ -])?investments?\b','data_center':r'\bdata cent(?:er|re)s?\b','strategic_change':r'\bstrategic change\b','restructuring':r'\brestructur\w*\b','risk_management':r'\brisk management\b','capital_expenditure':r'\bcapital expenditures?\b','ai_governance':r'\b(?:ai|artificial intelligence) governance\b','superintelligence':r'\bsuperintelligen\w*\b','decision_making':r'\bdecision[- ]making\b'}
rows=list(csv.DictReader((root/'sec-annual-filings-index.csv').open()));rows=[r for r in rows if r['report_date']>='2021-01-01']
def run(r):
 t=r['ticker'];date=r['report_date'];path=raw/f'{t}-{date}.html'; p=subprocess.run(['curl','-LsS','--max-time','25','-A','Academic research project','-o',str(path),'-w','%{http_code}',r['url']],capture_output=True,text=True)
 o=dict(r);o['http_status']=p.stdout
 try:
  if p.stdout!='200':raise Exception('HTTP '+p.stdout)
  b=path.read_bytes(); pars=P(); pars.feed(b.decode('utf-8',errors='replace'));s=' '.join(pars.text);s=re.sub(r'\s+',' ',s);words=len(re.findall(r'\b\w+\b',s))
  if words<1000:raise Exception('too short')
  o.update({'status':'downloaded','sha256':hashlib.sha256(b).hexdigest(),'word_count':words,'file_bytes':len(b)})
  for k,v in terms.items():o[k]=len(re.findall(v,s,re.I))
  # Facts only: diagnostic term count, not an indicator of implementation.
 except Exception as e:o['status']=str(e);path.unlink(missing_ok=True)
 print(t,date,o['status'],flush=True);return o
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:res=list(ex.map(run,rows))
fields=list(dict.fromkeys(k for x in res for k in x))
with (root/'sec-annual-report-text-metrics.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(res)
print('downloaded',sum(x['status']=='downloaded' for x in res),len(res),flush=True)
