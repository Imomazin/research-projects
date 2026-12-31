"""Repeat source GET requests to a *new* directory; frozen bytes are never overwritten.
The exact original study is reproduced from the archived source snapshot.
Fresh requests can return revised NVD or CVE records; review differences before comparing.
"""
import datetime, csv, hashlib, pathlib, time, urllib.request, argparse, json
ROOT=pathlib.Path(__file__).resolve().parent
def main():
 p=argparse.ArgumentParser();p.add_argument('destination',type=pathlib.Path); a=p.parse_args()
 a.destination.mkdir(parents=True,exist_ok=False)
 with (ROOT/'Sources'/'Source Manifest.csv').open() as f: rows=list(csv.DictReader(f))
 log=[]
 for r in rows:
  u=r['source_url']; record={'archive_member':r['archive_member'],'source_url':u,'retrieval_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
  try:
   with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Academic research reproducibility','Accept':'application/json'}),timeout=45) as resp:
    data=resp.read(); json.loads(data); (a.destination/r['archive_member']).write_bytes(data);record.update(status=resp.status,bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),matches_frozen=hashlib.sha256(data).hexdigest()==r['sha256'])
  except Exception as e:record.update(error=str(e))
  log.append(record)
  if 'services.nvd.nist.gov' in u:time.sleep(7)
 (a.destination/'Refresh Log.json').write_text(json.dumps(log,indent=2))
if __name__=='__main__':main()
