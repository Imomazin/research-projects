from pathlib import Path
import sqlite3, pandas as pd
root=Path(__file__).resolve().parent
db=root/'Research Database.sqlite'
if db.exists(): db.unlink()
with sqlite3.connect(db) as con:
    for folder in ('data','outputs'):
        for f in sorted((root/folder).glob('*.csv')):
            pd.read_csv(f).to_sql(f.stem,con,index=False,if_exists='replace')
    assert con.execute("PRAGMA integrity_check").fetchone()[0]=='ok'
    (root/'Research Database.sql').write_text('\n'.join(con.iterdump())+'\n',encoding='utf-8')
