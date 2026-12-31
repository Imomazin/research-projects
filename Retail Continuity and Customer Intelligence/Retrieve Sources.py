"""Fetch only authorised public data; preserve source licences and verify hashes."""
from pathlib import Path
import urllib.request, tarfile, shutil, hashlib, json
R=Path(__file__).resolve().parent
raw=R/'raw';raw.mkdir(exist_ok=True)
expected=json.loads((R/'outputs'/'Run Summary.json').read_text())['input_sha256']
def verify(n):
 p=raw/n
 if not p.exists():return False
 with p.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
 if h!=expected[n]:raise ValueError(f'Source changed: {n}; expected {expected[n]}, found {h}')
 return True
uci='Online Retail Two.zip'
if not verify(uci):
 urllib.request.urlretrieve('https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip',raw/uci)
 verify(uci)
needed={n for n in expected if n.endswith('.parquet') and not verify(n)}
if needed:
 with urllib.request.urlopen('https://data.recsys.synerise.com/dataset/synerise_dataset.tar.gz',timeout=180) as src:
  with tarfile.open(fileobj=src,mode='r|gz') as archive:
   for entry in archive:
    name=Path(entry.name).name
    if entry.isfile() and name in needed:
     with archive.extractfile(entry) as f,(raw/name).open('wb') as out:shutil.copyfileobj(f,out)
     verify(name);needed.remove(name)
    if not needed:break
 if needed:raise ValueError(f'Source files not found: {needed}')
print('All three public inputs match the research archive SHA-256 hashes.')
