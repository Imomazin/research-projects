"""Download SEC records with cache, throttling, retries and hash ledger.
Run: python collect.py --email YOUR_REAL_EMAIL --year 2025 --quarter 1
Uses Python standard library; output is local, not automatically published.
"""
import argparse,csv,hashlib,pathlib,re,time,urllib.request,urllib.error
from html.parser import HTMLParser
class TextParser(HTMLParser):
 def __init__(self): super().__init__(); self.parts=[]
 def handle_data(self,data): self.parts.append(data)
p=argparse.ArgumentParser();p.add_argument('--email',required=True);p.add_argument('--year',type=int,default=2025);p.add_argument('--quarter',type=int,choices=range(1,5));p.add_argument('--limit',type=int);p.add_argument('--cache-only',action='store_true');a=p.parse_args()
root=pathlib.Path(__file__).resolve().parent
src=root/'datasets'/f'filings_{a.year}.csv'
if not src.exists():src=root/f'filings_{a.year}.csv'
rows=list(csv.DictReader(src.open()))
if a.quarter:rows=[r for r in rows if r['index_file'].endswith(f'QTR{a.quarter}.idx')]
if a.limit:rows=rows[:a.limit]
cache=root/'raw_cache';cache.mkdir(exist_ok=True)
fields=['filename','source_url','sha256','bytes','status','words','strategic_alternatives','background_of_merger','artificial_intelligence','financial_advisor','special_committee','board','standalone','excluded','reconsider']
patterns=['strategic alternatives','background of (?:the )?merger','artificial intelligence','financial advis[eo]r','special committee','board','stand[- ]?alone','exclud\w*','reconsider\w*']
with (root/f'features_{a.year}_{a.quarter or "all"}.csv').open('w') as out:
 w=csv.DictWriter(out,fieldnames=fields);w.writeheader()
 for r in rows:
  path=cache/pathlib.Path(r['filename']).name
  try:
   if not path.exists():
    if a.cache_only: raise FileNotFoundError("not yet downloaded")
    for attempt in range(3):
     try:
      time.sleep(.25*(2**attempt))
      req=urllib.request.Request(r['source_url'],headers={'User-Agent':f'SSI academic research {a.email}'})
      with urllib.request.urlopen(req,timeout=60) as response: raw=response.read()
      path.write_bytes(raw);break
     except (OSError,urllib.error.URLError):
      if attempt==2:raise
   raw=path.read_bytes()
   if b'<SEC-DOCUMENT>' not in raw[:1000].upper():raise ValueError('Unexpected document format')
   match=re.search(rb'<DOCUMENT>\s*<TYPE>DEFM14A\b(.*?)</DOCUMENT>',raw,re.I|re.S)
   if not match:raise ValueError('Primary DEFM14A missing')
   parser=TextParser();parser.feed(match.group(1).decode('utf-8',errors='replace'));txt=' '.join(parser.parts)
   txt=re.sub(r'\s+',' ',txt).lower()
   result=dict(filename=r['filename'],source_url=r['source_url'],sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw),status='downloaded',words=len(txt.split()))
   result.update({k:len(re.findall(v,txt)) for k,v in zip(fields[6:],patterns)})
  except Exception as e:result=dict(filename=r['filename'],source_url=r['source_url'],status=f'error: {type(e).__name__}: {e}')
  w.writerow(result);out.flush()
