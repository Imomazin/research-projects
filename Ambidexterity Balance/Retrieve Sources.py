"""Retrieve the CC BY 4.0 external data and instrument, checking original checksums."""
from pathlib import Path
import hashlib,urllib.request
base='https://data.mendeley.com/public-files/datasets/z2y8gmxtrb/files/'
files={'Pangarso Data.csv':('5b2cf8d6-23ad-4327-8aad-1c0d5f1f7a5b','1c1667f6e3a511dcb1c4af6549d3fcdec73a13c248ea2c66a6d8066138f3bc89'),'Pangarso Questionnaire.pdf':('01582d30-cbb6-4084-8ab9-94d0dc99a5e3','5eaf27201ba59ae776f8411dbc5a00dae37baad4136bb8d458f6a13ff0efc98b')}
d=Path('External');d.mkdir(exist_ok=True)
for filename,(id,expected) in files.items():
 req=urllib.request.Request(base+id+'/file_downloaded',headers={'User-Agent':'Mozilla/5.0','Accept':('text/csv,*/*' if filename.endswith('.csv') else 'application/pdf,*/*'),'Referer':'https://data.mendeley.com/datasets/z2y8gmxtrb/3'})
 b=urllib.request.urlopen(req,timeout=60).read()
 assert hashlib.sha256(b).hexdigest()==expected,filename
 (d/filename).write_bytes(b);print(filename,expected)
