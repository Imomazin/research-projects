"""Worldwide Governance Indicators via World Bank API v2 (source 3): estimates and
standard errors for six dimensions, all economies, all years in the current vintage."""
import json, sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from pifetch import RAW, Manifest, get, write_jsonl_gz

out = RAW / "Worldwide Governance Indicators"
m = Manifest(out, "WB07", "CC BY 4.0", True, "api.worldbank.org/v2 source=3; vintage per lastupdated")
dims = ["CC", "GE", "PV", "RL", "RQ", "VA"]
rows, last = [], set()
for d in dims:
    for kind in ["EST", "SE"]:
        ind = f"GOV_WGI_{d}.{kind}"
        page = 1
        while True:
            url = f"https://api.worldbank.org/v2/country/all/indicator/{ind}?format=json&source=3&per_page=20000&page={page}"
            b = get(url, pause=0.5); j = json.loads(b); m.request(url, b)
            meta, data = j[0], (j[1] or [])
            last.add(meta.get("lastupdated"))
            for r in data:
                rows.append({"indicator": ind, "iso3": r.get("countryiso3code"), "country": r["country"]["value"],
                             "year": r.get("date"), "value": r.get("value")})
            if page >= int(meta.get("pages", 1)): break
            page += 1
        print(ind, len(rows), flush=True)
path = out / "WGI long.jsonl.gz"
n = write_jsonl_gz(path, rows)
m.add_file(path, records=n)
m.save(vintage_lastupdated=sorted(x for x in last if x))
