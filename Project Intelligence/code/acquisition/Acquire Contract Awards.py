"""Contract Awards in Investment Project Financing since FY2020 (DS00005 RS00005).
Raw CSV hashed; aggregated to project x fiscal year for the supplementary cohort."""
import csv, io, sys
from collections import defaultdict
sys.path.insert(0, __import__("os").path.dirname(__file__))
from pifetch import RAW, Manifest, get, sha, write_jsonl_gz

out = RAW / "World Bank Contract Awards"
m = Manifest(out, "WB06", "CC BY 4.0", True, "Aggregated; raw CSV hash recorded")
url = "https://financesonefiles.worldbank.org/f-one/DS00005/RS00005/Contract_Awards_in_Investment_Project_Financing__Since_FY_2020_.csv"
b = get(url, timeout=600); m.request(url, b)
rd = csv.DictReader(io.StringIO(b.decode("utf-8-sig", "replace"))); cols = rd.fieldnames
lc = {c.lower(): c for c in cols}
pid = next((lc[k] for k in lc if k == "project id"), None)
fy = next((lc[k] for k in lc if "fiscal year" in k), None)
amt = next((lc[k] for k in lc if "supplier contract amount" in k and "usd" in k), None) or next((lc[k] for k in lc if "amount" in k), None)
method = next((lc[k] for k in lc if "procurement method" in k), None)
agg = defaultdict(lambda: {"contracts": 0, "amount_usd": 0.0, "methods": defaultdict(int)}); n = 0
for r in rd:
    n += 1; a = agg[(r.get(pid, ""), r.get(fy, ""))]; a["contracts"] += 1
    try: a["amount_usd"] += float((r.get(amt) or "0").replace(",", ""))
    except ValueError: pass
    if method: a["methods"][r.get(method, "")] += 1
rows = [{"project_id": k[0], "fiscal_year": k[1], "contracts": v["contracts"], "amount_usd": v["amount_usd"], "methods": dict(v["methods"])} for k, v in agg.items()]
path = out / "Contract awards project year aggregates.jsonl.gz"
write_jsonl_gz(path, rows); m.add_file(path, records=len(rows))
m.save(raw_rows=n, raw_bytes=len(b), raw_sha256=sha(b), columns=cols, used={"project": pid, "fy": fy, "amount": amt, "method": method})
