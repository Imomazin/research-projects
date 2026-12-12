"""Second verification pass: look up specific journal records by DOI in Crossref and keep
the registry metadata. A DOI here is only a lookup key; a record counts as verified only
if Crossref returns it and its title matches the expected title."""
import difflib, json, re, sys
from urllib.parse import quote
sys.path.insert(0, __import__("os").path.dirname(__file__))
from pifetch import PROJECT, get, now

LOOKUPS = [
("Dynamic capabilities and strategic management", "10.1002/(SICI)1097-0266(199708)18:7<509::AID-SMJ882>3.0.CO;2-Z"),
("Explicating dynamic capabilities", "10.1002/smj.640"),
("Dynamic capabilities: what are they?", "10.1002/1097-0266(200010/11)21:10/11<1105::AID-SMJ133>3.0.CO;2-E"),
("Organizing and the process of sensemaking", "10.1287/orsc.1050.0133"),
("Timid choices and bold forecasts", "10.1287/mnsc.39.1.17"),
("Making fast strategic decisions in high-velocity environments", "10.5465/256434"),
("Making fast strategic decisions in high-velocity environments", "10.2307/256434"),
("Good countries or good projects? Macro and micro correlates of World Bank project performance", "10.1016/j.jdeveco.2013.06.003"),
("Good countries or good projects? Comparing macro and micro correlates", "10.1007/s11558-016-9256-x"),
("Organizational ambidexterity: past, present, and future", "10.5465/amp.2013.0025"),
("Resource orchestration to create competitive advantage", "10.1177/0149206310385695"),
("Underestimating costs in public works projects: error or lie?", "10.1080/01944360208976273"),
("Governance and governmentality in projects", "10.1016/j.ijproman.2017.01.007"),
("Project control practices to enable sustainable project management", "10.1108/ijmpb-07-2025-0269"),
("Infrastructure transparency initiative and anticorruption in public infrastructure project", "10.1108/ecam-02-2025-0273"),
("HRM operational models and practices to enable strategic agility in PBOs", "10.1016/j.jbusres.2021.04.048"),
("Integrative leadership in complex adaptive systems", "10.1108/sl-03-2025-0049"),
("Strategy in motion: an auditable decision architecture", "10.1108/sl-05-2026-0211"),
("Optimizing the integrity of safety critical petroleum assets", "10.1109/tem.2018.2839518"),
("Neither too little, nor too late", "10.1596/1813-9450-11289"),
("Why software projects escalate", "10.2307/3250950"),
]
def norm(s): return re.sub(r"[^a-z0-9 ]", "", re.sub(r"<[^>]+>", "", (s or "")).lower())
out = []
for expect, doi in LOOKUPS:
    url = "https://api.crossref.org/works/" + quote(doi, safe="") + "?mailto=research-projects@users.noreply.github.com"
    try:
        it = json.loads(get(url, tries=3, pause=0.3))["message"]
    except Exception as e:
        out.append({"expected_title": expect, "doi_key": doi, "verified": False, "error": repr(e)[:200]}); continue
    t = " ".join((it.get("title") or [""]) + (it.get("subtitle") or []))
    sim = max(difflib.SequenceMatcher(None, norm(t)[:len(norm(expect))], norm(expect)).ratio(),
              difflib.SequenceMatcher(None, norm(t), norm(expect)).ratio())
    rec = {"expected_title": expect, "doi": it.get("DOI"), "title": t, "similarity": round(sim, 3), "verified": sim >= 0.9,
           "authors": [f"{a.get('family','')}, {a.get('given','')}".strip(", ") for a in it.get("author", [])],
           "year": ((it.get("published-print") or it.get("published-online") or it.get("issued") or {}).get("date-parts") or [[None]])[0][0],
           "venue": (it.get("container-title") or [""])[0], "volume": it.get("volume"), "issue": it.get("issue"),
           "pages": it.get("page"), "type": it.get("type"), "publisher": it.get("publisher")}
    out.append(rec); print(rec["verified"], rec["similarity"], rec["year"], rec["venue"][:40], t[:60], flush=True)
p = PROJECT / "datasets" / "raw" / "Literature Verification"; p.mkdir(parents=True, exist_ok=True)
(p / "Crossref record lookups.json").write_text(json.dumps({"retrieved": now(), "records": out}, indent=1), encoding="utf-8")
