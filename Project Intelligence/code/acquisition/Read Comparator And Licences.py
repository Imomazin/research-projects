"""Fetch the Martin, Leguia and Han (2026) working paper text (CC BY 3.0 IGO, World Bank) to
document the comparator design, print structured excerpts to the job log and verify new
references and dataset licence statements. Nothing from the paper is stored in the repository."""
import io, json, re, sys
from urllib.parse import quote, urlencode
sys.path.insert(0, __import__("os").path.dirname(__file__))
from pifetch import PROJECT, get, now
import pdfplumber
q = "https://search.worldbank.org/api/v3/wds?" + urlencode({"format": "json", "qterm": "Neither Too Little, nor Too Late Restructuring as a Reflex for Outcomes", "rows": 5})
docs = json.loads(get(q)).get("documents", {})
pdf = None
for k, v in docs.items():
    if isinstance(v, dict) and "Reflex" in str(v.get("display_title", "")) and v.get("pdfurl"):
        pdf = v["pdfurl"]; print("DOC", v.get("display_title"), v.get("docdt"), pdf); break
if pdf:
    b = get(pdf.replace("http://", "https://"), timeout=300)
    with pdfplumber.open(io.BytesIO(b)) as p:
        txt = "\n".join((pg.extract_text() or "") for pg in p.pages)
    print("PAGES", len(p.pages) if False else "", "CHARS", len(txt))
    i = txt.find("Abstract"); print("=====ABSTRACT\n", txt[i:i + 2500])
    for key in ["Data", "data", "sample", "Methodology", "identification", "event study", "staggered", "difference-in-differences", "Conclusion", "Conclusions", "restricted", "confidential", "internal", "Operations Portal", "ISR ratings", "timing", "early", "late"]:
        for m in list(re.finditer(key, txt))[:3]:
            print(f"=====[{key} @ {m.start()}]\n", txt[max(0, m.start() - 300): m.start() + 900].replace("\n", " "))
    j = txt.rfind("Conclusion"); print("=====CONCLUSION\n", txt[j:j + 4000])
DOIS = ["10.1002/(sici)1097-0266(199707)18:1+<187::aid-smj936>3.0.co;2-k", "10.2307/1884852", "10.1002/smj.1974", "10.1287/orsc.1060.0172",
        "10.1287/orsc.1050.0133", "10.1016/j.ijproman.2006.08.002"]
QUERIES = [("Ocasio", "Towards an attention-based view of the firm"), ("Simon", "A behavioral model of rational choice"),
           ("Joseph", "Architecture, attention, and adaptation in the multibusiness firm"), ("Cyert", "A behavioral theory of the firm"),
           ("Ocasio", "Attention to attention"), ("Barnett", "An attention-based view of real options reasoning")]
recs = []
for d in DOIS:
    try:
        it = json.loads(get("https://api.crossref.org/works/" + quote(d, safe="") + "?mailto=research-projects@users.noreply.github.com", tries=3))["message"]
        recs.append({"doi": it.get("DOI"), "title": (it.get("title") or [""])[0], "authors": [f"{a.get('family','')}, {a.get('given','')}" for a in it.get("author", [])],
                     "year": (it.get("issued", {}).get("date-parts") or [[None]])[0][0], "venue": (it.get("container-title") or [""])[0], "volume": it.get("volume"), "issue": it.get("issue"), "pages": it.get("page")})
    except Exception as e:
        recs.append({"doi": d, "error": repr(e)[:150]})
for fam, t in QUERIES:
    items = json.loads(get("https://api.crossref.org/works?" + urlencode({"query.bibliographic": t, "query.author": fam, "rows": 3, "mailto": "research-projects@users.noreply.github.com"})))["message"]["items"]
    for it in items:
        recs.append({"query": t, "doi": it.get("DOI"), "title": (it.get("title") or [""])[0], "authors": [f"{a.get('family','')}, {a.get('given','')}" for a in it.get("author", [])],
                     "year": (it.get("issued", {}).get("date-parts") or [[None]])[0][0], "venue": (it.get("container-title") or [""])[0], "volume": it.get("volume"), "issue": it.get("issue"), "pages": it.get("page"), "type": it.get("type")})
lic = {}
for name, url in [("Projects", "https://datacatalogapi.worldbank.org/ddhxext/DatasetView?dataset_unique_id=0037800"),
                  ("IEG ratings", "https://datacatalogapi.worldbank.org/ddhxext/DatasetView?dataset_unique_id=0038059"),
                  ("IBRD statements", "https://financesone.worldbank.org/ibrd-statement-of-loans-and-guarantees-historical-data/DS00975"),
                  ("IDA statements", "https://financesone.worldbank.org/ida-statement-of-credits-grants-and-guarantees-historical-data/DS00976"),
                  ("Contract awards", "https://financesone.worldbank.org/contract-awards-in-investment-project-financing/DS00005"),
                  ("WGI", "https://datacatalogapi.worldbank.org/ddhxext/DatasetView?dataset_unique_id=0038026"),
                  ("Documents terms", "https://www.worldbank.org/en/about/legal/terms-of-use-for-datasets"),
                  ("Documents and reports", "https://documents.worldbank.org/en/publication/documents-reports/terms-of-use")]:
    try:
        t = get(url, tries=2).decode("utf-8", "replace")
        lic[name] = {"url": url, "mentions": sorted(set(m.group(0) for m in re.finditer(r"(Creative Commons[^\"<]{0,60}|CC[ -]BY[^\"<]{0,25}|Attribution 4\.0[^\"<]{0,30}|Open Government Licence[^\"<]{0,20})", t)))[:8]}
    except Exception as e:
        lic[name] = {"url": url, "error": repr(e)[:150]}
try:
    t = get("https://www.gov.uk/api/content/government/collections/major-projects-data").decode()
    lic["UK collection"] = {"mentions": ["Open Government Licence" if "open-government-licence" in t.lower() else "check footer"]}
except Exception as e:
    lic["UK collection"] = {"error": repr(e)[:150]}
out = PROJECT / "datasets" / "raw" / "Literature Verification"
(out / "Attention View And Licence Checks.json").write_text(json.dumps({"retrieved": now(), "references": recs, "licences": lic}, indent=1), encoding="utf-8")
print(json.dumps(lic, indent=1))
