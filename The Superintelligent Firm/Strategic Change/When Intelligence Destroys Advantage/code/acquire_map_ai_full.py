import csv, hashlib, json, urllib.request
from pathlib import Path
root=Path(__file__).resolve().parents[1]
out=root/'data/processed/map-ai-full'
out.mkdir(parents=True,exist_ok=True)
manifest=[{"name":"ai_adoption_share_by_industry_country.csv","sha":"b938c3d880b7305910a15f7aa8c77a3d4cefa968","size":2685230,"url":"https://raw.githubusercontent.com/MAP-AI-data/data/main/ai_adoption_share_by_industry_country.csv"},{"name":"ai_adoption_share_by_nuts_region.csv","sha":"0328b0e1beec00132a0dd465b1ae5c5667d678b0","size":270900,"url":"https://raw.githubusercontent.com/MAP-AI-data/data/main/ai_adoption_share_by_nuts_region.csv"},{"name":"ai_role_share_by_industry_country.csv","sha":"1396f6b4c545e096e03cd6f7b3b9eb095007fa04","size":39606699,"url":"https://raw.githubusercontent.com/MAP-AI-data/data/main/ai_role_share_by_industry_country.csv"},{"name":"ai_role_share_by_nuts_region.csv","sha":"feaae762336e343f7d9a24f145403a1629e60821","size":4366210,"url":"https://raw.githubusercontent.com/MAP-AI-data/data/main/ai_role_share_by_nuts_region.csv"},{"name":"ai_type_share_by_industry_country.csv","sha":"c26f192f75ae38dc28d863dc5afd272ae6d60370","size":56679719,"url":"https://raw.githubusercontent.com/MAP-AI-data/data/main/ai_type_share_by_industry_country.csv"},{"name":"ai_type_share_by_nuts_region.csv","sha":"3dd401ccdcc83ef6f9cb5de91780c07e5698f0ec","size":6316439,"url":"https://raw.githubusercontent.com/MAP-AI-data/data/main/ai_type_share_by_nuts_region.csv"}]
report=[]
for item in manifest:
    p=out/item['name']
    with urllib.request.urlopen(item['url'],timeout=120) as r:
        b=r.read()
    assert len(b)==item['size'],item
    assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==item['sha'],item
    p.write_bytes(b)
    with p.open(newline='',encoding='utf-8') as f:
        reader=csv.reader(f); header=next(reader); n=sum(1 for row in reader)
    report.append(dict(name=p.name,rows=n,header=header,sha256=hashlib.sha256(b).hexdigest()))
(out/'manifest.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
