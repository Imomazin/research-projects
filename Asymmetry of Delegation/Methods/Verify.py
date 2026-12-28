import csv, datetime
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def read(path):
    with (root/(path+'.csv')).open() as h:
        rows=list(csv.DictReader(h))
        assert all(None not in r and None not in r.values() for r in rows)
        return rows
def study(name):
    return read('Study Three/'+name)
for name,n in [('Current inventory',3611),('Earlier inventory',1757),('Commercial reporting',900),('Candidate links',856),('Decision rules',31),('Baseline audit',24),('Sensitivity',26)]:
    assert len(study(name))==n,name
links=study('Candidate links')
assert len({r['row'] for r in links})==len({r['prior'] for r in links})==856
sources={r['Source'] for r in read('Methods/Documentary sources')}
sources.update('OMB '+r['Sheet row'] for r in study('Agency evidence'))
assert all(r['Source'] in sources for r in study('Decision rules'))
current=study('Current inventory')
assert sum(r['Class']=='Generative AI' for r in current)==850
assert all(not r['Agency'] for r in current if r['Disclosure'] in ('b','c','d'))
for r in study('Sensitivity'):
    assert sum(int(r[k]) for k in ['Deployed','Retired','Stage missing','Pilot or earlier'])==int(r['N'])
ids={row['Key'] for row in read('Benchmarks/Sources')}
for r in read('Benchmarks/Events'):
    assert set(r['Sources'].split(', '))<=ids
    assert (datetime.datetime.fromisoformat(r['End'])-datetime.datetime.fromisoformat(r['Start'])).days==int(r['Days'])
assert all(r['Source'] in ids for r in read('Benchmarks/Benchmarks'))
print('Counts, suppression, linkage uniqueness, source keys, interval arithmetic and sensitivity totals passed.')
