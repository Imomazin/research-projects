"""Post-protocol sensitivity analyses (29 November 2026). Protocol results are preserved in
results/primary D1 and related folders; these outputs go to results/strict.

Prediction: specifications {protocol, strict} x designs {chronological, rolling-origin}.
Rolling-origin: for each fiscal year Y of the decision date, train only on projects whose
first evaluation was completed by the end of FY Y-1 and whose own decision date preceded FY Y.
Every model reports AUROC, AUPRC, Brier, calibration intercept and slope with 2,000
project-level bootstrap intervals. Capacity results report the point estimate and the
bootstrap mean separately. D1 and D2 are compared on a common project cohort.

Run: python "code/analysis/Run Strict Analyses.py"
"""
import importlib.util, json
from pathlib import Path
import numpy as np, pandas as pd
from sklearn.metrics import average_precision_score, brier_score_loss, roc_auc_score
from lifelines.utils import concordance_index
from statsmodels.miscmodels.ordinal_model import OrderedModel

P = Path(__file__).resolve().parents[2]
OUT = P / "results" / "strict"; OUT.mkdir(parents=True, exist_ok=True)
spec = importlib.util.spec_from_file_location("rpm", P / "code" / "analysis" / "Run Prediction Models.py")
pm = importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
SEED, B = 20261129, 2000
STRICT = {"B1": (["pdo_last", "ip_last"], []),
          "B2": (["pdo_last", "ip_last", "disbursed_share", "log_commitment_asof"], []),
          "I": (["pdo_last", "ip_last", "disbursed_share", "log_commitment_asof", "pdo_min", "ip_min", "n_downgrades", "share_warning",
                 "risk_last", "risk_rose", "n_isr", "max_gap_months", "months_since_last_isr", "n_restructurings", "n_af"], [])}
PROTO = pm.SETS

def load(dp, specname):
    if specname == "strict":
        return pd.read_csv(P / "datasets" / "processed" / f"Features Strict {dp}.csv", parse_dates=["decision_date"])
    F = pd.read_csv(P / "datasets" / "processed" / f"Features {dp}.csv", parse_dates=["decision_date"])
    ev = pd.read_csv(P / "datasets" / "interim" / "Project Master.csv", usecols=["project_id", "eval_fy_first"], low_memory=False)
    return F.merge(ev, on="project_id", how="left")

def fy(d): return d.year + (d.month >= 7)

def predict_chrono(F, sets):
    tr, te = F[F.split == "train"], F[F.split == "test"]
    preds = {}
    for k, (num, cat) in sets.items():
        m, _ = pm.fit_logit(tr, tr.y1.astype(int).values, num, cat); preds[k] = m.predict_proba(te)[:, 1]
    preds["Triage rule"] = pm.triage_rank(te.reset_index(drop=True)) / len(te)
    return te.reset_index(drop=True), preds

def predict_rolling(F, sets, min_events=80):
    F = F.copy(); F["dfy"] = F.decision_date.map(fy)
    parts, folds = [], []
    for Y in sorted(F.dfy.unique()):
        start = pd.Timestamp(year=int(Y) - 1, month=7, day=1)
        tr = F[(F.eval_fy_first <= Y - 1) & (F.decision_date < start)]
        te = F[F.dfy == Y]
        if tr.y1.sum() < min_events or te.y1.sum() < 1 or len(te) < 10: continue
        out = te[["project_id", "y1", "pdo_last", "ip_last", "risk_last"]].copy().reset_index(drop=True)
        for k, (num, cat) in sets.items():
            m, _ = pm.fit_logit(tr, tr.y1.astype(int).values, num, cat); out[k] = m.predict_proba(te)[:, 1]
        out["Triage rule"] = pm.triage_rank(out) / len(out)
        parts.append(out); folds.append({"test_fy": int(Y), "train_n": len(tr), "train_events": int(tr.y1.sum()), "test_n": len(te), "test_events": int(te.y1.sum())})
    allp = pd.concat(parts, ignore_index=True)
    return allp, {k: allp[k].values for k in list(sets) + ["Triage rule"]}, folds

def full_metrics(y, preds, label):
    rng = np.random.default_rng(SEED); n = len(y)
    names = list(preds); point = {}
    for k in names:
        p = preds[k]; r = {"auroc": roc_auc_score(y, p), "auprc": average_precision_score(y, p)}
        if k != "Triage rule":
            r["brier"] = brier_score_loss(y, p); r["cal_intercept"], r["cal_slope"] = pm.calib(y, p)
        point[k] = r
    boots = {k: [] for k in names}; diffs = {}
    pairs = [("I", "B2"), ("I", "B1"), ("B2", "B1"), ("I", "Triage rule")]
    for a, b in pairs: diffs[(a, b)] = []
    for _ in range(B):
        i = rng.integers(0, n, n); yb = y[i]
        if yb.sum() in (0, n): continue
        au = {}
        for k in names:
            p = preds[k][i]; au[k] = roc_auc_score(yb, p); rec = [au[k], average_precision_score(yb, p)]
            if k != "Triage rule":
                ci, cs = pm.calib(yb, p); rec += [brier_score_loss(yb, p), ci, cs]
            boots[k].append(rec)
        for a, b in pairs: diffs[(a, b)].append(au[a] - au[b])
    rows = []
    for k in names:
        arr = np.array(boots[k]); r = {"analysis": label, "model": k, "n": n, "events": int(y.sum())}
        for j, met in enumerate(["auroc", "auprc", "brier", "cal_intercept", "cal_slope"]):
            if met in point[k]:
                r[met] = point[k][met]; r[met + "_lo"], r[met + "_hi"] = np.nanpercentile(arr[:, j], [2.5, 97.5])
        rows.append(r)
    drows = []
    for (a, b), v in diffs.items():
        v = np.array(v); pt = point[a]["auroc"] - point[b]["auroc"]
        drows.append({"analysis": label, "comparison": f"{a} minus {b}", "point_estimate": pt, "bootstrap_mean": float(v.mean()),
                      "lo": float(np.percentile(v, 2.5)), "hi": float(np.percentile(v, 97.5)), "p_one_sided": float((v <= 0).mean())})
    return rows, drows

def capacity(y, preds, label):
    rng = np.random.default_rng(SEED); n = len(y); rows = []
    pol = ["I", "B2", "Triage rule"]; fr = (0.1, 0.2, 0.3)
    bs = {(k, f): [] for k in pol for f in fr}; dI_T, dI_B2 = [], []
    for _ in range(B):
        i = rng.integers(0, n, n); yb = y[i]
        if yb.sum() == 0: continue
        r = {(k, f): pm.recall_at(yb, preds[k][i], f)[0] for k in pol for f in fr}
        for key in r: bs[key].append(r[key])
        dI_T.append(r[("I", 0.2)] - r[("Triage rule", 0.2)]); dI_B2.append(r[("I", 0.2)] - r[("B2", 0.2)])
    for k in pol:
        for f in fr:
            rec, prec = pm.recall_at(y, preds[k], f); v = np.array(bs[(k, f)])
            rows.append({"analysis": label, "policy": k, "capacity_share": f, "projects_reviewed": int(round(f * n)), "recall_point": rec, "precision_point": prec,
                         "recall_bootstrap_mean": float(v.mean()), "recall_lo": float(np.percentile(v, 2.5)), "recall_hi": float(np.percentile(v, 97.5))})
    pt = {k: pm.recall_at(y, preds[k], 0.2)[0] for k in pol}
    d = [{"analysis": label, "comparison": "I minus Triage rule, recall at 20%", "point_estimate": pt["I"] - pt["Triage rule"], "bootstrap_mean": float(np.mean(dI_T)),
          "lo": float(np.percentile(dI_T, 2.5)), "hi": float(np.percentile(dI_T, 97.5)), "p_one_sided": float((np.array(dI_T) <= 0).mean())},
         {"analysis": label, "comparison": "I minus B2, recall at 20%", "point_estimate": pt["I"] - pt["B2"], "bootstrap_mean": float(np.mean(dI_B2)),
          "lo": float(np.percentile(dI_B2, 2.5)), "hi": float(np.percentile(dI_B2, 97.5)), "p_one_sided": float((np.array(dI_B2) <= 0).mean())}]
    return rows, d

def common_cohort(specname, sets):
    """Same test projects at D1 and D2; difference in incremental AUROC (I minus B2) over time."""
    out = {}
    for dp in ["D1", "D2"]:
        F = load(dp, specname); te, pr = predict_chrono(F, sets)
        out[dp] = pd.DataFrame({"project_id": te.project_id, "y": te.y1.astype(int), "I": pr["I"], "B2": pr["B2"], "B1": pr["B1"]})
    c = out["D1"].merge(out["D2"], on=["project_id", "y"], suffixes=("_D1", "_D2"))
    y = c.y.values; rng = np.random.default_rng(SEED)
    def stats(idx):
        yy = y[idx]
        d1 = roc_auc_score(yy, c.I_D1.values[idx]) - roc_auc_score(yy, c.B2_D1.values[idx])
        d2 = roc_auc_score(yy, c.I_D2.values[idx]) - roc_auc_score(yy, c.B2_D2.values[idx])
        return d1, d2, d2 - d1, roc_auc_score(yy, c.I_D2.values[idx]) - roc_auc_score(yy, c.I_D1.values[idx])
    pt = stats(np.arange(len(y))); bs = []
    for _ in range(B):
        i = rng.integers(0, len(y), len(y))
        if y[i].sum() in (0, len(y)): continue
        bs.append(stats(i))
    bs = np.array(bs); labs = ["I minus B2 at D1", "I minus B2 at D2", "Change in incremental AUROC (D2 minus D1)", "AUROC of I at D2 minus D1"]
    return [{"specification": specname, "common_projects": len(y), "events": int(y.sum()), "quantity": l, "point_estimate": pt[j],
             "bootstrap_mean": float(bs[:, j].mean()), "lo": float(np.percentile(bs[:, j], 2.5)), "hi": float(np.percentile(bs[:, j], 97.5)),
             "p_one_sided": float((bs[:, j] <= 0).mean())} for j, l in enumerate(labs)]

def robustness_strict():
    rows = []
    for dp in ["D1", "D2"]:
        F0 = load(dp, "strict")
        for v in ["closing_split", "no_covid", "complete_case", "shuffled"]:
            F = F0.copy()
            if v == "closing_split": F["split"] = np.where(F.closing_fy <= 2021, "train", "test")
            if v == "no_covid": F = F[~F.approval_fy.isin([2020, 2021])]
            if v == "complete_case": F = F.dropna(subset=STRICT["I"][0])
            if v == "shuffled": F["y1"] = np.random.default_rng(SEED).permutation(F.y1.values)
            te, pr = predict_chrono(F, STRICT); y = te.y1.astype(int).values
            rows.append({"decision": dp, "variant": v, "n_test": len(y), "events": int(y.sum()), **{f"auroc_{k}": roc_auc_score(y, p) for k, p in pr.items()}})
        for reg in sorted(F0.ieg_region.dropna().unique()):
            tr, te = F0[F0.ieg_region != reg], F0[F0.ieg_region == reg]
            if te.y1.sum() < 10: continue
            r = {"decision": dp, "variant": f"region held out: {reg}", "n_test": len(te), "events": int(te.y1.sum())}
            for k, (num, cat) in STRICT.items():
                m, _ = pm.fit_logit(tr, tr.y1.astype(int).values, num, cat); r[f"auroc_{k}"] = roc_auc_score(te.y1, m.predict_proba(te)[:, 1])
            r["auroc_Triage rule"] = roc_auc_score(te.y1, pm.triage_rank(te.reset_index(drop=True))); rows.append(r)
        Fo = F0[F0.y2.notna()]; tr, te = Fo[Fo.split == "train"], Fo[Fo.split == "test"]; r = {"decision": dp, "variant": "ordinal outcome concordance", "n_test": len(te)}
        for k in ["B2", "I"]:
            num = STRICT[k][0]; med = tr[num].median(); Xtr = tr[num].fillna(med); Xte = te[num].fillna(med)
            mu, sd = Xtr.mean(), Xtr.std().replace(0, 1); Xtr, Xte = (Xtr - mu) / sd, (Xte - mu) / sd
            mod = OrderedModel(tr.y2.astype(int), Xtr, distr="logit").fit(method="bfgs", disp=False, maxiter=2000)
            r[f"cindex_{k}"] = concordance_index(te.y2, Xte.values @ mod.params[:len(num)].values)
        rows.append(r)
    return pd.DataFrame(rows)

def main():
    allm, alld, allc, allcd, folds_out = [], [], [], [], {}
    for specname, sets in [("protocol", PROTO), ("strict", STRICT)]:
        for dp in ["D1", "D2"]:
            F = load(dp, specname)
            te, pr = predict_chrono(F, sets); y = te.y1.astype(int).values; lab = f"{specname} | chronological | {dp}"
            m, d = full_metrics(y, pr, lab); c, cd = capacity(y, pr, lab); allm += m; alld += d; allc += c; allcd += cd
            ro, prr, folds = predict_rolling(F, sets); y = ro.y1.astype(int).values; lab = f"{specname} | rolling-origin | {dp}"
            m, d = full_metrics(y, prr, lab); c, cd = capacity(y, prr, lab); allm += m; alld += d; allc += c; allcd += cd
            folds_out[lab] = folds
            print("done", specname, dp, flush=True)
    pd.DataFrame(allm).to_csv(OUT / "Model Performance All Metrics.csv", index=False)
    pd.DataFrame(alld).to_csv(OUT / "Paired AUROC Differences.csv", index=False)
    pd.DataFrame(allc).to_csv(OUT / "Capacity Simulation.csv", index=False)
    pd.DataFrame(allcd).to_csv(OUT / "Capacity Differences.csv", index=False)
    (OUT / "Rolling Origin Folds.json").write_text(json.dumps(folds_out, indent=1))
    cc = pd.DataFrame(common_cohort("protocol", PROTO) + common_cohort("strict", STRICT)); cc.to_csv(OUT / "D1 Versus D2 Common Cohort.csv", index=False)
    rb = robustness_strict(); rb.to_csv(OUT / "Strict Robustness.csv", index=False)
    print(pd.DataFrame(allm)[["analysis", "model", "n", "events", "auroc", "auroc_lo", "auroc_hi"]].round(3).to_string())
    print(pd.DataFrame(alld).round(3).to_string()); print(cc.round(3).to_string())

if __name__ == "__main__":
    main()
