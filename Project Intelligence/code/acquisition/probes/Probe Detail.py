"""Second probe: resource identifiers for FinancesOne datasets, IEG export links,
full WDS record schema and the structure of one ISR text file."""
import json, re, time, datetime as dt
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[2]
UA = {"User-Agent": "ProjectIntelligenceResearch/0.2 (academic; contact via GitHub)"}
def get(u, tries=4):
    for i in range(tries):
        try:
            with urlopen(Request(u, headers=UA), timeout=90) as r:
                return r.status, r.read()
        except Exception as e:
            err = repr(e)
            time.sleep(5 * (i + 1))
    return None, err.encode()
out = {}
for ds, slug in [("DS00053","ieg-world-bank-project-performance-ratings"),("DS00975","ibrd-statement-of-loans-and-guarantees-historical-data"),("DS00005","contract-awards-in-investment-project-financing")]:
    for u in [f"https://financesone.worldbank.org/{slug}/{ds}", f"https://financesone.worldbank.org/api-explorer?id={ds}"]:
        s, b = get(u); t = b.decode("utf-8","replace")
        out[u] = {"status": s, "rs": sorted(set(re.findall(r"RS\d{5}", t))),
                  "api": sorted(set(re.findall(r"https?://[^\"'\s<>]*apiservice[^\"'\s<>]*", t)))[:20],
                  "dl": sorted(set(re.findall(r"https?://[^\"'\s<>]*(?:\.csv|\.xlsx|download)[^\"'\s<>]*", t)))[:30]}
s, b = get("https://financesone.worldbank.org/data"); t = b.decode("utf-8","replace")
out["fone_ida"] = sorted(set(m for m in re.findall(r"/([a-z0-9-]*ida[a-z0-9-]*)/(DS\d{5})", t)))
out["fone_all_ds"] = sorted(set(re.findall(r"/([a-z0-9-]+)/(DS\d{5})", t)))[:400]
s, b = get("https://ieg.worldbankgroup.org/data"); t = b.decode("utf-8","replace")
out["ieg_links"] = sorted(set(re.findall(r"href=\"([^\"]+)\"", t)))
s, b = get("https://datacatalogapi.worldbank.org/ddhxext/DatasetView?dataset_unique_id=0037800")
out["ddh_0037800"] = {"status": s, "body": b[:20000].decode("utf-8","replace")}
for dt_ in ["Implementation%20Status%20and%20Results%20Report", "Project%20Paper", "Implementation%20Completion%20Report%20Review"]:
    s, b = get(f"https://search.worldbank.org/api/v3/wds?format=json&rows=1&os=3000&docty_exact={dt_}")
    out["wds_"+dt_] = json.loads(b)
isr = out["wds_Implementation%20Status%20and%20Results%20Report"]["documents"]
rec = [v for k, v in isr.items() if k.startswith("D")][0]
for key in ["txturl", "pdfurl"]:
    if rec.get(key):
        s, b = get(rec[key]); out["isr_"+key] = {"url": rec[key], "status": s, "bytes": len(b), "text": b[:15000].decode("utf-8","replace") if key=="txturl" else ""}
icr = out["wds_Implementation%20Completion%20Report%20Review"]["documents"]
rec = [v for k, v in icr.items() if k.startswith("D")][0]
if rec.get("txturl"):
    s, b = get(rec["txturl"]); out["icrr_txt"] = {"url": rec["txturl"], "status": s, "text": b[:6000].decode("utf-8","replace")}
s, b = get("https://www.gov.uk/api/content/government/collections/major-projects-data")
c = json.loads(b)
out["gov_links_keys"] = list(c.get("links", {}).keys())
docs = c.get("links", {}).get("documents", [])
out["gov_docs"] = [(d.get("base_path"), d.get("title"), d.get("public_updated_at")) for d in docs]
(ROOT/"datasets"/"metadata"/"endpoint probe detail.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
