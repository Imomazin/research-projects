"""Gate 2 pilot audit: reproduces every figure cited in the feasibility report.
Outputs results/feasibility/*.csv and Pilot Audit.json.
Run: python "code/analysis/Run Pilot Audit.py" """
import gzip, json, re, sys
from pathlib import Path
import numpy as np, pandas as pd
P = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(P / "code" / "pipeline"))
import piextract as e, pisources as s
OUT = P / "results" / "feasibility"; OUT.mkdir(parents=True, exist_ok=True)

def main():
    rows = []
    for f in sorted((P / "datasets" / "raw" / "World Bank Document Text" / "Pilot").glob("Excerpts*.gz")):
        rows += [json.loads(l) for l in gzip.open(f, "rt", encoding="utf-8")]
    res = {"documents_requested": len(rows), "retrieval_failures": sum("error" in r for r in rows)}
    meta = s.documents("ISR").assign(doc_id=lambda d: d.doc_id.astype(str))
    isr = []
    for r in rows:
        if not (r.get("docty") or "").startswith("Impl") or "excerpt" not in r: continue
        x = e.isr(r["excerpt"]); x.update(doc_id=str(r["doc_id"]), project_id=r["project_id"]); isr.append(x)
    d = pd.DataFrame(isr).merge(meta[["doc_id", "docdt", "disclosure_date", "title"]], on="doc_id", how="left")
    res["isr_parsed"] = len(d)
    cov = d.groupby("layout")[["pdo_cur", "ip_cur", "risk_cur"]].apply(lambda g: g.notna().mean()).round(4)
    cov.to_csv(OUT / "Pilot Extraction Coverage By Layout.csv")
    d["docdt"] = pd.to_datetime(d.docdt, utc=True).dt.tz_localize(None); d["disc"] = pd.to_datetime(d.disclosure_date, utc=True).dt.tz_localize(None)
    d["arch"] = pd.to_datetime(d.archived_date)
    both = d[d.arch.notna() & d.disc.notna()]
    res["archive_vs_disclosure"] = {"isrs_with_both": len(both), "median_days_disclosure_after_archive": float((both.disc - both.arch).dt.days.median())}
    res["isrs_with_disclosure_or_document_date"] = int((d.disc.notna() | d.docdt.notna()).sum())
    d["seq"] = d.seq_no.fillna(d.title.str.extract(r"Sequence(?: No)?\s*:?\s*(\d+)", flags=re.I)[0].astype(float))
    d = d.sort_values(["project_id", "seq", "docdt"]).drop_duplicates(["project_id", "seq"])
    chain = {}
    for k in ["pdo", "ip", "risk"]:
        g = d.groupby("project_id"); nprev, nseq = g[f"{k}_prev"].shift(-1), g.seq.shift(-1)
        ok = (nseq == d.seq + 1) & d[f"{k}_cur"].notna() & nprev.notna()
        chain[k] = {"pairs": int(ok.sum()), "agreement": float((d.loc[ok, f"{k}_cur"] == nprev[ok]).mean())}
    res["chain_consistency"] = chain
    ppm = s.documents("Project Paper").assign(doc_id=lambda x: x.doc_id.astype(str)).set_index("doc_id")
    pp = []
    for r in rows:
        if r.get("docty") != "Project Paper" or "excerpt" not in r: continue
        x = e.restructuring(ppm.loc[str(r["doc_id"]), "title"], r["excerpt"]); x.update(project_id=r["project_id"], date=ppm.loc[str(r["doc_id"]), "docdt"]); pp.append(x)
    pp = pd.DataFrame(pp); res["project_papers"] = len(pp); res["project_paper_kinds"] = pp.pp_kind.value_counts().to_dict()
    pp["date"] = pd.to_datetime(pp.date, utc=True).dt.tz_localize(None)
    rs = pp[pp.pp_kind == "restructuring"].sort_values(["project_id", "date"])
    rs = rs[rs.groupby("project_id").date.diff().dt.days.isna() | (rs.groupby("project_id").date.diff().dt.days > 14)]
    res["restructuring_events_deduplicated"] = len(rs); res["projects_with_restructuring"] = int(rs.project_id.nunique())
    pilot = pd.read_csv(P / "datasets" / "interim" / "Pilot projects.csv")
    w = d[(d.pdo_cur <= 3) | (d.ip_cur <= 3)].groupby("project_id").docdt.min().rename("warn")
    x = pilot.merge(w, left_on="Project ID", right_index=True, how="left")
    fr = rs.merge(x[["Project ID", "warn"]], left_on="project_id", right_on="Project ID")
    fr = fr[fr.date >= fr.warn].groupby("project_id").date.min().rename("resp")
    x = x.merge(fr, left_on="Project ID", right_index=True, how="left")
    x["neg"] = x.Outcome.isin(["Moderately Unsatisfactory", "Unsatisfactory", "Highly Unsatisfactory"]); wt = np.where(x.neg, 0.5, 1.0)
    res["pilot_projects"] = len(x); res["projects_warned"] = int(x.warn.notna().sum()); res["warned_then_restructured"] = int(x.resp.notna().sum())
    res["median_months_warning_to_restructuring"] = float(((x.resp - x.warn).dt.days / 30.44).median())
    res["reweighted_share_warned"] = float((wt * x.warn.notna()).sum() / wt.sum()); res["reweighted_share_unsatisfactory"] = float((wt * x.neg).sum() / wt.sum())
    # coverage of complete ISR sequences by approval FY among evaluated projects
    ieg = s.ieg(); allisr = s.documents("ISR")
    allisr["seq"] = allisr.title.str.extract(r"Sequence(?: No)?\s*:?\s*(\d+)", flags=re.I)[0].astype(float)
    g = allisr.groupby("project_id").agg(minseq=("seq", "min"), maxseq=("seq", "max"), nseq=("seq", "nunique"))
    first = ieg[ieg["Evaluation Type"].isin(["ICRR", "EVM", "PCR"])].sort_values(["Project ID", "Evaluation FY"]).groupby("Project ID").head(1)
    f = first.merge(g, left_on="Project ID", right_index=True, how="left")
    f["complete"] = (f.minseq == 1) & (f.nseq >= 0.9 * f.maxseq)
    f.groupby("Approval FY").agg(evaluated=("Project ID", "size"), with_isr=("minseq", lambda v: int(v.notna().sum())), complete_sequence=("complete", "sum")).loc[2005:].to_csv(OUT / "Complete ISR Sequence By Approval FY.csv")
    fr2 = f.merge(allisr.groupby("project_id").size().rename("n_isr"), left_on="Project ID", right_index=True, how="inner")
    res["pilot_frame_evaluated_with_two_or_more_isrs"] = int(((fr2.n_isr >= 2) & (fr2.Outcome != "Not Rated")).sum())
    res["isr_documents_by_year"] = pd.to_datetime(allisr.docdt, utc=True).dt.year.value_counts().sort_index().astype(int).to_dict()
    (OUT / "Pilot Audit.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k != "isr_documents_by_year"}, indent=1, default=str)); print(cov)

if __name__ == "__main__":
    main()
