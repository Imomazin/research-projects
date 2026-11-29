"""Gate 5, RQ2 and RQ3 (H2 and H3) under Frozen Protocol v1.0.

Describes time from first documented warning to first disclosed restructuring with
cumulative incidence (project closure without restructuring as a competing event) and
tests the landmark association between early restructuring and the IEG outcome, plus
its modification by country government effectiveness. Associations are observational.

Run: python "code/analysis/Run Response Timing.py"
"""
import json
from pathlib import Path
import numpy as np, pandas as pd
import statsmodels.formula.api as smf
from lifelines import AalenJohansenFitter, KaplanMeierFitter

P = Path(__file__).resolve().parents[2]
OUT = P / "results" / "response timing"; OUT.mkdir(parents=True, exist_ok=True)
CUTOFF = pd.Timestamp("2026-11-29")

def load():
    m = pd.read_csv(P / "datasets" / "interim" / "Project Master.csv", parse_dates=["approval_date", "closing_date_current", "original_closing"])
    pan = pd.read_csv(P / "datasets" / "interim" / "ISR Panel.csv.gz", parse_dates=["report_date"])
    ev = pd.read_csv(P / "datasets" / "interim" / "Response Events.csv", parse_dates=["event_date"])
    return m, pan, ev

def first_warning(pan, threshold=3):
    w = pan[(pan.pdo_cur <= threshold) | (pan.ip_cur <= threshold)].sort_values("report_date")
    f = w.groupby("project_id").head(1).set_index("project_id")
    return pd.DataFrame({"warn_date": f.report_date, "warn_pdo": f.pdo_cur, "warn_ip": f.ip_cur, "warn_risk": f.risk_cur, "warn_seq": f.seq_no})

def cohort(m, which):
    base = m[(m.instrument.isin(["IPF"]) | m.instrument.isna()) & (m.approval_fy >= 2011) & (m.complete_isr == True)]
    if which == "C1":
        base = base[base.y1.notna() & (base.eval_type_first == "ICRR") & (base.instrument == "IPF")]
    return base

def timing(m, pan, ev):
    c2 = cohort(m, "C2"); w = first_warning(pan)
    d = c2.merge(w, left_on="project_id", right_index=True, how="inner")
    r = ev[ev.pp_kind == "restructuring"]
    after = r.merge(d[["project_id", "warn_date"]], on="project_id")
    after = after[after.event_date >= after.warn_date].groupby("project_id").event_date.min().rename("resp_date")
    d = d.merge(after, left_on="project_id", right_index=True, how="left")
    end = np.where(d.status == "Closed", d.closing_date_current, CUTOFF)
    d["end_date"] = pd.to_datetime(end)
    d["months"] = ((d.resp_date.fillna(d.end_date) - d.warn_date).dt.days / 30.44).clip(lower=0.01)
    d["event"] = np.where(d.resp_date.notna() & (d.resp_date <= d.end_date), 1, np.where(d.status == "Closed", 2, 0))
    d = d[d["months"].notna()]
    ajf = AalenJohansenFitter(seed=1); ajf.fit(d["months"], d.event, event_of_interest=1)
    ci = ajf.cumulative_density_.reset_index(); ci.columns = ["months", "cumulative_incidence_restructuring"]
    ajf2 = AalenJohansenFitter(seed=1); ajf2.fit(d["months"], d.event, event_of_interest=2)
    ci2 = ajf2.cumulative_density_.reset_index(); ci2.columns = ["months", "cumulative_incidence_closure_without_restructuring"]
    ci.to_csv(OUT / "Cumulative Incidence Restructuring.csv", index=False); ci2.to_csv(OUT / "Cumulative Incidence Closure.csv", index=False)
    def at(c, col, t): s = c[c.months <= t]; return float(s[col].iloc[-1]) if len(s) else 0.0
    summ = {"C2 projects with a warning": int(len(d)), "restructured after warning": int((d.event == 1).sum()),
            "closed without restructuring after warning": int((d.event == 2).sum()), "censored ongoing": int((d.event == 0).sum()),
            **{f"cumulative incidence of restructuring by {t} months": at(ci, "cumulative_incidence_restructuring", t) for t in (6, 12, 24, 36)},
            "median months warning to restructuring among restructured": float(d[d.event == 1]["months"].median())}
    return d, summ

def landmark(m, pan, ev, L=12, threshold=3):
    c1 = cohort(m, "C1"); w = first_warning(pan, threshold)
    d = c1.merge(w, left_on="project_id", right_index=True, how="inner")
    d["landmark"] = d.warn_date + pd.to_timedelta(L * 30.44, unit="D")
    closed_before = (d.status == "Closed") & (d.closing_date_current <= d.landmark)
    n_all = len(d); d = d[~closed_before]
    r = ev[ev.pp_kind == "restructuring"].merge(d[["project_id", "warn_date", "landmark"]], on="project_id")
    early = r[(r.event_date >= r.warn_date) & (r.event_date <= r.landmark)].project_id.unique()
    prior = r[r.event_date < r.warn_date].project_id.unique()
    d["early_restructuring"] = d.project_id.isin(early).astype(int)
    d["prior_restructuring"] = d.project_id.isin(prior).astype(int)
    d["warn_worst"] = d[["warn_pdo", "warn_ip"]].min(axis=1)
    d["months_to_warning"] = (d.warn_date - d.approval_date).dt.days / 30.44
    d["ge_z"] = (d.wgi_ge - d.wgi_ge.mean()) / d.wgi_ge.std()
    d["practice_group"] = d.practice_group.fillna("Unknown"); d["warn_risk"] = d.warn_risk.fillna(d.warn_risk.median())
    d["cluster"] = d.iso3.fillna("MULTI")
    dd = d.dropna(subset=["y1", "warn_worst", "log_commitment", "months_to_warning", "approval_fy"]).copy()
    f0 = "y1 ~ early_restructuring + C(warn_worst) + warn_risk + log_commitment + C(ieg_region) + C(practice_group) + approval_fy + months_to_warning + prior_restructuring"
    res = {}
    unadj = smf.glm("y1 ~ early_restructuring", dd, family=__import__("statsmodels.api").api.families.Binomial()).fit()
    adj = smf.glm(f0, dd, family=__import__("statsmodels.api").api.families.Binomial()).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(dd.cluster)[0]})
    dg = dd.dropna(subset=["ge_z"]).copy()
    adj_g = smf.glm(f0 + " + ge_z", dg, family=__import__("statsmodels.api").api.families.Binomial()).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(dg.cluster)[0]})
    inter = smf.glm(f0 + " + ge_z + early_restructuring:ge_z", dg, family=__import__("statsmodels.api").api.families.Binomial()).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(dg.cluster)[0]})
    def row(model, term, label, n):
        b = model.params[term]; lo, hi = model.conf_int().loc[term]
        return {"model": label, "term": term, "n": n, "events": int(model.model.endog.sum()), "odds_ratio": float(np.exp(b)),
                "or_lo": float(np.exp(lo)), "or_hi": float(np.exp(hi)), "p_value": float(model.pvalues[term])}
    rows = [row(unadj, "early_restructuring", f"Unadjusted L={L}", len(dd)), row(adj, "early_restructuring", f"Adjusted L={L}", len(dd)),
            row(adj_g, "early_restructuring", f"Adjusted with GE L={L}", len(dg)), row(inter, "early_restructuring:ge_z", f"Interaction with GE L={L}", len(dg)),
            row(adj_g, "ge_z", f"GE main effect L={L}", len(dg))]
    # average marginal difference in predicted risk for exposure in the adjusted model
    p1 = adj.predict(dd.assign(early_restructuring=1)); p0 = adj.predict(dd.assign(early_restructuring=0))
    meta = {"warned C1 projects": n_all, "excluded closed before landmark": int(n_all - len(d)), "analysed": len(dd),
            "exposed early restructuring": int(dd.early_restructuring.sum()), "outcome rate exposed": float(dd[dd.early_restructuring == 1].y1.mean()),
            "outcome rate unexposed": float(dd[dd.early_restructuring == 0].y1.mean()), "adjusted risk difference": float((p1 - p0).mean())}
    # overlap check: exposure model
    ps = smf.glm("early_restructuring ~ C(warn_worst) + warn_risk + log_commitment + C(ieg_region) + C(practice_group) + approval_fy + months_to_warning + prior_restructuring",
                 dd, family=__import__("statsmodels.api").api.families.Binomial()).fit()
    dd["ps"] = ps.predict(dd)
    meta["propensity range exposed"] = [float(dd[dd.early_restructuring == 1].ps.min()), float(dd[dd.early_restructuring == 1].ps.max())]
    meta["propensity range unexposed"] = [float(dd[dd.early_restructuring == 0].ps.min()), float(dd[dd.early_restructuring == 0].ps.max())]
    return pd.DataFrame(rows), meta, dd

def main():
    m, pan, ev = load()
    d, summ = timing(m, pan, ev)
    allrows, metas = [], {}
    for L in (12, 6, 18):
        t, meta, dd = landmark(m, pan, ev, L=L); allrows.append(t); metas[f"L{L}"] = meta
        if L == 12: dd[["project_id", "y1", "early_restructuring", "warn_worst", "warn_risk", "ge_z", "ps"]].to_csv(OUT / "Landmark Analysis Data L12.csv", index=False)
    t, meta, _ = landmark(m, pan, ev, L=12, threshold=2); t["model"] = t.model + " threshold U"; allrows.append(t); metas["L12 threshold U"] = meta
    res = pd.concat(allrows); res.to_csv(OUT / "Landmark Associations.csv", index=False)
    (OUT / "Response Timing Summary.json").write_text(json.dumps({"timing": summ, "landmark": metas}, indent=1, default=float), encoding="utf-8")
    print(json.dumps(summ, indent=1)); print(res.round(3).to_string()); print(json.dumps(metas, indent=1, default=float))

if __name__ == "__main__":
    main()
