import pathlib, urllib.request, hashlib, json, datetime
root=pathlib.Path(__file__).parent/'external'
root.mkdir(exist_ok=True)
sources={
'AIOE_DataAppendix.xlsx':'https://raw.githubusercontent.com/AIOE-Data/AIOE/main/AIOE_DataAppendix.xlsx',
'Language_Modeling_AIOE.xlsx':'https://raw.githubusercontent.com/AIOE-Data/AIOE/main/Language%20Modeling%20AIOE%20and%20AIIE.xlsx',
'Image_Generation_AIOE.xlsx':'https://raw.githubusercontent.com/AIOE-Data/AIOE/main/Image%20Generation%20AIOE%20and%20AIIE.xlsx',
}
for name,url in sources.items():
    try:
        with urllib.request.urlopen(url,timeout=120) as r: data=r.read()
        if not data.startswith(b'PK'): raise ValueError('Not an XLSX archive')
        (root/name).write_bytes(data)
        (root/(name+'.json')).write_text(json.dumps({'url':url,'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data),'retrieved_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'redistribution':'verify upstream terms before committing'},indent=2))
    except Exception as e: print(name,e)
