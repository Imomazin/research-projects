"""Assess whether US federal IT Dashboard data feeds offer historical, comparable records.
Records endpoint status only; no data used unless the audit passes."""
import json, sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from pifetch import RAW, Manifest, get
out = RAW / "US IT Dashboard Assessment"
m = Manifest(out, "US01", "US federal public data (verify)", None, "Feasibility assessment only")
res = []
for u in ["https://www.itdashboard.gov/data-feeds", "https://www.itdashboard.gov/api/v1/ITDB2/dataFeeds/investments?json=true",
          "https://www.itdashboard.gov/drupal/data/datafeeds", "https://itdashboard.gov/api/v1/ITDB2/dataFeeds/projects?json=true"]:
    try:
        b = get(u, tries=2); res.append({"url": u, "bytes": len(b), "head": b[:4000].decode("utf-8", "replace")})
    except Exception as e:
        res.append({"url": u, "error": repr(e)})
m.save(results=res)
