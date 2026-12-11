import argparse, hashlib, json, pathlib, time, urllib.request, datetime
p=argparse.ArgumentParser()
p.add_argument('--user-agent',required=True)
p.add_argument('--cik',nargs='+',required=True)
a=p.parse_args()
root=pathlib.Path(__file__).parent/'sec'
root.mkdir(exist_ok=True)
for cik in a.cik:
    cik=str(int(cik)).zfill(10)
    for kind,url in [('submissions',f'https://data.sec.gov/submissions/CIK{cik}.json'),('companyfacts',f'https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json')]:
        path=root/f'{cik}-{kind}.json'
        if path.exists(): continue
        try:
            req=urllib.request.Request(url,headers={'User-Agent':a.user_agent})
            with urllib.request.urlopen(req,timeout=60) as r: data=r.read()
            json.loads(data)
            path.write_bytes(data)
            path.with_suffix('.provenance.json').write_text(json.dumps({'url':url,'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data),'retrieved_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()},indent=2))
        except Exception as e:
            print(cik,kind,str(e))
        time.sleep(0.5)
