"""Post-protocol sensitivity for RQ2 and RQ3 (29 November 2026).

Strict landmark models drop evaluation-time classifications (region, practice group) and use
net commitment as of the warning date from monthly IBRD and IDA statements. Variants cover
warning definitions, reporting gaps, restructuring classifications and severity. The severe-
warning subgroup receives overlap diagnostics, inverse-probability weighting, trimming,
reduced-covariate and bootstrap stability checks and an E-value. Protocol results remain in
results/response timing.

Run: python "code/analysis/Run Strict Response Timing.py"
"""
import json, warnings
from pathlib import Path
import numpy as np, pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
warnings.filterwarnings("ignore")
P = Path(__file__).resolve().parents[2]
OUT = P / "results" / "strict"; OUT.mkdir(parents=True, exist_ok=True)
SEED = 20261129; BIN = sm.families.Binomial()

def load():
    m = pd.read_csv(P / "datasets" / "interim" / "Project Master.csv", parse_dates=["approval_date", "closing_date_current"], low_memory=False)
    pan = pd.read_csv(P / "datasets" / "interim" / "ISR Panel.csv.gz", parse_dates=["report_date"], low_memory=False)
    ev = pd.read_csv(P / "datasets" / "interim" / "Response Events.csv", parse_dates=["event_date"])
    fin = pd.read_csv(P / "datasets" / "interim" / "Finance Snapshots.csv.gz", parse_dates=["snapshot_date"])
    c1 = m[(m.instrument == "IPF") & (m.approval_fy >= 2011) & (m.complete_isr == True) & m.y1.notna() & (m.eval_type_first == "ICRR")]
    return c1, pan, ev, fin

def warnings_table(pan, rule):
    p = pan.sort_values(["project_id", "seq_no"]).copy()
    if rule == "MU or worse": flag = (p.pdo_cur <= 3) | (p.ip_cur <= 3)
    elif rule == "U or worse": flag = (p.pdo_cur <= 2) | (p.ip_cur <= 2)
    elif rule == "PDO only": flag = p.pdo_cur <= 3
    elif rule == "IP only": flag = p.ip_cur <= 3
    elif rule == "Risk High": flag = p.risk_cur >= 4
    elif rule == "Persistent (two consecutive ISRs)":
        w = ((p.pdo_cur <= 3) | (p.ip_cur <= 3)).astype(int)
        flag = (w == 1) & (w.groupby(p.project_id).shift(1) == 1)
    p["flag"] = flag.fillna(False)
    f = p[p.flag].groupby("project_id").head(1).set_index("project_id")
    gaps = p.assign(gap=p.groupby("project_id").report_date.diff().dt.days / 30.44)
    return f[["report_date", "pdo_cur", "ip_cur", "risk_cur"]].rename(columns={"report_date": "warn_date", "pdo_cur": "warn_pdo", "ip_cur": "warn_ip", "risk_cur": "warn_risk"}), gaps

def build(c1, pan, ev, fin, rule="MU or worse", L=12, events="any"):
    w, gaps = warnings_table(pan, rule)
    d = c1.merge(w, left_on="project_id", right_index=True, how="inner")
    d["landmark"] = d.warn_date + pd.to_timedelta(L * 30.44, unit="D")
    d = d[~((d.status == "Closed") & (d.closing_date_current <= d.landmark))].copy()
    r = ev[ev.pp_kind == "restructuring"].copy()
    for c in ["chg_closing_date", "chg_pdo", "chg_results", "chg_components", "chg_reallocation"]:
        r[c] = r[c].map({True: True, False: False, "True": True, "False": False}).fillna(False).astype(bool)
    if events == "extension only":
        r = r[r.chg_closing_date & ~(r.chg_pdo | r.chg_results | r.chg_components | r.chg_reallocation)]
    elif events == "substantive":
        r = r[r.chg_pdo | r.chg_results | r.chg_components | r.chg_reallocation]
    elif events == "level 2 only":
        r = r[r.level.astype(str).str.startswith("2")]
    rr = r.merge(d[["project_id", "warn_date", "landmark"]], on="project_id")
    d["early_restructuring"] = d.project_id.isin(rr[(rr.event_date >= rr.warn_date) & (rr.event_date <= rr.landmark)].project_id).astype(int)
    allr = ev[ev.pp_kind == "restructuring"].merge(d[["project_id", "warn_date"]], on="project_id")
    d["prior_restructuring"] = d.project_id.isin(allr[allr.event_date < allr.warn_date].project_id).astype(int)
    d["warn_worst"] = d[["warn_pdo", "warn_ip"]].min(axis=1)
    d["warn_risk"] = d.warn_risk.fillna(d.warn_risk.median())
    d["months_to_warning"] = (d.warn_date - d.approval_date).dt.days / 30.44
    g = gaps.merge(d[["project_id", "landmark"]], on="project_id"); g = g[g.report_date <= g.landmark]
    d = d.merge(g.groupby("project_id").gap.max().rename("max_gap_to_landmark"), left_on="project_id", right_index=True, how="left")
    fa = pd.merge_asof(d.sort_values("warn_date")[["project_id", "warn_date"]], fin.sort_values("snapshot_date").rename(columns={"snapshot_date": "warn_date"})[["project_id", "warn_date", "original", "cancelled"]],
                       on="warn_date", by="project_id", direction="backward")
    d = d.merge(fa[["project_id", "original", "cancelled"]], on="project_id", how="left")
    d["log_commit_asof"] = np.log1p((d.original - d.cancelled).clip(lower=0))
    d["commit_missing"] = d.log_commit_asof.isna().astype(int); d["log_commit_asof"] = d.log_commit_asof.fillna(d.log_commit_asof.median())
    d["ge_z"] = (d.wgi_ge - d.wgi_ge.mean()) / d.wgi_ge.std()
    d["cluster"] = d.iso3.fillna("MULTI")
    d["worst_cat"] = d.warn_worst.fillna(3).clip(upper=3).astype(int).astype(str)
    return d.dropna(subset=["y1", "months_to_warning", "approval_fy"])

COV = "C(worst_cat) + warn_risk + log_commit_asof + commit_missing + approval_fy + months_to_warning + prior_restructuring"
def fit(d, formula):
    try:
        return smf.glm(formula, d, family=BIN).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(d.cluster)[0]})
    except Exception:
        return smf.glm(formula, d, family=BIN).fit()

def orrow(label, d, model, term="early_restructuring"):
    b = model.params[term]; lo, hi = model.conf_int().loc[term]
    return {"analysis": label, "n": len(d), "events": int(d.y1.sum()), "exposed": int(d.early_restructuring.sum()),
            "odds_ratio": float(np.exp(b)), "or_lo": float(np.exp(lo)), "or_hi": float(np.exp(hi)), "p_value": float(model.pvalues[term])}

def severe_diagnostics(d):
    res = {}
    ps_m = smf.glm("early_restructuring ~ warn_worst + " + COV.replace("C(worst_cat) + ", ""), d, family=BIN).fit()
    d = d.assign(ps=ps_m.predict(d).clip(1e-4, 1 - 1e-4))
    q = lambda s: [float(x) for x in np.percentile(s, [0, 5, 25, 50, 75, 95, 100])]
    res["propensity quantiles exposed"] = q(d[d.early_restructuring == 1].ps); res["propensity quantiles unexposed"] = q(d[d.early_restructuring == 0].ps)
    res["share in common support 0.05 to 0.95"] = float(d.ps.between(0.05, 0.95).mean())
    pt = d.early_restructuring.mean()
    d["w"] = np.where(d.early_restructuring == 1, pt / d.ps, (1 - pt) / (1 - d.ps))
    lo, hi = d.w.quantile([0.01, 0.99]); d["w"] = d.w.clip(lo, hi)
    covs = ["warn_risk", "log_commit_asof", "approval_fy", "months_to_warning", "prior_restructuring", "warn_worst"]
    def smd(col, wts=None):
        a, b = d[d.early_restructuring == 1], d[d.early_restructuring == 0]
        wa = None if wts is None else wts[d.early_restructuring == 1]; wb = None if wts is None else wts[d.early_restructuring == 0]
        ma, mb = np.average(a[col], weights=wa), np.average(b[col], weights=wb)
        va, vb = np.average((a[col] - ma) ** 2, weights=wa), np.average((b[col] - mb) ** 2, weights=wb)
        return float((ma - mb) / np.sqrt((va + vb) / 2)) if va + vb > 0 else 0.0
    res["standardised mean differences before weighting"] = {c: smd(c) for c in covs}
    res["standardised mean differences after weighting"] = {c: smd(c, d.w.values) for c in covs}
    def ipw_or(dd):
        m = smf.glm("y1 ~ early_restructuring", dd, family=BIN, freq_weights=dd.w).fit()
        p1 = np.average(dd.y1[dd.early_restructuring == 1], weights=dd.w[dd.early_restructuring == 1]); p0 = np.average(dd.y1[dd.early_restructuring == 0], weights=dd.w[dd.early_restructuring == 0])
        return float(np.exp(m.params["early_restructuring"])), float(p1 - p0)
    est = {}
    est["Adjusted logistic (strict covariates)"] = fit(d, "y1 ~ early_restructuring + " + COV)
    est["Reduced covariates (severity, risk, timing)"] = fit(d, "y1 ~ early_restructuring + warn_risk + months_to_warning + prior_restructuring")
    dt = d[d.ps.between(0.05, 0.95)]
    est["Adjusted logistic, common support 0.05 to 0.95"] = fit(dt, "y1 ~ early_restructuring + " + COV)
    rows = [orrow("Severe: " + k, dt if "support" in k else d, v) for k, v in est.items()]
    # cluster bootstrap for adjusted OR and IPW
    rng = np.random.default_rng(SEED); cl = d.cluster.unique(); bo, bi, brd = [], [], []
    for _ in range(1000):
        pick = rng.choice(cl, len(cl), replace=True); bd = pd.concat([d[d.cluster == c] for c in pick], ignore_index=True)
        if bd.early_restructuring.nunique() < 2 or bd.y1.nunique() < 2: continue
        try:
            bo.append(float(np.exp(smf.glm("y1 ~ early_restructuring + " + COV, bd, family=BIN).fit().params["early_restructuring"])))
        except Exception: pass
        try:
            o, rd = ipw_or(bd); bi.append(o); brd.append(rd)
        except Exception: pass
    o, rd = ipw_or(d)
    rows.append({"analysis": "Severe: IPW (stabilised, trimmed 1-99%)", "n": len(d), "events": int(d.y1.sum()), "exposed": int(d.early_restructuring.sum()),
                 "odds_ratio": o, "or_lo": float(np.percentile(bi, 2.5)), "or_hi": float(np.percentile(bi, 97.5)), "p_value": np.nan,
                 "risk_difference": rd, "rd_lo": float(np.percentile(brd, 2.5)), "rd_hi": float(np.percentile(brd, 97.5))})
    res["cluster bootstrap adjusted OR: median, 2.5th, 97.5th percentile, share below 1, valid resamples"] = [float(np.median(bo)), float(np.percentile(bo, 2.5)), float(np.percentile(bo, 97.5)), float(np.mean(np.array(bo) < 1)), len(bo)]
    # leave one region out
    lro = {}
    for reg in d.ieg_region.dropna().unique():
        dd = d[d.ieg_region != reg]
        try: lro[reg] = float(np.exp(fit(dd, "y1 ~ early_restructuring + " + COV).params["early_restructuring"]))
        except Exception: lro[reg] = None
    res["leave-one-region-out adjusted OR"] = lro
    # E-value for the adjusted OR (outcome not rare: square-root transform to approximate risk ratio)
    orv = rows[0]["odds_ratio"]; rr = np.sqrt(orv); rr = 1 / rr if rr < 1 else rr
    res["E-value (point, approximate risk-ratio scale)"] = float(rr + np.sqrt(rr * (rr - 1)))
    hi = rows[0]["or_hi"]; rrh = np.sqrt(hi); rrh = 1 / rrh if rrh < 1 else rrh
    res["E-value (confidence limit nearest 1)"] = float(rrh + np.sqrt(rrh * (rrh - 1))) if hi < 1 else 1.0
    return rows, res

def main():
    c1, pan, ev, fin = load(); rows = []
    for rule in ["MU or worse", "U or worse", "PDO only", "IP only", "Risk High", "Persistent (two consecutive ISRs)"]:
        for L in ([6, 12, 18] if rule == "MU or worse" else [12]):
            d = build(c1, pan, ev, fin, rule, L)
            if d.early_restructuring.nunique() < 2: continue
            rows.append(orrow(f"Warning {rule}; landmark {L}", d, fit(d, "y1 ~ early_restructuring + " + COV)))
    d = build(c1, pan, ev, fin)
    for evt in ["extension only", "substantive", "level 2 only"]:
        de = build(c1, pan, ev, fin, events=evt)
        if de.early_restructuring.nunique() == 2: rows.append(orrow(f"Restructuring classified {evt} (keyword rules, unvalidated)", de, fit(de, "y1 ~ early_restructuring + " + COV)))
    dg = d[d.max_gap_to_landmark.fillna(0) <= 9]; rows.append(orrow("Excluding projects with an ISR gap over 9 months", dg, fit(dg, "y1 ~ early_restructuring + " + COV)))
    rows.append(orrow("Adjusting for longest ISR gap", d, fit(d.assign(gap=d.max_gap_to_landmark.fillna(d.max_gap_to_landmark.median())), "y1 ~ early_restructuring + gap + " + COV)))
    for sev in ["3", "2", "1"]:
        ds = d[d.worst_cat == sev] if sev != "3" else d[d.warn_worst == 3]
        if sev == "2": ds = d[d.warn_worst <= 2]
        if sev == "1": continue
        if ds.early_restructuring.nunique() == 2 and len(ds) > 40:
            rows.append(orrow({"3": "Severity: first warning Moderately Unsatisfactory", "2": "Severity: first warning Unsatisfactory or worse (within MU cohort)"}[sev], ds, fit(ds, "y1 ~ early_restructuring + " + COV.replace("C(worst_cat) + ", ""))))
    dgz = d.dropna(subset=["ge_z"]); inter = fit(dgz, "y1 ~ early_restructuring * ge_z + " + COV)
    rows.append(orrow("H3 interaction with GE (strict covariates)", dgz, inter, "early_restructuring:ge_z"))
    rows.append(orrow("GE main effect (strict covariates)", dgz, fit(dgz, "y1 ~ early_restructuring + ge_z + " + COV), "ge_z"))
    sev = build(c1, pan, ev, fin, "U or worse", 12)
    srows, diag = severe_diagnostics(sev)
    rows += srows
    res = pd.DataFrame(rows); res.to_csv(OUT / "Strict Landmark Associations.csv", index=False)
    (OUT / "Severe Warning Diagnostics.json").write_text(json.dumps(diag, indent=1), encoding="utf-8")
    print(res.round(3).to_string()); print(json.dumps(diag, indent=1))

if __name__ == "__main__":
    main()
