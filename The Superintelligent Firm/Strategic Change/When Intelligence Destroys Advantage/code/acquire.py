"""Download immutable source snapshots; no synthetic substitutions."""
import argparse, hashlib, json, pathlib, time, urllib.request, csv
from datetime import datetime, timezone
ROOT=pathlib.Path(__file__).resolve().parents[1]
def fetch(url, dest, agent):
    req=urllib.request.Request(url,headers={"User-Agent":agent,"Accept-Encoding":"identity"})
    with urllib.request.urlopen(req,timeout=180) as r:
        b=r.read()
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_bytes(b)
    return {"url":url,"file":str(dest.relative_to(ROOT)),"bytes":len(b),"sha256":hashlib.sha256(b).hexdigest()}
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--sec-agent",help="Real researcher name and contact email required by SEC")
    p.add_argument("--cik-file",type=pathlib.Path)
    a=p.parse_args()
    stamp=datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out=ROOT/"data"/"snapshots"/stamp
    out.mkdir(parents=True,exist_ok=False)
    records=[]
    def get(url,name,agent):
        try:
            rec=fetch(url,out/name,agent)
            records.append(rec)
        except Exception as e:
            records.append({"url":url,"error":str(e)})
    for code in ["isoc_eb_ai","isoc_eb_ain2"]:
        get("https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"+code+"?lang=EN",code+".json","Academic research data acquisition")
    if a.sec_agent and a.cik_file:
        for row in csv.DictReader(a.cik_file.open()):
            cik=str(int(row["cik"])).zfill(10)
            for kind,url in [("facts","https://data.sec.gov/api/xbrl/companyfacts/CIK"+cik+".json"),("submissions","https://data.sec.gov/submissions/CIK"+cik+".json")]:
                get(url,cik+"_"+kind+".json",a.sec_agent)
                time.sleep(.25)
    (out/"manifest.json").write_text(json.dumps(records,indent=2))
    if any("error" in r for r in records): raise SystemExit("Acquisition incomplete; inspect manifest")
if __name__=="__main__": main()
