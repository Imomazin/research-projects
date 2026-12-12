"""Gate 5 descriptive evidence and the extraction validation ledger.

Descriptives: ISR coverage by year, rating distributions, warning prevalence, response
events by year, outcome frequencies by approval cohort and feature missingness.
Validation ledger: (1) agreement between text and PDF readings in the pilot and in an
independent random sample, (2) chain consistency between each ISR's Current rating and the
next ISR's Previous rating across the full panel, (3) agreement between the last extracted
ISR rating and the Projects API latest rating field, (4) retrieval failures.

Run: python "code/analysis/Run Descriptives And Validation.py"
"""
import gzip, json, re, sys
from pathlib import Path
import numpy as np, pandas as pd

P = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(P / "code" / "pipeline"))
import piextract as e
OUT = P / "results" / "descriptives"; OUT.mkdir(parents=True, exist_ok=True)
VAL = P / "results" / "validation"; VAL.mkdir(parents=True, exist_ok=True)
SIX = {"highly satisfactory": 6, "satisfactory": 5, "moderately satisfactory": 4, "moderately unsatisfactory": 3, "unsatisfactory": 2, "highly unsatisfactory": 1}

def records(name):
    rows = []
    for f in sorted((P / "datasets" / "raw" / "World Bank Document Text" / name).glob("Excerpts*.jsonl.gz")):
        with gzip.open(f, "rt", encoding="utf-8") as fh: rows += [json.loads(l) for l in fh]
    return rows

def pdf_pair(s, scale, vocab):
    if not s: return None, None
    t = [e._norm(x) for x in re.findall(vocab, s.replace("", " "))]
    t = [scale.get(x) for x in t]
    return (t[0], t[1]) if len(t) >= 2 else ((None, t[0]) if t else (None, None))

def text_vs_pdf(rows, label):
    out = []
    for r in rows:
        if not (r.get("docty") or "").startswith("Implementation") or "excerpt" not in r or "pdf_ratings" not in r: continue
        x = r.get("parsed") or e.isr(r["excerpt"]); pr = r["pdf_ratings"] or {}
        for k, sc, vb in [("pdo", e.SCALE6, e.R6), ("ip", e.SCALE6, e.R6), ("risk", e.RISK4, e.R4)]:
            pp, pc = pdf_pair(pr.get(k), sc, vb)
            out.append({"sample": label, "doc_id": r["doc_id"], "layout": x.get("layout"), "field": k,
                        "text_cur": x.get(f"{k}_cur"), "pdf_cur": pc, "text_prev": x.get(f"{k}_prev"), "pdf_prev": pp})
    d = pd.DataFrame(out); res = []
    for (lay, fld), g in d.groupby(["layout", "field"]):
        for which in ["cur", "prev"]:
            both = g[g[f"text_{which}"].notna() & g[f"pdf_{which}"].notna()]
            res.append({"sample": label, "layout": lay, "field": f"{fld}_{which}", "documents": g.doc_id.nunique(),
                        "text_coverage": float(g[f"text_{which}"].notna().mean()), "pdf_coverage": float(g[f"pdf_{which}"].notna().mean()),
                        "both_read": len(both), "agreement": float((both[f"text_{which}"] == both[f"pdf_{which}"]).mean()) if len(both) else np.nan})
    return pd.DataFrame(res), d

def main():
    pan = pd.read_csv(P / "datasets" / "interim" / "ISR Panel.csv.gz", parse_dates=["report_date"])
    ev = pd.read_csv(P / "datasets" / "interim" / "Response Events.csv", parse_dates=["event_date"])
    m = pd.read_csv(P / "datasets" / "interim" / "Project Master.csv", parse_dates=["approval_date"])
    # ---------------- validation ledger
    led = []
    pv, _ = text_vs_pdf(records("Pilot"), "Pilot (96 projects)")
    vv, vd = text_vs_pdf(records("Validation"), "Independent random sample")
    tv = pd.concat([pv, vv]); tv.to_csv(VAL / "Text Versus PDF Agreement.csv", index=False)
    vd.to_csv(VAL / "Validation Sample Readings.csv", index=False)
    p2 = pan.sort_values(["project_id", "seq_no"]); g = p2.groupby("project_id")
    for k in ["pdo", "ip", "risk"]:
        nprev, nseq = g[f"{k}_prev"].shift(-1), g.seq_no.shift(-1)
        ok = (nseq == p2.seq_no + 1) & p2[f"{k}_cur"].notna() & nprev.notna()
        led.append({"check": f"Chain consistency {k.upper()} (Current of ISR k equals Previous of ISR k+1)", "pairs": int(ok.sum()),
                    "agreement": float((p2.loc[ok, f"{k}_cur"] == nprev[ok]).mean())})
    last = p2.groupby("project_id").tail(1).merge(m[["project_id", "api_latest_pdo", "api_latest_ip", "api_latest_isr_date"]], on="project_id")
    last["api_date"] = pd.to_datetime(last.api_latest_isr_date, errors="coerce")
    for k in ["pdo", "ip"]:
        a = last[f"api_latest_{k}"].str.lower().map(SIX)
        same_date = (last.api_date - last.report_date).abs().dt.days <= 45
        ok = a.notna() & last[f"{k}_cur"].notna() & same_date
        led.append({"check": f"Last extracted {k.upper()} versus Projects API latest rating (ISR dates within 45 days)", "pairs": int(ok.sum()),
                    "agreement": float((a[ok] == last.loc[ok, f"{k}_cur"]).mean())})
    full = records("Full")
    led.append({"check": "Text retrieval failures (Full extraction)", "pairs": len(full), "agreement": float(np.mean(["error" in r for r in full]))})
    for k in ["pdo", "ip", "risk"]:
        led.append({"check": f"Share of deduplicated ISRs with current {k.upper()} rating extracted", "pairs": len(pan), "agreement": float(pan[f"{k}_cur"].notna().mean())})
    pd.DataFrame(led).to_csv(VAL / "Validation Ledger.csv", index=False)
    # blinded double-coding sheet for authors (no extracted values shown)
    rng = np.random.default_rng(20261129)
    smp = pan.dropna(subset=["doc_id"]).sample(120, random_state=20261129)
    docs = pd.read_csv(P / "datasets" / "interim" / "Full extraction documents.csv", dtype={"doc_id": str})
    smp = smp.assign(doc_id=smp.doc_id.astype(str)).merge(docs[["doc_id", "pdfurl", "txturl"]], on="doc_id", how="left")
    sheet = smp[["doc_id", "project_id", "seq_no", "pdfurl"]].copy()
    for c in ["coder", "pdo_previous", "pdo_current", "ip_previous", "ip_current", "risk_previous", "risk_current", "notes"]: sheet[c] = ""
    sheet.to_csv(VAL / "Author Double Coding Sheet.csv", index=False)
    smp[["doc_id", "pdo_prev", "pdo_cur", "ip_prev", "ip_cur", "risk_prev", "risk_cur"]].to_csv(VAL / "Double Coding Key (do not open before coding).csv", index=False)
    # ---------------- descriptives
    pan["year"] = pan.report_date.dt.year
    pan["warning"] = ((pan.pdo_cur <= 3) | (pan.ip_cur <= 3)).astype(float)
    pan.loc[pan.pdo_cur.isna() & pan.ip_cur.isna(), "warning"] = np.nan
    by = pan.groupby("year").agg(isrs=("seq_no", "size"), projects=("project_id", "nunique"), share_warning=("warning", "mean"),
                                 mean_pdo=("pdo_cur", "mean"), mean_ip=("ip_cur", "mean"), share_risk_high_or_substantial=("risk_cur", lambda x: float((x >= 3).mean()) if x.notna().any() else np.nan)).reset_index()
    by.to_csv(OUT / "ISR Coverage And Ratings By Year.csv", index=False)
    pd.crosstab(pan.pdo_cur, pan.ip_cur, margins=True).to_csv(OUT / "PDO By IP Rating Crosstab.csv")
    ev["year"] = ev.event_date.dt.year
    pd.crosstab(ev.year, ev.pp_kind).to_csv(OUT / "Response Events By Year.csv")
    chg = [c for c in ev.columns if c.startswith("chg_")]
    ev[ev.pp_kind == "restructuring"][chg].mean().rename("share_of_restructurings").to_csv(OUT / "Restructuring Content Shares.csv")
    c1 = m[(m.instrument == "IPF") & (m.approval_fy >= 2011) & (m.complete_isr == True) & m.y1.notna() & (m.eval_type_first == "ICRR")]
    c1.groupby("approval_fy").agg(projects=("project_id", "size"), share_unsatisfactory=("y1", "mean")).reset_index().to_csv(OUT / "Outcomes By Approval FY.csv", index=False)
    c1.outcome_first.value_counts().to_csv(OUT / "Outcome Distribution C1.csv")
    for dp in ["D1", "D2"]:
        F = pd.read_csv(P / "datasets" / "processed" / f"Features {dp}.csv")
        F.isna().mean().rename("missing_share").to_csv(OUT / f"Feature Missingness {dp}.csv")
        F.describe().T.to_csv(OUT / f"Feature Summary {dp}.csv")
    print(pd.DataFrame(led).to_string()); print(tv[tv.field.isin(["pdo_cur", "ip_cur", "risk_cur"])].round(3).to_string())

if __name__ == "__main__":
    main()
