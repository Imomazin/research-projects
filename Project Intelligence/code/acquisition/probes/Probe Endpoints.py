"""Probe candidate public endpoints and record status, size and a response head.

Runs on a GitHub-hosted runner. Output: datasets/metadata/endpoint probes.json
"""
import json, datetime as dt, hashlib
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[2]
URLS = [
 "https://search.worldbank.org/api/v3/projects?format=json&rows=2&os=0",
 "https://search.worldbank.org/api/v3/wds?format=json&rows=2&docty_exact=Implementation%20Status%20and%20Results%20Report",
 "https://search.worldbank.org/api/v3/wds?format=json&rows=2&docty_exact=Project%20Paper",
 "https://search.worldbank.org/api/v3/wds?format=json&rows=0&fct=docty_exact",
 "https://datacatalogapi.worldbank.org/ddhxext/DatasetView?dataset_unique_id=0037800",
 "https://datacatalogapi.worldbank.org/ddhxext/DatasetView?dataset_unique_id=DS00053",
 "https://financesone.worldbank.org/api/v1/dataset/DS00053",
 "https://datacatalogapi.worldbank.org/dexapps/fone/api/apiservice?datasetId=DS00053&type=json&top=2&skip=0",
 "https://financesone.worldbank.org/api-explorer?id=DS00053",
 "https://ieg.worldbankgroup.org/data",
 "https://ieg.worldbankgroup.org/page/ieg-data-world-bank-project-lessons",
 "https://api.worldbank.org/v2/country/NGA/indicator/GOV_WGI_GE.EST?format=json&source=3&per_page=5",
 "https://api.worldbank.org/v2/sources/3/indicators?format=json&per_page=50",
 "https://www.gov.uk/api/content/government/collections/major-projects-data",
 "https://api.crossref.org/works?query.bibliographic=dynamic+capabilities+strategic+management&rows=1",
 "https://reproducibility.worldbank.org/catalog/427",
 "https://www.itdashboard.gov/api/v1/ITDB2/dataFeeds/portfolio?json=true",
]
out = []
for u in URLS:
    rec = {"url": u, "retrieved_utc": dt.datetime.now(dt.timezone.utc).isoformat()}
    try:
        with urlopen(Request(u, headers={"User-Agent": "ProjectIntelligenceResearch/0.2 (academic; contact via GitHub)"}), timeout=60) as r:
            body = r.read()
            rec.update(status=r.status, content_type=r.headers.get("Content-Type"), bytes=len(body),
                       sha256=hashlib.sha256(body).hexdigest(), head=body[:6000].decode("utf-8", "replace"))
    except Exception as e:
        rec.update(error=repr(e)[:500])
    out.append(rec)
p = ROOT / "datasets" / "metadata" / "endpoint probes.json"
p.write_text(json.dumps(out, indent=1), encoding="utf-8")
print(p)
