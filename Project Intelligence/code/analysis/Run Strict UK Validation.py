"""Post-protocol UK sensitivity (29 November 2026): repeated-project dependence (project-
cluster bootstrap), the 2022 change from five-point to three-point assessments (separate
evaluation by outcome era, era indicator) and unequal release intervals (consecutive-release
pairs only; interval covariate). Protocol results remain in results/uk validation.

Run: python "code/analysis/Run Strict UK Validation.py"
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
P = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(P / "code" / "pipeline"))
import piuk
OUT = P / "results" / "strict"; OUT.mkdir(parents=True, exist_ok=True); SEED = 20261129

PANEL = P / "datasets" / "processed" / "UK Harmonised Panel.csv"

def panel():
    """Builds the harmonised UK panel from the raw GMPP files. The release package omits the raw
    files (they name Senior Responsible Owners), so the saved panel is used when they are absent."""
    if not (P / "datasets" / "raw" / "UK Major Projects" / "files").exists():
        return pd.read_csv(PANEL)
    d, _ = piuk.load(); p = piuk.build_panel(d)
    p["wlc_change"] = p.wlc_change.replace([np.inf, -np.inf], np.nan).clip(-1, 3); p["slip_months"] = p.slip_months.clip(-120, 120)
    p["fy_variance"] = pd.to_numeric(p.get("fy_variance_num"), errors="coerce").clip(-100, 300)
    nt = p.next_year >= 2022
    p["y"] = np.where(p.next_dca.isna(), np.nan, np.where(nt, (p.next_dca == 1).astype(float), (p.next_dca <= 2).astype(float)))
    p["dca_now"] = p.dca_code; p["dca_red_now"] = np.where(p.three_point, p.dca_code == 1, p.dca_code <= 2).astype(float)
    p.loc[p.dca_code.isna(), "dca_red_now"] = np.nan
    p["interval"] = p.next_year - p.release_year; p["three_point_now"] = p.three_point.astype(float); p["three_point_next"] = nt.astype(float)
    s = p[p.y.notna() & p.dca_now.notna()].copy(); s["split"] = np.where(s.release_year <= 2019, "train", "test")
    keep = ["key", "dept", "release_year", "next_year", "interval", "dca_now", "dca_red_now", "fy_variance", "wlc_change", "slip_months", "three_point_now", "three_point_next", "y", "split"]
    s = s[keep]
    s.to_csv(PANEL, index=False)
    return s

def run(s, label, base, integ):
    tr, te = s[s.split == "train"], s[s.split == "test"]
    if te.y.nunique() < 2 or tr.y.nunique() < 2: return None
    pr = {}
    for name, cols in [("Baseline", base), ("Integrated", integ)]:
        m = Pipeline([("imp", SimpleImputer(strategy="median", add_indicator=True)), ("sc", StandardScaler()), ("lr", LogisticRegression(C=1.0, max_iter=2000))])
        m.fit(tr[cols], tr.y); pr[name] = m.predict_proba(te[cols])[:, 1]
    y = te.y.values; keys = te.key.values; uk = np.unique(keys); idx = {k: np.where(keys == k)[0] for k in uk}
    rng = np.random.default_rng(SEED); bs = {k: [] for k in pr}; dif = []
    for _ in range(2000):
        pick = rng.choice(uk, len(uk), replace=True); i = np.concatenate([idx[k] for k in pick])
        if y[i].sum() in (0, len(i)): continue
        a = {k: roc_auc_score(y[i], v[i]) for k, v in pr.items()}
        for k in a: bs[k].append(a[k])
        dif.append(a["Integrated"] - a["Baseline"])
    out = {"analysis": label, "n_train": len(tr), "n_test": len(te), "test_projects": int(len(uk)), "events_test": int(y.sum())}
    for k, v in pr.items():
        out[f"auroc_{k}"] = roc_auc_score(y, v); out[f"auroc_{k}_lo"], out[f"auroc_{k}_hi"] = np.percentile(bs[k], [2.5, 97.5])
        out[f"auprc_{k}"] = average_precision_score(y, v); out[f"brier_{k}"] = brier_score_loss(y, v)
    out["delta_point"] = out["auroc_Integrated"] - out["auroc_Baseline"]; out["delta_bootstrap_mean"] = float(np.mean(dif))
    out["delta_lo"], out["delta_hi"] = np.percentile(dif, [2.5, 97.5])
    return out

def main():
    s = panel()
    base = ["dca_now", "dca_red_now"]; integ = base + ["fy_variance", "wlc_change", "slip_months"]
    rows = [run(s, "Protocol specification, project-cluster bootstrap", base, integ),
            run(s, "With interval and scale-era indicators", base + ["interval", "three_point_now", "three_point_next"], integ + ["interval", "three_point_now", "three_point_next"]),
            run(s[s.interval == 1], "Consecutive-release pairs only", base, integ),
            run(s[(s.split == "train") | (s.three_point_next == 0)], "Test outcomes on five-point scale (releases 2020-2021)", base, integ),
            run(s[(s.split == "train") | (s.three_point_now == 1)], "Test predictors and outcomes on three-point scale (releases 2022+)", base, integ)]
    res = pd.DataFrame([r for r in rows if r]); res.to_csv(OUT / "UK Sensitivity.csv", index=False)
    rep = s.groupby("key").size(); info = {"project_release_rows": len(s), "projects": int(s.key.nunique()), "rows_per_project_median": float(rep.median()),
            "rows_per_project_max": int(rep.max()), "interval_distribution": s.interval.value_counts().sort_index().astype(int).to_dict()}
    (OUT / "UK Panel Structure.json").write_text(json.dumps(info, indent=1, default=int))
    print(res.round(3).to_string()); print(info)

if __name__ == "__main__":
    main()
