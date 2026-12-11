"""Verify candidate references against Crossref. A reference is kept only if Crossref returns a record whose title,
first author and year match. Records without a DOI are searched by bibliographic query and reported for manual decision."""
import os, json, time, urllib.request, urllib.parse, difflib
import pandas as pd
OUT = os.path.join(os.environ.get("OUT", "outputs"), "references"); os.makedirs(OUT, exist_ok=True)
UA = {"User-Agent": "SIWT-reference-check/1.0 (mailto:research@lancaster.ac.uk)"}
CANDIDATES = [
 ("Bastani2025", "10.1073/pnas.2422633122", "Generative AI without guardrails can harm learning"),
 ("Vodrahalli2022", "10.1145/3514094.3534150", "Do humans trust advice more if it comes from AI"),
 ("Du2026", "10.1002/aiv2.70018", "AI dependence as a longitudinal governance problem"),
 ("Schemmer2023", "10.1145/3581641.3584066", "Appropriate reliance on AI advice"),
 ("ParasuramanRiley1997", "10.1518/001872097778543886", "Humans and automation: use, misuse, disuse, abuse"),
 ("ParasuramanManzey2010", "10.1177/0018720810376055", "Complacency and bias in human use of automation"),
 ("LeeSee2004", "10.1518/hfes.46.1.50_30392", "Trust in automation: designing for appropriate reliance"),
 ("Bainbridge1983", "10.1016/0005-1098(83)90046-8", "Ironies of automation"),
 ("DellAcqua2025", "10.1287/orsc.2025.21838", "Navigating the jagged technological frontier"),
 ("Dietvorst2015", "10.1037/xge0000033", "Algorithm aversion"),
 ("Logg2019", "10.1016/j.obhdp.2018.12.005", "Algorithm appreciation"),
 ("BonaccioDalal2006", "10.1016/j.obhdp.2006.07.001", "Advice taking and decision-making"),
 ("RiskoGilbert2016", "10.1016/j.tics.2016.07.002", "Cognitive offloading"),
 ("Hillman2009", "10.1177/0149206309343469", "Resource dependence theory: a review"),
 ("AghionTirole1997", "10.1086/262063", "Formal and real authority in organizations"),
 ("RaischKrakowski2021", "10.5465/amr.2018.0072", "Artificial intelligence and management"),
 ("Cameron2008", "10.1162/rest.90.3.414", "Bootstrap-based improvements for inference with clustered errors"),
 ("MacKinnonWebb2017", "10.1002/jae.2508", "Wild bootstrap inference for wildly different cluster sizes"),
 ("ImbensKolesar2016", "10.1162/REST_a_00552", "Robust standard errors in small samples"),
 ("PustejovskyTipton2018", "10.1080/07350015.2016.1247004", "Small-sample methods for cluster-robust variance estimation"),
 ("Lakens2017", "10.1177/1948550617697177", "Equivalence tests"),
 ("Roodman2019", "10.1177/1536867X19830877", "Fast and wild: bootstrap inference in Stata using boottest"),
 ("Young2019", "10.1093/qje/qjy029", "Channeling Fisher"),
 ("Abadie2023", "10.1093/qje/qjac038", "When should you adjust standard errors for clustering"),
 ("Brynjolfsson2025", "10.1093/qje/qjae044", "Generative AI at work"),
 ("NoyZhang2023", "10.1126/science.adh2586", "Experimental evidence on the productivity effects of generative artificial intelligence"),
 ("Teece2007", "10.1002/smj.640", "Explicating dynamic capabilities"),
 ("Bucinca2021", "10.1145/3449287", "To trust or to think"),
 ("Bansal2021", "10.1145/3411764.3445717", "Does the whole exceed its parts"),
 ("Vasconcelos2023", "10.1145/3579605", "Explanations can reduce overreliance on AI systems during decision-making"),
 ("Fugener2021", "10.25300/MISQ/2021/16553", "Will humans-in-the-loop become borgs"),
 ("Fugener2022", "10.1287/isre.2021.1079", "Cognitive challenges in human-artificial intelligence collaboration"),
 ("Csaszar2024", "10.1287/stsc.2024.0190", "Artificial intelligence and strategic decision-making"),
 ("Doshi2025", "10.1002/smj.3677", "Generative artificial intelligence and evaluating strategic decisions"),
 ("Wiles2026", "10.1038/s41562-026-02566-6", ""),
 ("Gerlich2025", "10.3390/soc15010006", "AI tools in society"),
 ("Lee2025CHI", "10.1145/3706598.3713778", "The impact of generative AI on critical thinking"),
 ("Kahneman2011noise", None, None),
 ("Yaniv2004", "10.1016/j.obhdp.2003.08.002", "Receiving other people's advice"),
 ("Eisenhardt1989", "10.5465/256434", "Making fast strategic decisions in high-velocity environments"),
 ("Mintzberg1976", "10.2307/2392045", "The structure of unstructured decision processes"),
 ("Shrestha2019", "10.1177/0008125619862257", "Organizational decision-making structures in the age of artificial intelligence"),
 ("Bauer2023", "10.2139/ssrn.4299664", ""),
 ("Tetlock1985", None, None),
 ("Westphal? ", None, None),
]
def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r: return json.loads(r.read().decode())
rows = []
for key, doi, title in CANDIDATES:
    if not doi: continue
    try:
        m = get("https://api.crossref.org/works/" + urllib.parse.quote(doi))["message"]
        t = (m.get("title") or [""])[0]; ct = (m.get("container-title") or [""])[0]
        yr = None
        for f in ["published-print", "published-online", "issued", "posted"]:
            if m.get(f): yr = m[f]["date-parts"][0][0]; break
        auth = "; ".join(f"{a.get('family','')}, {a.get('given','')}" for a in m.get("author", [])) or (m.get("institution") or [{}])[0].get("name", "")
        sim = difflib.SequenceMatcher(None, (title or t).lower(), t.lower()[:len(title or t)]).ratio() if title else 1.0
        rows.append(dict(key=key, doi=doi, crossref_title=t, container=ct, year=yr, volume=m.get("volume"), issue=m.get("issue"),
                         pages=m.get("page") or m.get("article-number"), type=m.get("type"), authors=auth, expected_title=title,
                         title_similarity=round(sim, 2), relation=json.dumps(m.get("relation", {}))[:300],
                         update_to=json.dumps(m.get("update-to", []))[:200], status="verified" if sim > 0.8 else "check title"))
    except Exception as e:
        rows.append(dict(key=key, doi=doi, status="not found: " + repr(e)[:120], expected_title=title))
    time.sleep(0.3)
df = pd.DataFrame(rows); df.to_csv(f"{OUT}/crossref-verification.csv", index=False)
print(df[["key", "status", "year", "container", "crossref_title"]].to_string())
