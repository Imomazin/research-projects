"""World Bank Documents & Reports (WDS API v3): metadata for ISRs, Project Papers
(including restructuring papers) and ICR Reviews. Partitioned by document year to
avoid deep paging; raw pages stored unchanged."""
import json, sys
from urllib.parse import urlencode
sys.path.insert(0, __import__("os").path.dirname(__file__))
from pifetch import RAW, Manifest, get, sha, now, write_jsonl_gz

TYPES = {"Implementation Status and Results Report": "ISR",
         "Project Paper": "Project Paper",
         "Implementation Completion Report Review": "ICR Review"}
out = RAW / "World Bank Documents Metadata"
m = Manifest(out, "WB03 WB04", "Metadata: World Bank Terms of Use for Datasets (CC BY 4.0); documents individually licensed",
             True, "search.worldbank.org/api/v3/wds; docty_exact filter; year partitions on docdt")
summary = {}
for docty, label in TYPES.items():
    pages, ids = [], set()
    url0 = "https://search.worldbank.org/api/v3/wds?" + urlencode({"format": "json", "rows": 0, "docty_exact": docty})
    grand = int(json.loads(get(url0))["total"])
    for year in range(1990, 2027):
        os_ = 0
        while True:
            url = "https://search.worldbank.org/api/v3/wds?" + urlencode({"format": "json", "rows": 500, "os": os_,
                  "docty_exact": docty, "strdate": f"{year}-01-01", "enddate": f"{year}-12-31"})
            body = get(url, pause=0.3); p = json.loads(body)
            docs = {k: v for k, v in (p.get("documents") or {}).items() if k.startswith("D") and isinstance(v, dict)}
            if not docs: break
            ids.update(docs); m.request(url, body, len(docs))
            pages.append({"url": url, "year": year, "retrieved_utc": now(), "sha256": sha(body), "raw": body.decode("utf-8")})
            os_ += 500
            if os_ >= int(p["total"]): break
        print(label, year, len(ids), flush=True)
    path = out / f"WDS pages {label}.jsonl.gz"
    write_jsonl_gz(path, pages)
    m.add_file(path, records=len(ids), extra={"docty": docty, "reported_total_unpartitioned": grand})
    summary[label] = {"unique": len(ids), "reported_total": grand}
m.save(summary=summary)
print(summary)
