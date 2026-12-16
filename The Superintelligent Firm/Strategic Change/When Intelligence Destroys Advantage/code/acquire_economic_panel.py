import urllib.request,json,hashlib
from pathlib import Path
from urllib.parse import urlencode
root=Path(__file__).resolve().parents[1]
out=root/'data/processed/economic-source'
out.mkdir(parents=True,exist_ok=True)
manifest=[]
for dataset in ['sbs_ovw_act','sbs_sc_ovw']:
    for country in ['BE','DE','FR','NL']:
        params=urlencode([('lang','EN'),('geo',country),('sinceTimePeriod','2021'),('untilTimePeriod','2024')])
        url='https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/'+dataset+'?'+params
        try:
            with urllib.request.urlopen(url,timeout=120) as r: b=r.read()
            d=json.loads(b)
            assert 'value' in d and 'dimension' in d
            p=out/f'{dataset}_{country}.json'
            p.write_bytes(b)
            manifest.append(dict(dataset=dataset,country=country,url=url,values=len(d['value']),dimensions=d['id'],sha256=hashlib.sha256(b).hexdigest()))
        except Exception as e:
            manifest.append(dict(dataset=dataset,country=country,url=url,error=str(e)))
(out/'manifest.json').write_text(json.dumps(manifest,indent=2))
print(json.dumps(manifest,indent=2))
assert all('error' not in x for x in manifest)
