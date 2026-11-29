"""External transportability test in UK GMPP releases (Frozen Protocol v1.0).

Unit: project x release. Outcome: next release Delivery Confidence Assessment at Red or
Amber/Red (five-point releases) or Red (three-point releases from 2022). Baseline uses the
current assessment only; the integrated model adds budget variance, whole-life cost change
and end-date slippage. Train on releases to 2019, test on releases from 2020. UK labels are
never pooled with World Bank outcomes.

Run: python "code/analysis/Run UK Validation.py"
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
SEED = 20261129
OUT = P / "results" / "uk validation"; OUT.mkdir(parents=True, exist_ok=True)

def main():
    d, audit = piuk.load(); p = piuk.build_panel(d)
    p["wlc_change"] = p.wlc_change.replace([np.inf, -np.inf], np.nan).clip(-1, 3)
    p["slip_months"] = p.slip_months.clip(-120, 120)
    p["fy_variance"] = pd.to_numeric(p.get("fy_variance_num"), errors="coerce").clip(-100, 300)
    next_three = p.next_year >= 2022
    p["y"] = np.where(p.next_dca.isna(), np.nan, np.where(next_three, (p.next_dca == 1).astype(float), (p.next_dca <= 2).astype(float)))
    # current assessment harmonised to an ordinal where three-point releases map Red=1, Amber=3, Green=5
    p["dca_now"] = p.dca_code
    p["dca_red_now"] = np.where(p.three_point, p.dca_code == 1, p.dca_code <= 2).astype(float)
    p.loc[p.dca_code.isna(), "dca_red_now"] = np.nan
    s = p[p.y.notna() & p.dca_now.notna()].copy()
    s["split"] = np.where(s.release_year <= 2019, "train", "test")
    tr, te = s[s.split == "train"], s[s.split == "test"]
    base = ["dca_now", "dca_red_now"]; integ = base + ["fy_variance", "wlc_change", "slip_months"]
    res, preds = [], {}
    for name, cols in [("Baseline current DCA", base), ("Integrated", integ)]:
        m = Pipeline([("imp", SimpleImputer(strategy="median", add_indicator=True)), ("sc", StandardScaler()), ("lr", LogisticRegression(C=1.0, max_iter=2000))])
        m.fit(tr[cols], tr.y); pr = m.predict_proba(te[cols])[:, 1]; preds[name] = pr
        res.append({"model": name, "n_train": len(tr), "events_train": int(tr.y.sum()), "n_test": len(te), "events_test": int(te.y.sum()),
                    "auroc": roc_auc_score(te.y, pr), "auprc": average_precision_score(te.y, pr), "brier": brier_score_loss(te.y, pr)})
    rng = np.random.default_rng(SEED); y = te.y.values; diffs = []; aus = {k: [] for k in preds}
    for b in range(2000):
        i = rng.integers(0, len(y), len(y))
        if y[i].sum() in (0, len(i)): continue
        a = {k: roc_auc_score(y[i], v[i]) for k, v in preds.items()}
        for k in a: aus[k].append(a[k])
        diffs.append(a["Integrated"] - a["Baseline current DCA"])
    for r in res: r["auroc_lo"], r["auroc_hi"] = np.percentile(aus[r["model"]], [2.5, 97.5])
    pd.DataFrame(res).to_csv(OUT / "UK Model Performance.csv", index=False)
    summary = {"delta_auroc_integrated_minus_baseline": float(np.mean(diffs)), "lo": float(np.percentile(diffs, 2.5)),
               "hi": float(np.percentile(diffs, 97.5)), "p_one_sided": float((np.array(diffs) <= 0).mean()),
               "releases": sorted(int(x) for x in s.release_year.unique()), "projects_linked": int(s.key.nunique()),
               "feature_coverage_test": {c: float(te[c].notna().mean()) for c in integ},
               "outcome_rate_train": float(tr.y.mean()), "outcome_rate_test": float(te.y.mean())}
    (OUT / "UK Validation Summary.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
    cov = p.groupby("release_year").agg(projects=("key", "size"), dca_available=("dca_code", lambda x: float(x.notna().mean())),
                                        linked_to_next=("next_dca", lambda x: float(x.notna().mean()))).reset_index()
    cov.to_csv(OUT / "UK Release Coverage.csv", index=False)
    print(pd.DataFrame(res).round(3).to_string()); print(json.dumps(summary, indent=1))

if __name__ == "__main__":
    main()
