"""World Bank Projects & Operations (search API v3): full snapshot of all project records with all fields (fl=*).
Raw page responses are stored unchanged (one JSON string per line) with page hashes."""
import json, sys
from urllib.parse import urlencode
sys.path.insert(0, __import__("os").path.dirname(__file__))
from pifetch import RAW, Manifest, get, sha, now, write_jsonl_gz

out = RAW / "World Bank Projects"
out = out / "All fields"
m = Manifest(out, "WB01", "CC BY 4.0", True, "search.worldbank.org/api/v3/projects; all statuses; filtered later")
pages, seen, total, os_ = [], set(), None, 0
ROWS = 500
while True:
    url = "https://search.worldbank.org/api/v3/projects?" + urlencode({"format": "json", "rows": ROWS, "os": os_, "fl": "*"})
    body = get(url, pause=0.5)
    p = json.loads(body); recs = p.get("projects") or {}
    recs = {k: v for k, v in recs.items() if isinstance(v, dict)}
    if not recs: break
    dup = seen.intersection(recs)
    seen.update(recs)
    total = int(p["total"])
    m.request(url, body, len(recs))
    pages.append({"url": url, "retrieved_utc": now(), "sha256": sha(body), "duplicates_in_page": len(dup), "raw": body.decode("utf-8")})
    os_ += ROWS
    print(os_, len(seen), total, flush=True)
    if os_ >= total: break
n = write_jsonl_gz(out / "Projects API pages all fields.jsonl.gz", pages)
m.add_file(out / "Projects API pages all fields.jsonl.gz", records=len(seen), extra={"pages": n, "reported_total": total})
m.save(unique_projects=len(seen), reported_total=total, complete=len(seen) == total)
print("unique", len(seen), "total", total)
