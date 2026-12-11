import urllib.request, hashlib, pathlib
root=pathlib.Path(__file__).parent / "local-only"
root.mkdir(exist_ok=True)
sources=[("haiid_dataset.csv","320e0f9be42bab5e2688d2dec89ae65bc4db06bb"),("haiid_dataset_description.csv",None),("haiid.py",None)]
for name, expected in sources:
    url="https://raw.githubusercontent.com/kailas-v/human-ai-interactions/main/"+name
    data=urllib.request.urlopen(url).read()
    blob=hashlib.sha1(("blob "+str(len(data))+"\0").encode()+data).hexdigest()
    if expected and blob!=expected: raise ValueError((name,blob,expected))
    (root/name).write_bytes(data)
    print(name,len(data),blob)
# Public research release; redistribution licence not verified. Keep raw files local.
