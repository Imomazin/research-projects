from pathlib import Path
import hashlib, json, urllib.request
R=Path(__file__).resolve().parent
raw=R/'raw';raw.mkdir(exist_ok=True)
hashes=json.loads((R/'outputs'/'Run Environment.json').read_text())['input_hashes']
urls={'Adult.zip':'https://archive.ics.uci.edu/static/public/2/adult.zip','Bank Marketing.zip':'https://archive.ics.uci.edu/static/public/222/bank+marketing.zip'}
for name,url in urls.items():
 p=raw/name
 if not p.exists():urllib.request.urlretrieve(url,p)
 with p.open('rb') as f: h=hashlib.file_digest(f,'sha256').hexdigest()
 if h!=hashes[name]:raise ValueError(f'Source mismatch: {name}: {h}')
 print(f'{name}: verified')
