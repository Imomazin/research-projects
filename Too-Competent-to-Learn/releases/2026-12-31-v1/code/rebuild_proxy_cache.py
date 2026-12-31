"""Recreate public SEC proxy block cache for forecast extraction. No private thesis material."""
import csv,os,pathlib,urllib.request,hashlib,time
from proxy_parser import Blocks
ROOT=pathlib.Path(__file__).resolve().parents[1]
CACHE=pathlib.Path(os.environ.get('TCTL_PROXY_TEXT',str(ROOT.parent/'private_review')));CACHE.mkdir(exist_ok=True)
for r in csv.DictReader((ROOT/'data'/'proxy_status.csv').open()):
 if r['fetch_status']!='ok':continue
 with urllib.request.urlopen(urllib.request.Request(r['source_url'],headers={'User-Agent':os.getenv('SEC_CONTACT','Academic research project https://imoenang.com')}),timeout=45) as h:b=h.read()
 if hashlib.sha256(b).hexdigest()!=r['document_sha256']:raise ValueError('Source bytes changed; review before re-extraction: '+r['accession'])
 p=Blocks();p.feed(b.decode('utf-8',errors='replace'));p.flush()
 (CACHE/(r['accession']+'.txt')).write_text('\n'.join(f'{i+1}\t{t}' for i,t in enumerate(p.blocks)),encoding='utf-8')
 print(r['accession'],len(p.blocks),flush=True)
 time.sleep(.2)
