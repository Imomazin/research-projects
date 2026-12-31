"""Integrity and result checks for the frozen study; no network or secrets."""
from pathlib import Path
import csv, json, hashlib, zipfile, collections
p=Path(__file__).resolve().parent
def read(x):return list(csv.DictReader((p/x).open(encoding='utf-8')))
m=read('Sources/Source Manifest.csv')
with zipfile.ZipFile(p/'Sources'/'Frozen Source Records.zip') as z:
 for r in m:
  raw=z.read(r['archive_member']); assert len(raw)==int(r['bytes']); assert hashlib.sha256(raw).hexdigest()==r['sha256']
d=read('Data/Evidence Records.csv');h=read('Data/Query Hits.csv');x=read('Data/Excluded Records.csv')
assert len(d)==132 and len({r['cve_id'] for r in d})==132
assert len(h)==151 and len({r['cve_id'] for r in h})==145
assert len(x)==14 and len(read('Data/Weakness Assignments.csv'))==164
assert all(r['epss_date']=='2026-12-30' for r in d)
assert sum(int(r['kev_listed']) for r in d)==0
assert len(read('Data/Direct Mechanism Coding.csv'))==9
n=read('Results/Native ElGamal Observations.csv'); assert len(n)==200 and all(r['roundtrip_match']=='1' and r['test_key_valid']=='1' for r in n)
assert len({(r['bits'],r['key_trial']) for r in n})==10
c=read('Results/Curve Interoperability Observations.csv');assert len(c)==160 and all(r['expected']==r['observed'] for r in c)
assert sum(r['agreement']=='1' for r in c)==100
f=read('Results/Contract Decisions.csv');assert len(f)==36 and all(r['all_contracts']==r['expected'] for r in f)
assert len(read('Results/Contract Truth Table.csv'))==81
print('Verified frozen source checksums, 132 unique records, 360 native/curve observations, 36 labelled fixtures and 81 abstract states.')
