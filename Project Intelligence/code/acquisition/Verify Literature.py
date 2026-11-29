"""Verify candidate references against Crossref. For each candidate the best match is
recorded with title similarity; only matches above threshold count as verified.
Also lists Crossref records for the two prospective authors."""
import difflib, json, re, sys, time
from urllib.parse import urlencode, quote
sys.path.insert(0, __import__("os").path.dirname(__file__))
from pifetch import PROJECT, get

C = [
("Teece","Dynamic capabilities and strategic management"),
("Teece","Explicating dynamic capabilities: the nature and microfoundations of (sustainable) enterprise performance"),
("Eisenhardt","Dynamic capabilities: what are they?"),
("Galbraith","Organization design: an information processing view"),
("Tushman","Information processing as an integrating concept in organizational design"),
("Weick","Organizing and the process of sensemaking"),
("Sirmon","Managing firm resources in dynamic environments to create value: looking inside the black box"),
("Sirmon","Resource orchestration to create competitive advantage: breadth, depth, and life cycle effects"),
("Too","The management of project management: a conceptual framework for project governance"),
("Denicol","What are the causes and cures of poor megaproject performance? A systematic literature review and research agenda"),
("Flyvbjerg","What you should know about megaprojects and why: an overview"),
("Ika","Project management for development in Africa: why projects are failing and what can be done about it"),
("Ika","Critical success factors for World Bank projects: an empirical investigation"),
("Denizer","Good countries or good projects? Macro and micro correlates of World Bank project performance"),
("Kilby","Supervision and performance: the case of World Bank projects"),
("Bulman","Good countries or good projects? Comparing macro and micro correlates of World Bank and Asian Development Bank project performance"),
("Honig","When reporting undermines performance: the costs of politically constrained organizational autonomy in foreign aid implementation"),
("Geli","Predicting World Bank project outcome ratings"),
("Raimondo","What difference does good monitoring and evaluation make to World Bank project performance?"),
("Kahneman","Timid choices and bold forecasts: a cognitive perspective on risk taking"),
("Staw","Knee-deep in the big muddy: a study of escalating commitment to a chosen course of action"),
("Keil","Why software projects escalate: an empirical analysis and test of four theoretical models"),
("Chen","Business intelligence and analytics: from big data to big impact"),
("Rohrbeck","Corporate foresight and its impact on firm performance: a longitudinal analysis"),
("Williams","Assessing and moving on from the dominant project management discourse in the light of project overruns"),
("Williams","Identifying and acting on early warning signs in complex projects"),
("Haji-Kazemi","A review on possible approaches for detecting early warning signs in projects"),
("Nikander","Project management by early warnings"),
("Ansoff","Managing strategic surprise by response to weak signals"),
("Kopmann","The role of project portfolio management in fostering both deliberate and emergent strategy"),
("Petit","Project portfolios in dynamic environments: organizing for uncertainty"),
("Petit","Project portfolios in dynamic environments: sources of uncertainty and sensing mechanisms"),
("Davies","Explicating the dynamics of project capabilities"),
("Davies","Organisational capabilities and learning in complex product systems: towards repeatable solutions"),
("Martinsuo","Role of single-project management in achieving portfolio management efficiency"),
("O'Reilly","Organizational ambidexterity: past, present, and future"),
("Van Calster","Calibration: the Achilles heel of predictive analytics"),
("Vickers","Decision curve analysis: a novel method for evaluating prediction models"),
("Collins","Transparent reporting of a multivariable prediction model for individual prognosis or diagnosis (TRIPOD): the TRIPOD statement"),
("Fine","A proportional hazards model for the subdistribution of a competing risk"),
("Austin","Introduction to the analysis of survival data in the presence of competing risks"),
("Suissa","Immortal time bias in pharmacoepidemiology"),
("Kaufmann","The Worldwide Governance Indicators: methodology and analytical issues"),
("Flyvbjerg","Underestimating costs in public works projects: error or lie?"),
("Müller","Governance and governmentality for projects: enablers, practices, and consequences"),
("Joslin","Relationships between a project management methodology and project success in different project governance contexts"),
("Mikalef","Big data analytics capabilities and innovation: the mediating role of dynamic capabilities and moderating effect of the environment"),
("Wamba","Big data analytics and firm performance: effects of dynamic capabilities"),
("Shrestha","Organizational decision-making structures in the age of artificial intelligence"),
("Klakegg","Early warning signs in complex projects"),
("Lovallo","Delusions of success: how optimism undermines executives' decisions"),
("Bourgeois","Strategic decision processes in high velocity environments: four cases in the microcomputer industry"),
("Eisenhardt","Making fast strategic decisions in high-velocity environments"),
("Daft","Toward a model of organizations as interpretation systems"),
("Martin","Neither too little, nor too late: restructuring as a reflex for outcomes"),
("Feng","Machine learning prediction of World Bank project outcomes"),
("Smets","Political ideology, quality at entry and the success of economic reform programs"),
("Kraay","Measuring aid project performance"),
]
def norm(s): return re.sub(r"[^a-z0-9 ]", "", (s or "").lower())
res = []
for fam, title in C:
    url = "https://api.crossref.org/works?" + urlencode({"query.bibliographic": title, "query.author": fam, "rows": 5,
          "select": "DOI,title,author,issued,container-title,volume,issue,page,type,publisher", "mailto": "research-projects@users.noreply.github.com"})
    try:
        items = json.loads(get(url, pause=0.4))["message"]["items"]
    except Exception as e:
        res.append({"query_author": fam, "query_title": title, "error": repr(e)}); continue
    best, bs = None, 0
    for it in items:
        t = (it.get("title") or [""])[0]
        s = difflib.SequenceMatcher(None, norm(t), norm(title)).ratio()
        fams = [norm(a.get("family")) for a in it.get("author", [])]
        if norm(fam).split()[-1] not in " ".join(fams): s -= 0.15
        if s > bs: best, bs = it, s
    rec = {"query_author": fam, "query_title": title, "similarity": round(bs, 3), "verified": bs >= 0.9}
    if best:
        rec.update(doi=best.get("DOI"), title=(best.get("title") or [""])[0], type=best.get("type"),
                   authors=[f"{a.get('family','')}, {a.get('given','')}".strip(", ") for a in best.get("author", [])],
                   year=(best.get("issued", {}).get("date-parts") or [[None]])[0][0],
                   venue=(best.get("container-title") or [""])[0], volume=best.get("volume"), issue=best.get("issue"),
                   pages=best.get("page"), publisher=best.get("publisher"))
    res.append(rec); print(rec.get("verified"), bs, fam, title[:60], flush=True)
authors = {}
for name in ["Ambituuni", "Enang"]:
    url = "https://api.crossref.org/works?" + urlencode({"query.author": name, "rows": 60,
          "select": "DOI,title,author,issued,container-title,volume,issue,page,type", "mailto": "research-projects@users.noreply.github.com"})
    items = json.loads(get(url))["message"]["items"]
    authors[name] = [{"doi": i.get("DOI"), "title": (i.get("title") or [""])[0], "venue": (i.get("container-title") or [""])[0],
                      "year": (i.get("issued", {}).get("date-parts") or [[None]])[0][0], "volume": i.get("volume"), "issue": i.get("issue"), "pages": i.get("page"),
                      "authors": [f"{a.get('family','')}, {a.get('given','')}" for a in i.get("author", [])]}
                     for i in items if any(name.lower() in (a.get("family") or "").lower() for a in i.get("author", []))]
out = PROJECT / "datasets" / "raw" / "Literature Verification"; out.mkdir(parents=True, exist_ok=True)
(out / "Crossref verification.json").write_text(json.dumps({"retrieved": __import__("pifetch").now(), "candidates": res, "author_records": authors}, indent=1), encoding="utf-8")
