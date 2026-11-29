"""Second licence check with slow retries. Records the licence statements published for each
source dataset. Output: datasets/raw/Literature Verification/Dataset Licence Statements.json"""
import json, re, sys, time
sys.path.insert(0, __import__("os").path.dirname(__file__))
from pifetch import PROJECT, get, now

PAT = r"(Creative Commons[^\"<]{0,70}|CC[ -]BY[^\"<]{0,30}|Attribution 4\.0[^\"<]{0,30}|Open Government Licence[^\"<]{0,30}|open-government-licence[^\"<]{0,30}|license_?[Nn]ame\"?\s*:\s*\"[^\"]{0,80}|\"license\"\s*:\s*\{[^}]{0,200})"
SOURCES = [
    ("Projects and Operations (DDH dataset view)", "https://datacatalogapi.worldbank.org/ddhxext/DatasetView?dataset_unique_id=0037800"),
    ("IEG Project Performance Ratings (DDH dataset view)", "https://datacatalogapi.worldbank.org/ddhxext/DatasetView?dataset_unique_id=0038059"),
    ("IEG Project Performance Ratings (FinancesOne DS00053)", "https://financesone.worldbank.org/ieg-world-bank-project-performance-ratings/DS00053"),
    ("Worldwide Governance Indicators (DDH dataset view)", "https://datacatalogapi.worldbank.org/ddhxext/DatasetView?dataset_unique_id=0038026"),
    ("Worldwide Governance Indicators (publication page)", "https://www.worldbank.org/en/publication/worldwide-governance-indicators"),
    ("World Bank Terms of Use for Datasets", "https://www.worldbank.org/en/about/legal/terms-of-use-for-datasets"),
    ("Documents and Reports API page", "https://documents.worldbank.org/en/publication/documents-reports/api"),
    ("GOV.UK major projects collection (content API)", "https://www.gov.uk/api/content/government/collections/major-projects-data"),
    ("GOV.UK major projects collection (HTML)", "https://www.gov.uk/government/collections/major-projects-data"),
]
out = {}
for name, url in SOURCES:
    rec = {"url": url}
    for attempt in range(4):
        try:
            t = get(url, tries=1, timeout=120).decode("utf-8", "replace")
            rec["mentions"] = sorted(set(m.group(0).strip() for m in re.finditer(PAT, t)))[:12]
            rec["bytes"] = len(t)
            break
        except Exception as e:
            rec["error"] = repr(e)[:160]
            time.sleep(45 * (attempt + 1))
    out[name] = rec
    print(name, json.dumps(rec)[:600], flush=True)
    time.sleep(20)
p = PROJECT / "datasets" / "raw" / "Literature Verification" / "Dataset Licence Statements.json"
p.write_text(json.dumps({"retrieved": now(), "sources": out}, indent=1), encoding="utf-8")
