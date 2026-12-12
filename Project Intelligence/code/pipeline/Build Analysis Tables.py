"""Gate 4: build the frozen analysis tables from immutable raw snapshots.

Outputs (datasets/processed and datasets/interim):
  Project Master.csv          one row per project (project grain)
  ISR Panel.csv.gz            one row per project x ISR sequence (deduplicated)
  Response Events.csv         restructuring and additional-financing events (deduplicated)
  Outcomes.csv                first ICRR outcome and latest evaluation per project
  Finance Snapshots.csv.gz    IBRD plus IDA project x statement date aggregates
  Governance.csv              WGI country-year estimates with ISO3
  Features D1.csv / Features D2.csv   model feature tables at each decision point
  Eligibility Flow.csv        sample flow with counts at each step
  Build Manifest.json         input hashes, output hashes, row counts, code hash

Run: python "code/pipeline/Build Analysis Tables.py"
"""
import gzip, hashlib, json, re, sys
from pathlib import Path
import numpy as np, pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import pisources as s
import piextract as e

P = s.PROJECT
RAW, INTERIM, PROC = P / "datasets" / "raw", P / "datasets" / "interim", P / "datasets" / "processed"
INTERIM.mkdir(exist_ok=True); PROC.mkdir(exist_ok=True)
NEG = {"Moderately Unsatisfactory", "Unsatisfactory", "Highly Unsatisfactory"}
SIX = {"Highly Satisfactory": 6, "Satisfactory": 5, "Moderately Satisfactory": 4, "Moderately Unsatisfactory": 3, "Unsatisfactory": 2, "Highly Unsatisfactory": 1}
flow = []
def step(label, n, note=""):
    flow.append({"step": label, "count": int(n), "note": note}); print(f"{label}: {n} {note}")

def sha_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

# ---------------------------------------------------------------- documents
def load_text_records(name):
    rows = []
    for f in sorted((RAW / "World Bank Document Text" / name).glob("Excerpts*.jsonl.gz")):
        with gzip.open(f, "rt", encoding="utf-8") as fh:
            rows += [json.loads(l) for l in fh]
    return rows

def isr_panel(text_rows):
    meta = s.documents("ISR")[["doc_id", "docdt", "disclosure_date", "title"]]
    recs = []
    for r in text_rows:
        if not (r.get("docty") or "").startswith("Implementation"): continue
        if "excerpt" not in r: continue
        x = r.get("parsed") or e.isr(r["excerpt"])
        x = {k: v for k, v in x.items() if not k.endswith("_tokens")}
        x.update(doc_id=str(r["doc_id"]), project_id=r["project_id"], text_sha256=r.get("text_sha256"))
        recs.append(x)
    d = pd.DataFrame(recs).merge(meta.assign(doc_id=meta.doc_id.astype(str)), on="doc_id", how="left")
    d["report_date"] = pd.to_datetime(d.disclosure_date, errors="coerce", utc=True).dt.tz_localize(None).dt.normalize()
    d["docdt"] = pd.to_datetime(d.docdt, errors="coerce", utc=True).dt.tz_localize(None).dt.normalize()
    d["report_date"] = d.report_date.fillna(d.docdt)
    seq_t = d.title.str.extract(r"Sequence(?: No)?\s*:?\s*(\d+)", flags=re.I)[0].astype(float)
    d["seq_no"] = d.seq_no.fillna(seq_t)
    n0 = len(d)
    d = d.sort_values(["project_id", "seq_no", "report_date"]).drop_duplicates(["project_id", "seq_no"], keep="first")
    step("ISR documents parsed", n0)
    step("ISR panel rows after project-sequence deduplication", len(d))
    return d

def response_events(text_rows):
    meta = s.documents("Project Paper")[["doc_id", "docdt", "disclosure_date", "title"]]
    meta = meta.assign(doc_id=meta.doc_id.astype(str))
    recs = []
    for r in text_rows:
        if r.get("docty") != "Project Paper" or "excerpt" not in r: continue
        x = dict(r.get("parsed") or {})
        recs.append({"doc_id": str(r["doc_id"]), "project_id": r["project_id"], **x})
    d = pd.DataFrame(recs).merge(meta, on="doc_id", how="left")
    if "pp_kind" not in d or d.pp_kind.isna().any():
        miss = d.pp_kind.isna() if "pp_kind" in d else pd.Series(True, index=d.index)
        tx = {str(r["doc_id"]): r.get("excerpt", "") for r in text_rows if r.get("docty") == "Project Paper"}
        for i in d[miss].index:
            for k, v in e.restructuring(d.at[i, "title"], tx.get(d.at[i, "doc_id"], "")).items(): d.at[i, k] = v
    d["event_date"] = pd.to_datetime(d.disclosure_date, errors="coerce", utc=True).dt.tz_localize(None).dt.normalize()
    d["event_date"] = d.event_date.fillna(pd.to_datetime(d.docdt, errors="coerce", utc=True).dt.tz_localize(None).dt.normalize())
    d = d[d.pp_kind.isin(["restructuring", "additional financing"])].sort_values(["project_id", "pp_kind", "event_date"])
    n0 = len(d)
    d["gap"] = d.groupby(["project_id", "pp_kind"]).event_date.diff().dt.days
    d = d[d.gap.isna() | (d.gap > 14)].drop(columns="gap")
    step("Restructuring and AF documents", n0)
    step("Response events after 14-day deduplication", len(d), str(d.pp_kind.value_counts().to_dict()))
    return d

# ---------------------------------------------------------------- structured sources
def project_master():
    rows = {}
    with gzip.open(RAW / "World Bank Projects" / "All fields" / "Projects API pages all fields.jsonl.gz", "rt") as f:
        for line in f:
            for k, v in json.loads(json.loads(line)["raw"])["projects"].items():
                if isinstance(v, dict): rows[k] = v
    out = []
    for k, v in rows.items():
        ms = (v.get("milestones") or [{}])[0] if isinstance(v.get("milestones"), list) else {}
        cc = v.get("countrycode"); cc = cc if isinstance(cc, list) else re.findall(r"[A-Z0-9]{2}", str(cc or ""))
        lat = v.get("isr_ratings") or []
        out.append({"project_id": k, "project_name": v.get("project_name"), "status": v.get("status"),
                    "region": v.get("regionname"), "country": v.get("countryshortname"), "iso2_list": "|".join(cc),
                    "approval_date": (v.get("boardapprovaldate") or "")[:10] or None,
                    "effectiveness_date": (ms.get("effctvnss_date") or "")[:10] or None,
                    "closing_date_current": (v.get("closingdate") or "")[:10] or None,
                    "commitment_total": pd.to_numeric(v.get("totalamt"), errors="coerce"),
                    "commitment_ibrd": pd.to_numeric(v.get("curr_ibrd_commitment"), errors="coerce"),
                    "commitment_ida": pd.to_numeric(v.get("curr_ida_commitment") or v.get("idacommamt"), errors="coerce"),
                    "api_latest_pdo": next((x.get("value") for x in lat if x.get("code") == "5"), None),
                    "api_latest_ip": next((x.get("value") for x in lat if x.get("code") == "10"), None),
                    "api_latest_isr_date": next((x.get("isr_date") for x in lat if x.get("code") in ("5", "10")), None)})
    return pd.DataFrame(out)

def outcomes():
    ieg = s.ieg()
    ev = ieg[ieg["Evaluation Type"].isin(["ICRR", "EVM", "PCR"])].sort_values(["Project ID", "Evaluation FY"])
    first = ev.groupby("Project ID").head(1)
    latest = ieg.sort_values(["Project ID", "Evaluation FY"]).groupby("Project ID").tail(1)[["Project ID", "Outcome", "Evaluation Type", "Evaluation FY"]]
    latest.columns = ["project_id", "outcome_latest", "eval_type_latest", "eval_fy_latest"]
    o = first.rename(columns={"Project ID": "project_id", "Outcome": "outcome_first", "Evaluation Type": "eval_type_first",
                              "Evaluation FY": "eval_fy_first", "Approval FY": "approval_fy", "Final Closing FY": "closing_fy",
                              "Lending Instrument Type": "instrument", "WB Region": "ieg_region", "Practice Group": "practice_group",
                              "Global Practice": "global_practice", "Country / Economy Lending Group": "lending_group",
                              "Country / Economy FCS Status": "fcs", "Country / Economy": "ieg_country", "Agreement Type": "agreement"})
    o = o[["project_id", "outcome_first", "eval_type_first", "eval_fy_first", "approval_fy", "closing_fy", "instrument", "ieg_region",
           "practice_group", "global_practice", "lending_group", "fcs", "ieg_country", "agreement"]].merge(latest, on="project_id", how="left")
    o["y1"] = np.where(o.outcome_first.isin(NEG), 1, np.where(o.outcome_first.isin(SIX), 0, np.nan))
    o["y2"] = o.outcome_first.map(SIX)
    o["y3"] = np.where(o.outcome_latest.isin(NEG), 1, np.where(o.outcome_latest.isin(SIX), 0, np.nan))
    return o

def finance():
    parts = []
    for lab in ["IBRD", "IDA"]:
        p = RAW / "World Bank Loan Finance" / f"{lab} project snapshot aggregates.jsonl.gz"
        d = pd.read_json(p, lines=True, compression="gzip")
        if "snapshot_date" not in d:
            raise SystemExit("Finance aggregates predate the date-parsing fix; rerun acquisition first.")
        ren = {c: c.replace(f" to {lab}", "").replace(f"to {lab}", "") for c in d.columns}
        d = d.rename(columns=ren); d["source"] = lab; parts.append(d)
    d = pd.concat(parts)
    d["snapshot_date"] = pd.to_datetime(d.snapshot_date, errors="coerce")
    g = d.groupby(["project_id", "snapshot_date"], as_index=False)[["Original Principal Amount (US$)", "Cancelled Amount (US$)", "Disbursed Amount (US$)", "Undisbursed Amount (US$)"]].sum()
    g.columns = ["project_id", "snapshot_date", "original", "cancelled", "disbursed", "undisbursed"]
    g["net_commitment"] = g.original - g.cancelled
    g["disbursed_share"] = np.where(g.net_commitment > 0, g.disbursed / g.net_commitment, np.nan)
    return g

def governance():
    w = s.wgi()
    w = w[w.indicator.isin(["GOV_WGI_GE.EST", "GOV_WGI_RQ.EST", "GOV_WGI_CC.EST"])]
    w = w.pivot_table(index=["iso3", "year"], columns="indicator", values="value").reset_index()
    w.columns = ["iso3", "year", "wgi_cc", "wgi_ge", "wgi_rq"]
    w["year"] = w.year.astype(int)
    return w

def iso_crosswalk():
    p = RAW / "World Bank Country Codes" / "Countries.jsonl.gz"
    c = pd.read_json(p, lines=True, compression="gzip")
    return dict(zip(c.iso2, c.iso3)), c

# ---------------------------------------------------------------- features
def at_date(panel_p, events_p, fin_p, D):
    """Features using only records disclosed on or before decision date D."""
    h = panel_p[panel_p.report_date <= D].sort_values("seq_no")
    f = {"n_isr": len(h)}
    if len(h) == 0: return f
    last = h.iloc[-1]
    f.update(pdo_last=last.pdo_cur, ip_last=last.ip_cur, risk_last=last.risk_cur,
             pdo_min=h.pdo_cur.min(), ip_min=h.ip_cur.min(),
             months_since_last_isr=(D - last.report_date).days / 30.44)
    both = h[["pdo_cur", "ip_cur"]]
    worst = both.min(axis=1)
    f["share_warning"] = float((worst <= 3).mean()) if worst.notna().any() else np.nan
    f["n_downgrades"] = int(((h.pdo_cur.diff() < 0) | (h.ip_cur.diff() < 0)).sum())
    r = h.risk_cur.dropna()
    f["risk_rose"] = float(r.iloc[-1] > r.iloc[0]) if len(r) >= 2 else (0.0 if len(r) == 1 else np.nan)
    gaps = h.report_date.diff().dt.days.dropna() / 30.44
    f["max_gap_months"] = gaps.max() if len(gaps) else np.nan
    ev = events_p[events_p.event_date <= D]
    f["n_restructurings"] = int((ev.pp_kind == "restructuring").sum())
    f["n_af"] = int((ev.pp_kind == "additional financing").sum())
    fp = fin_p[fin_p.snapshot_date <= D]
    f["disbursed_share"] = fp.sort_values("snapshot_date").disbursed_share.iloc[-1] if len(fp) else np.nan
    return f

def main():
    full = load_text_records("Full")
    step("Text records retrieved (ISR and Project Paper)", len(full), f"errors={sum('error' in r for r in full)}")
    panel = isr_panel(full)
    events = response_events(full)
    pm = project_master(); out = outcomes(); fin = finance(); gov = governance()
    iso2to3, ctab = iso_crosswalk()
    pm["iso3"] = pm.iso2_list.map(lambda x: iso2to3.get(x) if x and "|" not in x else None)
    pm["multi_country"] = pm.iso2_list.str.contains(r"\|", na=False) | pm.iso3.isna()

    # completeness of ISR sequence and dates from the first ISR
    g = panel.groupby("project_id")
    comp = pd.DataFrame({"min_seq": g.seq_no.min(), "max_seq": g.seq_no.max(), "n_seq": g.seq_no.nunique(),
                         "first_isr_date": g.report_date.min(), "last_isr_date": g.report_date.max()})
    first_rows = panel.sort_values("seq_no").groupby("project_id").head(1).set_index("project_id")
    comp["original_closing"] = pd.to_datetime(first_rows.original_closing_date, errors="coerce")
    oc_any = panel.dropna(subset=["original_closing_date"]).sort_values("seq_no").groupby("project_id").original_closing_date.first()
    comp["original_closing"] = comp.original_closing.fillna(pd.to_datetime(oc_any, errors="coerce"))
    comp["complete_isr"] = (comp.min_seq == 1) & (comp.n_seq >= 0.9 * comp.max_seq)
    master = pm.merge(out, on="project_id", how="left").merge(comp, left_on="project_id", right_index=True, how="left")
    master["approval_date"] = pd.to_datetime(master.approval_date, errors="coerce")
    master["approval_fy_calc"] = master.approval_date.dt.year + (master.approval_date.dt.month >= 7).astype("Int64")
    master["approval_fy"] = master.approval_fy.fillna(master.approval_fy_calc)
    master["closing_date_current"] = pd.to_datetime(master.closing_date_current, errors="coerce")
    master["D1"] = master.approval_date + (master.original_closing - master.approval_date) / 2
    master["D2"] = master.original_closing - pd.DateOffset(months=12)
    master["gov_year"] = master.approval_date.dt.year - 1
    master = master.merge(gov.rename(columns={"year": "gov_year"}), on=["iso3", "gov_year"], how="left")
    master["log_commitment"] = np.log1p(master.commitment_total.fillna(master.commitment_ibrd.fillna(0) + master.commitment_ida.fillna(0)))

    # eligibility flow for C1
    step("Projects in Projects API snapshot", len(master))
    m = master[master.y1.notna()]; step("With first ICRR/EVM/PCR outcome rated", len(m))
    m = m[m.eval_type_first == "ICRR"]; step("First evaluation is ICRR", len(m))
    m = m[m.instrument == "IPF"]; step("Investment Project Financing", len(m))
    m = m[m.approval_fy >= 2011]; step("Approved FY2011 or later", len(m))
    m = m[m.complete_isr == True]; step("Complete public ISR sequence", len(m))
    m = m[m.original_closing.notna() & m.approval_date.notna()]; step("Approval and original closing dates available", len(m))
    c1 = m.copy()

    # features at D1 and D2
    pg = dict(tuple(panel.groupby("project_id"))); eg = dict(tuple(events.groupby("project_id"))); fg = dict(tuple(fin.groupby("project_id")))
    empty_p, empty_e, empty_f = panel.iloc[0:0], events.iloc[0:0], fin.iloc[0:0]
    for dp in ["D1", "D2"]:
        feats = []
        for _, r in c1.iterrows():
            D = r[dp]
            closed = r.closing_date_current if r.status == "Closed" else pd.NaT
            if pd.isna(D): continue
            f = at_date(pg.get(r.project_id, empty_p), eg.get(r.project_id, empty_e), fg.get(r.project_id, empty_f), D)
            f.update(project_id=r.project_id, decision_date=D, closed_before_decision=bool(pd.notna(closed) and closed < D))
            feats.append(f)
        F = pd.DataFrame(feats)
        keep = c1[["project_id", "y1", "y2", "y3", "approval_fy", "closing_fy", "ieg_region", "practice_group", "lending_group", "fcs",
                   "log_commitment", "wgi_ge", "wgi_rq", "iso3", "multi_country"]]
        F = F.merge(keep, on="project_id", how="left")
        n0 = len(F)
        F = F[(~F.closed_before_decision) & (F.n_isr >= 1)]
        step(f"{dp}: projects open at decision point with at least one disclosed ISR", len(F), f"from {n0}")
        F["split"] = np.where(F.approval_fy <= 2015, "train", "test")
        F.to_csv(PROC / f"Features {dp}.csv", index=False)
        step(f"{dp}: training projects", (F.split == "train").sum(), f"events={int(F[F.split=='train'].y1.sum())}")
        step(f"{dp}: test projects", (F.split == "test").sum(), f"events={int(F[F.split=='test'].y1.sum())}")

    panel_out = panel.drop(columns=[c for c in panel.columns if c in ("title",)])
    panel_out.to_csv(INTERIM / "ISR Panel.csv.gz", index=False, compression="gzip")
    events.drop(columns=[c for c in ["docdt", "disclosure_date"] if c in events.columns]).to_csv(INTERIM / "Response Events.csv", index=False)
    master.to_csv(INTERIM / "Project Master.csv", index=False)
    out.to_csv(INTERIM / "Outcomes.csv", index=False)
    fin.to_csv(INTERIM / "Finance Snapshots.csv.gz", index=False, compression="gzip")
    gov.to_csv(INTERIM / "Governance.csv", index=False)
    pd.DataFrame(flow).to_csv(PROC / "Eligibility Flow.csv", index=False)

    outputs = sorted([p for p in list(INTERIM.glob("*.csv*")) + list(PROC.glob("*.csv")) if "Pilot" not in p.name and "extraction" not in p.name and "Validation" not in p.name])
    man = {"code_sha256": {f.name: sha_file(f) for f in Path(__file__).parent.glob("*.py")},
           "inputs": {str(f.relative_to(P)): sha_file(f) for f in RAW.rglob("*") if f.is_file() and f.suffix in (".gz", ".csv", ".json") and "UK Major" not in str(f) and "logs" not in str(f)},
           "outputs": {str(f.relative_to(P)): {"sha256": sha_file(f), "rows": int(len(pd.read_csv(f)))} for f in outputs}}
    (PROC / "Build Manifest.json").write_text(json.dumps(man, indent=1), encoding="utf-8")

if __name__ == "__main__":
    main()
