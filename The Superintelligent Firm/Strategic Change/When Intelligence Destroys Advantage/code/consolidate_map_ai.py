from pathlib import Path
import csv, re, json, collections
root=Path(__file__).resolve().parents[1]
raw=root/'data/raw'
files=[(2,1001,raw/'map_ai_adoption_first_1000.csv')]
for p in raw.glob('map_ai_adoption_lines_*.csv'):
    a,b=map(int,re.findall(r'\d+',p.stem))
    files.append((a,b,p))
files.sort()
expected=2
rows=[]
header=['classification','code','digit_level','country','year','ai_adoption_share','n_firms']
for a,b,p in files:
    assert a==expected,(a,expected)
    with p.open(newline='',encoding='utf-8') as f:
        reader=csv.DictReader(f)
        assert reader.fieldnames==header,p
        chunk=list(reader)
    assert len(chunk)==b-a+1,p
    rows.extend(chunk)
    expected=b+1
assert len(rows)==60584
keys=collections.Counter(tuple(r[k] for k in header[:5]) for r in rows)
missing=collections.Counter(k for r in rows for k in header if not r[k].strip())
invalid=[]
for i,r in enumerate(rows,2):
    try:
        if r['ai_adoption_share'] and not 0<=float(r['ai_adoption_share'])<=1: invalid.append(i)
        if r['n_firms'] and int(r['n_firms'])<0: invalid.append(i)
    except ValueError: invalid.append(i)
out=root/'data/processed'
out.mkdir(parents=True,exist_ok=True)
report=dict(rows=len(rows),files=len(files),duplicate_keys=sum(v-1 for v in keys.values()),missing=dict(missing),invalid_rows=invalid,countries=dict(collections.Counter(r['country'] for r in rows)),years=dict(collections.Counter(r['year'] for r in rows)))
(out/'map_ai_validation.json').write_text(json.dumps(report,indent=2))
assert not invalid and not report['duplicate_keys'],report
with (out/'map_ai_adoption_master.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=header);w.writeheader();w.writerows(rows)
print(json.dumps(report,indent=2))
