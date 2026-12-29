"""Download the full analytical archive, check every piece, then check the whole file.
Run in a new folder. Python 3.11 or later. Only the larger contextual data need this.
"""
from pathlib import Path
from urllib.request import urlopen
import hashlib,concurrent.futures,time
base='https://raw.githubusercontent.com/Imomazin/research-projects/2e4b62b453575a71b4d533c79575925ba0e2b981/Procurement/'
def read(f):
 for attempt in range(4):
  try:
   with urlopen(base+f,timeout=120) as r:return r.read()
  except OSError:
   if attempt==3:raise
   time.sleep(3)
def part(line):
 expected,name=line.split()
 data=read(name)
 if hashlib.sha256(data).hexdigest()!=expected:raise ValueError(name)
 return data
if __name__=='__main__':
 lines=read('Manifest').decode().strip().splitlines()
 assert len(lines)==33
 target=Path('Procurement Database.zip')
 if target.exists():raise FileExistsError(target)
 with concurrent.futures.ThreadPoolExecutor(4) as pool,target.open('xb') as z:
  for data in pool.map(part,lines):z.write(data)
 with target.open('rb') as stream:assert hashlib.file_digest(stream,'sha256').hexdigest()=='7f8cbe46559384280758171d3c014e2802c40b4335c65d415aeedcdb90ff2f1a'
 print('Verified',target)
