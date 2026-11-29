"""Assemble the literature and originality matrix from Crossref-verified records only.
Bibliographic fields come from Crossref; the stream, use and distinction columns are the
research team's annotations for author review. Unverified candidates are listed separately.
Run: python "code/literature/Build Literature Matrix.py" """
import json, re
from pathlib import Path
import pandas as pd
P = Path(__file__).resolve().parents[2]; L = P / "datasets" / "raw" / "Literature Verification"
a = json.loads((L / "Crossref verification.json").read_text())["candidates"]
b = json.loads((L / "Crossref record lookups.json").read_text())["records"]
NOTES = {  # doi (lower case) -> (stream, use in this study, distinction from this study)
"10.1002/(sici)1097-0266(199708)18:7<509::aid-smj882>3.0.co;2-z": ("Dynamic capabilities", "Anchor for sensing, seizing and reconfiguring", "Firm-level theory; no project-signal measurement"),
"10.1002/smj.640": ("Dynamic capabilities", "Microfoundations of sensing and seizing map onto warning and response", "Conceptual; this study observes recorded signals and responses"),
"10.1002/1097-0266(200010/11)21:10/11<1105::aid-smj133>3.0.co;2-e": ("Dynamic capabilities", "Capabilities as identifiable routines; supports routine-based operationalisation", "No empirical test in project portfolios"),
"10.1287/inte.4.3.28": ("Information processing", "Information processing demands under uncertainty", "Design theory; no longitudinal signal data"),
"10.2307/257550": ("Information processing", "Fit between information requirements and processing capacity", "Conceptual"),
"10.1287/orsc.1050.0133": ("Sensemaking", "Interpretation of ambiguous signals before action", "Qualitative; this study measures signal-to-response delay"),
"10.2307/258441": ("Sensemaking", "Organisations as interpretation systems (scanning, interpretation, learning)", "Conceptual"),
"10.5465/amr.2007.23466005": ("Resource orchestration", "Structuring, bundling and leveraging resources", "Firm resources; not project supervision"),
"10.1177/0149206310385695": ("Resource orchestration", "Orchestration breadth and depth", "Conceptual synthesis"),
"10.1016/j.ijproman.2013.07.006": ("Project governance", "Governance framework linking portfolio, project and sponsor roles", "Conceptual; no outcome prediction"),
"10.1016/j.ijproman.2017.01.007": ("Project governance", "Governance and governmentality profiles and success", "Survey data; this study uses administrative records"),
"10.1016/j.ijproman.2015.03.005": ("Project governance", "Governance context moderates methodology-success link", "Survey data"),
"10.1177/8756972819896113": ("Major project performance", "Causes and cures of poor megaproject performance", "Review; no time-stamped signals"),
"10.1002/pmj.21409": ("Major project performance", "Systematic optimism and strategic misrepresentation", "Conceptual and cost data"),
"10.1080/01944360208976273": ("Major project performance", "Cost underestimation in public works", "Cost overrun data; no supervision ratings"),
"10.1002/pmj.21281": ("Development projects", "Why development projects fail", "Conceptual and qualitative"),
"10.1016/j.ijproman.2011.03.005": ("Development projects", "Critical success factors in World Bank projects", "Survey of supervisors; no out-of-time prediction"),
"10.1016/j.jdeveco.2013.06.003": ("Development project outcomes", "Country and project correlates of World Bank outcomes; uses ISR ratings", "Associational; staff data; no decision-point design or capacity simulation"),
"10.1007/s11558-016-9256-x": ("Development project outcomes", "Macro and micro correlates across World Bank and ADB", "Associational; no warning-to-response timing"),
"10.1016/s0304-3878(00)00082-1": ("Development project outcomes", "Supervision intensity and performance", "Supervision inputs; no signal timing"),
"10.1017/s002081831800036x": ("Development project outcomes", "Reporting pressure can undermine performance; relevant to rating candour", "Agency autonomy; not World Bank ISRs"),
"10.1596/1813-9450-7001": ("Development project outcomes", "Predicting IEG ratings from project characteristics and supervision ratings", "Closest predictive comparator; check its features, timing and data access"),
"10.1596/1813-9450-7726": ("Development project outcomes", "M&E quality and project performance", "M&E quality is post-outcome here and excluded as a predictor"),
"10.1596/1813-9450-6130": ("Development project outcomes", "Quality at entry and reform programme success", "DPF focus; this study excludes DPF"),
"10.1596/1813-9450-11289": ("Restructuring", "Priority comparator: restructuring and ISR trajectories", "Uses staff-only ISR panel and internal restructuring table; this study rebuilds ratings from public documents and tests prediction, response timing, governance moderation and capacity allocation"),
"10.1287/mnsc.39.1.17": ("Decision bias", "Optimism and isolated decisions; relevant to rating candour and late escalation", "Experimental and conceptual"),
"10.1016/0030-5073(76)90005-2": ("Escalation of commitment", "Persistence with failing courses of action", "Laboratory study"),
"10.2307/3250950": ("Escalation of commitment", "Escalation in software projects", "Survey of IS projects"),
"10.2307/41703503": ("Business intelligence", "BI and analytics evolution; boundary for Project Intelligence", "Technology focus; no project outcome test"),
"10.1111/1467-8551.12343": ("Analytics capability", "Analytics capability works through dynamic capabilities", "Survey; firm level"),
"10.1016/j.jbusres.2016.08.009": ("Analytics capability", "Big data analytics, dynamic capabilities and performance", "Survey; firm level"),
"10.1177/0008125619862257": ("Decision structures", "Human and algorithmic decision structures", "Conceptual"),
"10.1016/j.techfore.2017.12.013": ("Strategic foresight", "Corporate foresight and performance; boundary with Project Intelligence", "Firm-level foresight survey"),
"10.2307/41164635": ("Strategic foresight", "Weak signals and strategic surprise", "Conceptual"),
"10.1109/tem.2005.856572": ("Project control", "Limits of the dominant project management discourse under overrun", "Conceptual and cases"),
"10.1002/pmj.21259": ("Early warning", "Identifying and acting on early warning signs", "Qualitative cases; this study quantifies warning-to-response timing"),
"10.1002/pmj.21360": ("Early warning", "Approaches to detecting early warning signs", "Review"),
"10.1016/s0263-7863(00)00021-1": ("Early warning", "Project management by early warnings", "Conceptual"),
"10.1016/j.ijproman.2017.02.011": ("Portfolio management", "PPM supports deliberate and emergent strategy", "Survey"),
"10.1016/j.ijproman.2011.11.007": ("Portfolio management", "Organising portfolios for uncertainty", "Case study"),
"10.1002/pmj.20201": ("Portfolio management", "Sensing mechanisms in portfolios", "Case study; supports sensing dimension"),
"10.1016/j.ijproman.2015.04.006": ("Project capabilities", "Dynamics of project capabilities", "Case study"),
"10.1016/s0048-7333(00)00113-x": ("Project capabilities", "Capabilities and learning in complex product systems", "Case study"),
"10.1016/j.ijproman.2006.04.002": ("Portfolio management", "Single-project management and portfolio efficiency", "Survey"),
"10.5465/amp.2013.0025": ("Ambidexterity", "Exploration and exploitation balance; optional framing", "Review"),
"10.1287/mnsc.34.7.816": ("Strategic decision speed", "Decision processes in high-velocity settings", "Cases"),
"10.2307/256434": ("Strategic decision speed", "Fast decisions use real-time information", "Cases; motivates signal-to-action delay"),
"10.1186/s12916-019-1466-7": ("Methods", "Calibration reporting", "Methods"),
"10.1177/0272989x06295361": ("Methods", "Decision curve analysis", "Methods"),
"10.1186/s12916-014-0241-z": ("Methods", "TRIPOD reporting standard for prediction models", "Methods"),
"10.1080/01621459.1999.10474144": ("Methods", "Competing risks", "Methods"),
"10.1161/circulationaha.115.017719": ("Methods", "Competing risks in practice", "Methods"),
"10.1093/aje/kwm324": ("Methods", "Immortal time bias; motivates landmark design", "Methods"),
"10.1017/s1876404511200046": ("Methods", "WGI methodology and measurement error", "Methods"),
"10.1108/ijmpb-07-2025-0269": ("Prior work of the authors", "Project control practices (Ambituuni with Amoozad Mahdiraji, Iniobong John Enang and Zhang); the Enang co-author is Iniobong John Enang, not Imo J. Enang", "Survey-based project control; this study uses administrative records"),
"10.1108/ecam-02-2025-0273": ("Prior work of the authors", "Infrastructure transparency and anticorruption (Ambituuni)", "Governance of infrastructure projects; supports ecosystem dimension"),
"10.1016/j.jbusres.2021.04.048": ("Prior work of the authors", "Strategic agility in project-based organisations (Ambituuni and colleagues)", "Qualitative HRM"),
"10.1108/sl-03-2025-0049": ("Prior work of the authors", "Integrative leadership in complex adaptive systems (Enang and colleagues), Strategy & Leadership", "Leadership framing for the target journal"),
"10.1108/sl-05-2026-0211": ("Prior work of the authors", "Auditable decision architecture for strategic recalibration (Enang), Strategy & Leadership", "Decision architecture; links to escalation and review model"),
"10.1109/tem.2018.2839518": ("Prior work of the authors", "Project conceptualisation for safety-critical assets (Ambituuni and colleagues)", "Engineering management context"),
}
REPRINT_TITLES = {"dynamic capabilities and strategic management", "explicating dynamic capabilities", "dynamic capabilities: what are they?", "organizing and the process of sensemaking",
                  "timid choices and bold forecasts", "making fast strategic decisions", "good countries or good projects"}
recs = {}
for r in b:
    if r.get("verified") or (r.get("similarity", 0) >= 0.85 and "Underestimating" in (r.get("title") or "")):
        recs[r["doi"].lower()] = {**r, "verification": "Crossref DOI record lookup" + (" (title carries HTML markup; checked manually)" if not r.get("verified") else "")}
for r in a:
    if not r.get("verified") or not r.get("doi"): continue
    d = r["doi"].lower()
    if any(r["query_title"].lower().startswith(t) for t in REPRINT_TITLES): continue  # replaced by journal record lookups
    if d not in recs: recs[d] = {**r, "verification": "Crossref bibliographic query (title similarity >= 0.9)"}
rows, unverified = [], []
for d, r in recs.items():
    n = NOTES.get(d)
    if not n: continue
    au = r.get("authors", []); au = [x for x in au if x.strip(", ")]
    rows.append({"stream": n[0], "authors": "; ".join(au), "year": r.get("year"), "title": re.sub(r"<[^>]+>|\s+", " ", r.get("title") or "").strip(),
                 "venue": (r.get("venue") or "").replace("&amp;", "&"), "volume": r.get("volume"), "issue": r.get("issue"), "pages": r.get("pages"),
                 "doi": r.get("doi"), "verification": r["verification"], "use_in_study": n[1], "distinction_from_this_study": n[2]})
for r in a:
    if not r.get("verified") and r["query_title"]:
        unverified.append({"query_author": r["query_author"], "query_title": r["query_title"], "best_match": r.get("title"), "similarity": r.get("similarity")})
m = pd.DataFrame(rows).sort_values(["stream", "year"])
out = P / "literature"; m.to_csv(out / "Literature And Originality Matrix.csv", index=False)
pd.DataFrame(unverified).to_csv(out / "Unverified Candidates Excluded.csv", index=False)
missing = [d for d in NOTES if d not in recs]
print(len(m), "verified entries;", len(unverified), "candidate queries unverified; annotated but not found:", missing)
