from pathlib import Path
import sqlite3,pandas as pd
R=Path(__file__).resolve().parent;O=R/'outputs';p=R/'Research Database.sqlite'
if p.exists():p.unlink()
with sqlite3.connect(p) as con:
 for f in sorted(O.glob('*.csv')):
  df=pd.read_csv(f);df.to_sql(f.stem,con,index=False)
  print(f.stem,len(df))
 for name in ['Sources.csv']:
  pd.read_csv(R/name).to_sql(Path(name).stem,con,index=False)
 pd.read_csv(R/'References.tsv',sep='\t',names=['key','authors','title','venue','url']).to_sql('Bibliographic Register',con,index=False)
 con.execute('CREATE INDEX decisions_index ON "Decision Agreement"(dataset,configuration,trial,threshold)')
 con.execute('CREATE INDEX batches_index ON "Batch Results"(dataset,configuration,phase,trial)')
 con.execute('CREATE VIEW "Test decision fidelity" AS SELECT dataset,configuration,trial,threshold,quantized,n,flips,1.0*flips/n AS flip_rate,1.0*deferred/n AS defer_rate,accepted_flips,error_exceeds_guard FROM "Decision Agreement"')
 con.execute('CREATE VIEW "Test batch efficiency" AS SELECT dataset,configuration,quantized,SUM(rows) AS records,SUM(total_ms)/SUM(rows) AS ms_per_record,1.0*(SUM(input_bytes)+SUM(output_bytes))/SUM(rows) AS bytes_per_record FROM "Batch Results" WHERE phase=\'Test\' GROUP BY dataset,configuration,quantized')
 (R/'Research Database.sql').write_text('\n'.join(con.iterdump())+'\n')
 assert con.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
