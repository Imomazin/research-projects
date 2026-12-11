import csv,json,pathlib,time,urllib.request,argparse
p=argparse.ArgumentParser()
p.add_argument('--user-agent',required=True,help='Name and contact email for SEC')
p.add_argument('--start',type=int,default=2015)
p.add_argument('--end',type=int,default=2026)
a=p.parse_args()
root=pathlib.Path(__file__).parent
tags=['ResearchAndDevelopmentExpense','Assets','NetIncomeLoss','OperatingIncomeLoss','PaymentsToAcquirePropertyPlantAndEquipment','RevenueFromContractWithCustomerExcludingAssessedTax','Revenues','SalesRevenueNet']
with (root/'sp500-constituents.csv').open(encoding='utf-8-sig') as f: ciks=sorted({str(int(r['CIK'])).zfill(10) for r in csv.DictReader(f)})
with (root/'sec-annual-facts.csv').open('w',newline='',encoding='utf-8') as f, (root/'sec-acquisition-errors.jsonl').open('w') as err:
 w=csv.writer(f);w.writerow(['cik','tag','unit','start','end','value','filed','accession','form','fy','fp'])
 for cik in ciks:
  url='https://data.sec.gov/api/xbrl/companyfacts/CIK'+cik+'.json'
  try:
   req=urllib.request.Request(url,headers={'User-Agent':a.user_agent})
   with urllib.request.urlopen(req,timeout=60) as response: data=json.load(response)
   facts=data.get('facts',{}).get('us-gaap',{})
   for tag in tags:
    for unit,rows in facts.get(tag,{}).get('units',{}).items():
     for r in rows:
      if r.get('form') not in ('10-K','10-K/A') or not a.start<=int(r['end'][:4])<=a.end: continue
      w.writerow([cik,tag,unit,r.get('start'),r['end'],r['val'],r.get('filed'),r.get('accn'),r.get('form'),r.get('fy'),r.get('fp')])
  except Exception as e: err.write(json.dumps({'cik':cik,'error':str(e)})+'\n')
  time.sleep(0.3)
