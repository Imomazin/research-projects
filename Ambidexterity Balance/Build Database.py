from pathlib import Path
import sqlite3,pandas as pd
R=Path(__file__).resolve().parent;db=R/'Research Database.sqlite'
if db.exists():db.unlink()
with sqlite3.connect(db) as c:
 for f in sorted((R/'outputs').glob('*.csv'))+[R/'Sources.csv']:
  pd.read_csv(f).to_sql(f.stem,index=False,con=c,if_exists='replace')
 assert c.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
 (R/'Research Database.sql').write_text('\n'.join(c.iterdump())+'\n')
print('Aggregate SQLite archive created.')
