"""Verify every manuscript reference against Crossref (DOI record or bibliographic query)
and save full registry metadata for reference-list construction."""
import difflib, json, re, sys
from urllib.parse import quote, urlencode
sys.path.insert(0, __import__("os").path.dirname(__file__))
from pifetch import PROJECT, get, now
DOIS = ["10.1016/j.jbusres.2021.04.048","10.1108/sl-05-2026-0211","10.1093/aje/kwv254","10.1287/inte.4.3.28","10.1016/j.ijproman.2017.02.011",
"10.1287/orsc.2.1.71","10.1596/1813-9450-11289","10.1016/j.ijproman.2017.07.007","10.1108/sl-09-2026-0482","10.5465/amp.2013.0025",
"10.1177/0149206310385695","10.1002/smj.640","10.3390/engproc2026143068","10.1016/j.ijproman.2013.07.006","10.1016/j.jdeveco.2013.06.003",
"10.1016/s0304-3878(00)00082-1","10.1596/1813-9450-7001","10.1017/s002081831800036x","10.1002/pmj.21259","10.1186/s12916-019-1466-7",
"10.1177/0272989x06295361","10.1186/s12916-014-0241-z","10.1093/aje/kwm324","10.1017/s1876404511200046","10.1161/circulationaha.115.017719",
"10.1287/mnsc.39.1.17","10.1016/0030-5073(76)90005-2","10.1007/s11558-016-9256-x","10.1596/1813-9450-7726","10.1108/ijmpb-07-2025-0269"]
QUERIES = [("Musawir","Project governance and its role in enabling organizational strategy implementation: a systematic literature review"),
("Unger","Enforcing strategic fit of project portfolios by project termination: an empirical study on senior management involvement"),
("Weick","Sensemaking in organizations"), ("Dohm","Achieving business intelligence through project intelligence"),
("Ika","Critical success factors for World Bank projects: an empirical investigation")]
def rec(it, how):
    return {"how": how, "doi": it.get("DOI"), "title": " ".join((it.get("title") or [""]) + (it.get("subtitle") or [])),
            "authors": [f"{a.get('family','')}, {a.get('given','')}".strip(", ") for a in it.get("author", [])],
            "editors": [f"{a.get('family','')}, {a.get('given','')}" for a in it.get("editor", [])],
            "year": ((it.get("published-print") or it.get("published-online") or it.get("issued") or {}).get("date-parts") or [[None]])[0][0],
            "issued": (it.get("issued", {}).get("date-parts") or [[None]])[0], "venue": (it.get("container-title") or [""])[0],
            "volume": it.get("volume"), "issue": it.get("issue"), "pages": it.get("page"), "article": it.get("article-number"),
            "type": it.get("type"), "publisher": it.get("publisher"), "isbn": it.get("ISBN")}
out = []
for d in DOIS:
    try: out.append(rec(json.loads(get("https://api.crossref.org/works/" + quote(d, safe="") + "?mailto=research-projects@users.noreply.github.com", tries=3, pause=0.3))["message"], "doi"))
    except Exception as e: out.append({"how": "doi", "doi": d, "error": repr(e)[:200]})
    print(out[-1].get("title", out[-1].get("error"))[:80], flush=True)
for fam, t in QUERIES:
    try:
        items = json.loads(get("https://api.crossref.org/works?" + urlencode({"query.bibliographic": t, "query.author": fam, "rows": 5, "mailto": "research-projects@users.noreply.github.com"}), pause=0.3))["message"]["items"]
        for it in items:
            r = rec(it, f"query:{fam}"); r["similarity"] = round(difflib.SequenceMatcher(None, r["title"].lower(), t.lower()).ratio(), 3); out.append(r)
    except Exception as e: out.append({"how": f"query:{fam}", "error": repr(e)[:200]})
p = PROJECT / "datasets" / "raw" / "Literature Verification"; p.mkdir(parents=True, exist_ok=True)
(p / "Manuscript reference records.json").write_text(json.dumps({"retrieved": now(), "records": out}, indent=1), encoding="utf-8")
