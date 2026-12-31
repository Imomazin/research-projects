from pathlib import Path
import sqlite3,pandas as pd
R=Path(__file__).resolve().parent
out=R/'outputs'
w=pd.read_csv(out/'Window Screening.csv')
keys=['setup','dataset','from_model','to_model','coverage']
cols=['n','selected','base_returns','cadence_returns','common_selected','changed_selected','base_future_gross','cadence_future_gross']
s=w.groupby(keys,as_index=False)[cols].sum(min_count=1)
s['base_precision']=s.base_returns/s.selected
s['cadence_precision']=s.cadence_returns/s.selected
s['changed_share']=s.changed_selected/s.selected
s.to_csv(out/'Capacity Summary.csv',index=False,float_format='%.8f')
db=R/'Research Database.sqlite'
if db.exists():db.unlink()
with sqlite3.connect(db) as c:
 for f in sorted(out.glob('*.csv'))+ [R/'Sources.csv']:
  pd.read_csv(f).to_sql(f.stem,index=False,con=c,if_exists='replace')
 assert c.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
 (R/'Research Database.sql').write_text('\n'.join(c.iterdump())+'\n')
print('Aggregate SQLite archive created.')
