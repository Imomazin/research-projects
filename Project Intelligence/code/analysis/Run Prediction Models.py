"""Gate 5, RQ1 and RQ4 (H1 and H4) under Frozen Protocol v1.0.

Compares B1 (lagged rating), B2 (ratings plus ordinary delivery metrics) and I (integrated
signals) on a chronological approval-cohort holdout, with project-level bootstrap
uncertainty, calibration, decision curves and a fixed-capacity triage simulation.

Run: python "code/analysis/Run Prediction Models.py" [--decision D1] [--variant primary]
Outputs go to results/<variant> <decision>/.
"""
import argparse, json, sys
from pathlib import Path
import numpy as np, pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, brier_score_loss, roc_auc_score
from sklearn.model_selection import GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
import statsmodels.api as sm

P = Path(__file__).resolve().parents[2]
SEED = 20261129
B1_NUM = ["pdo_last", "ip_last"]
B2_NUM = B1_NUM + ["disbursed_share", "log_commitment"]
CAT = ["ieg_region", "practice_group", "lending_group", "fcs"]
I_NUM = B2_NUM + ["pdo_min", "ip_min", "n_downgrades", "share_warning", "risk_last", "risk_rose", "n_isr",
                  "max_gap_months", "months_since_last_isr", "n_restructurings", "n_af", "wgi_ge"]
SETS = {"B1": (B1_NUM, []), "B2": (B2_NUM, CAT), "I": (I_NUM, CAT)}

def pipe(num, cat, model):
    pre = ColumnTransformer([("num", Pipeline([("imp", SimpleImputer(strategy="median", add_indicator=True)), ("sc", StandardScaler())]), num)]
                            + ([("cat", Pipeline([("imp", SimpleImputer(strategy="constant", fill_value="missing")),
                                                  ("oh", OneHotEncoder(handle_unknown="ignore", min_frequency=10))]), cat)] if cat else []))
    return Pipeline([("pre", pre), ("m", model)])

def fit_logit(Xtr, ytr, num, cat):
    gs = GridSearchCV(pipe(num, cat, LogisticRegression(max_iter=5000)), {"m__C": [0.01, 0.03, 0.1, 0.3, 1, 3, 10]},
                      cv=StratifiedKFold(5, shuffle=True, random_state=SEED), scoring="neg_log_loss")
    gs.fit(Xtr, ytr); return gs.best_estimator_, gs.best_params_["m__C"]

def fit_hgb(Xtr, ytr, num, cat):
    gs = GridSearchCV(pipe(num, cat, HistGradientBoostingClassifier(random_state=SEED, early_stopping=False)),
                      {"m__max_depth": [2, 3], "m__learning_rate": [0.03, 0.1], "m__max_iter": [100, 300], "m__min_samples_leaf": [20, 50]},
                      cv=StratifiedKFold(5, shuffle=True, random_state=SEED), scoring="neg_log_loss")
    gs.fit(Xtr, ytr); return gs.best_estimator_, gs.best_params_

def calib(y, p):
    p = np.clip(p, 1e-6, 1 - 1e-6); lp = np.log(p / (1 - p))
    try:
        slope = sm.GLM(y, sm.add_constant(lp), family=sm.families.Binomial()).fit().params[1]
        inter = sm.GLM(y, np.ones_like(lp), family=sm.families.Binomial(), offset=lp).fit().params[0]
    except Exception:
        slope, inter = np.nan, np.nan
    return inter, slope

def metrics(y, p):
    inter, slope = calib(y, p)
    return {"auroc": roc_auc_score(y, p), "auprc": average_precision_score(y, p), "brier": brier_score_loss(y, p),
            "cal_intercept": inter, "cal_slope": slope}

def net_benefit(y, p, t):
    n = len(y); tp = ((p >= t) & (y == 1)).sum(); fp = ((p >= t) & (y == 0)).sum()
    return tp / n - fp / n * t / (1 - t)

def triage_rank(df):
    """Rules-based triage: projects with latest PDO or IP at warning level first, ordered by
    lowest latest rating then highest latest risk; the rest follow in the same order."""
    worst = df[["pdo_last", "ip_last"]].min(axis=1).fillna(4.5)
    warn = (worst <= 3).astype(int)
    key = pd.DataFrame({"warn": -warn, "worst": worst, "risk": -df.risk_last.fillna(2.5), "tie": np.arange(len(df))})
    order = key.sort_values(["warn", "worst", "risk", "tie"]).index
    score = pd.Series(np.arange(len(df))[::-1], index=order).reindex(df.index)
    return score.values.astype(float)

def recall_at(y, score, frac):
    k = max(1, int(round(frac * len(y)))); idx = np.argsort(-score, kind="stable")[:k]
    return y[idx].sum() / max(1, y.sum()), y[idx].mean()

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--decision", default="D1"); ap.add_argument("--variant", default="primary")
    ap.add_argument("--boot", type=int, default=2000)
    a = ap.parse_args()
    F = pd.read_csv(P / "datasets" / "processed" / f"Features {a.decision}.csv")
    outcome = "y1"
    if a.variant == "y3": outcome = "y3"
    if a.variant == "closing_split":
        F["split"] = np.where(F.closing_fy <= 2021, "train", "test")
    if a.variant == "no_covid":
        F = F[~F.approval_fy.isin([2020, 2021])]
    if a.variant == "complete_case":
        F = F.dropna(subset=list(dict.fromkeys(I_NUM)))
    if a.variant == "shuffled":
        rng0 = np.random.default_rng(SEED); F[outcome] = rng0.permutation(F[outcome].values)
    F = F[F[outcome].notna()].reset_index(drop=True)
    tr, te = F[F.split == "train"], F[F.split == "test"]
    ytr, yte = tr[outcome].astype(int).values, te[outcome].astype(int).values
    out = P / "results" / f"{a.variant} {a.decision}"; out.mkdir(parents=True, exist_ok=True)
    preds, params = {}, {}
    for name, (num, cat) in SETS.items():
        m, c = fit_logit(tr, ytr, num, cat); preds[name] = m.predict_proba(te)[:, 1]; params[name] = {"C": c}
        if name == "I":
            coef = m.named_steps["m"].coef_[0]; names = m.named_steps["pre"].get_feature_names_out()
            pd.DataFrame({"feature": names, "coefficient_standardised": coef}).sort_values("coefficient_standardised").to_csv(out / "Integrated Logistic Coefficients.csv", index=False)
    if ytr.sum() >= 200:
        m, prm = fit_hgb(tr, ytr, I_NUM, CAT); preds["I-GB"] = m.predict_proba(te)[:, 1]; params["I-GB"] = prm
    preds["Triage rule"] = triage_rank(te.reset_index(drop=True)) / len(te)
    # point metrics
    rows = []
    for k, p in preds.items():
        r = {"model": k, **(metrics(yte, p) if k != "Triage rule" else {"auroc": roc_auc_score(yte, p), "auprc": average_precision_score(yte, p)})}
        rows.append(r)
    # bootstrap
    rng = np.random.default_rng(SEED); n = len(yte); B = a.boot
    boot = {k: [] for k in preds}; diffs = {("I", "B2"): [], ("I", "B1"): [], ("B2", "B1"): []}
    if "I-GB" in preds: diffs[("I-GB", "B2")] = []
    cap = {k: {f: [] for f in (0.1, 0.2, 0.3)} for k in ["I", "B2", "Triage rule"]}; capdiff = []
    for b in range(B):
        i = rng.integers(0, n, n); yb = yte[i]
        if yb.sum() in (0, len(yb)): continue
        au = {k: roc_auc_score(yb, p[i]) for k, p in preds.items()}
        for k in preds: boot[k].append((au[k], brier_score_loss(yb, preds[k][i]) if k != "Triage rule" else np.nan))
        for (x, y_), v in diffs.items(): v.append(au[x] - au[y_])
        for k in cap:
            for f in cap[k]: cap[k][f].append(recall_at(yb, preds[k][i], f)[0])
        capdiff.append(cap["I"][0.2][-1] - cap["Triage rule"][0.2][-1])
    for r in rows:
        arr = np.array(boot[r["model"]])
        r["auroc_lo"], r["auroc_hi"] = np.percentile(arr[:, 0], [2.5, 97.5])
        if r["model"] != "Triage rule": r["brier_lo"], r["brier_hi"] = np.percentile(arr[:, 1], [2.5, 97.5])
    perf = pd.DataFrame(rows); perf.insert(1, "n_test", n); perf.insert(2, "events_test", int(yte.sum()))
    perf.insert(3, "n_train", len(ytr)); perf.insert(4, "events_train", int(ytr.sum()))
    perf.to_csv(out / "Model Performance.csv", index=False)
    dif = pd.DataFrame([{"comparison": f"{x} minus {y_}", "delta_auroc": float(np.mean(v)),
                         "lo": float(np.percentile(v, 2.5)), "hi": float(np.percentile(v, 97.5)),
                         "p_one_sided": float((np.array(v) <= 0).mean())} for (x, y_), v in diffs.items()])
    dif.to_csv(out / "Paired AUROC Differences.csv", index=False)
    # decision curve
    th = np.round(np.arange(0.05, 0.51, 0.01), 2); prev = yte.mean()
    dc = pd.DataFrame({"threshold": th, "treat_all": [prev - (1 - prev) * t / (1 - t) for t in th], "treat_none": 0.0,
                       **{k: [net_benefit(yte, p, t) for t in th] for k, p in preds.items() if k != "Triage rule"}})
    dc.to_csv(out / "Decision Curve.csv", index=False)
    # capacity simulation (hypothetical utility)
    caprows = []
    for k in cap:
        for f in cap[k]:
            rec, prec = recall_at(yte, preds[k], f)
            lo, hi = np.percentile(cap[k][f], [2.5, 97.5])
            caprows.append({"policy": k, "capacity_share": f, "projects_reviewed": int(round(f * n)), "recall": rec, "precision": prec, "recall_lo": lo, "recall_hi": hi})
    capdf = pd.DataFrame(caprows)
    for ratio in [3, 5, 10]:
        capdf[f"utility_cost_ratio_1to{ratio}"] = capdf.apply(lambda r: r.recall * yte.sum() * ratio - (r.projects_reviewed - r.recall * yte.sum()), axis=1)
    capdf.to_csv(out / "Capacity Simulation.csv", index=False)
    capd = {"I minus Triage rule recall at 20%": float(np.mean(capdiff)), "lo": float(np.percentile(capdiff, 2.5)),
            "hi": float(np.percentile(capdiff, 97.5)), "p_one_sided": float((np.array(capdiff) <= 0).mean())}
    # calibration bins
    cb = []
    for k, p in preds.items():
        if k == "Triage rule": continue
        q = pd.qcut(p, 10, labels=False, duplicates="drop")
        for b_ in sorted(set(q)):
            cb.append({"model": k, "bin": int(b_), "mean_predicted": float(p[q == b_].mean()), "observed": float(yte[q == b_].mean()), "n": int((q == b_).sum())})
    pd.DataFrame(cb).to_csv(out / "Calibration Bins.csv", index=False)
    pd.DataFrame({"project_id": te.project_id.values, "y": yte, **{k: v for k, v in preds.items()}}).to_csv(out / "Test Predictions.csv", index=False)
    run = {"decision": a.decision, "variant": a.variant, "outcome": outcome, "seed": SEED, "bootstrap": B, "params": params,
           "capacity_test": capd, "feature_sets": {k: v[0] + v[1] for k, v in SETS.items()},
           "features_sha256": __import__("hashlib").sha256((P / "datasets" / "processed" / f"Features {a.decision}.csv").read_bytes()).hexdigest()}
    (out / "Run Manifest.json").write_text(json.dumps(run, indent=1, default=str), encoding="utf-8")
    print(perf.round(3).to_string()); print(dif.round(4).to_string()); print(capd)

if __name__ == "__main__":
    main()
