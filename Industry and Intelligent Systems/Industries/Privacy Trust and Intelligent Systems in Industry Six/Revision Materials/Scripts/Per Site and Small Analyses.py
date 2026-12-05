"""SC3 (steel joint versus conditional risk), SC4 (RT-IoT benign-class metrics), GC1 (per-site rates)."""
import json, math
import numpy as np, pandas as pd
from sklearn.metrics import average_precision_score
from common import L, saved, fedavg_scores, dp_scores, OUT
from core import cp

out = {}
# SC3: steel, FedAvg, PARC selective policy, held-out test
rows = []
for s in range(1, 11):
    d = saved("steel", "simulated", s)
    for key in ["fedavg", "dp eps 4", "dp eps 8"]:
        e = d["risk_control"][key]["proposed"]["test"]; n = d["test_rows"]
        acc = round(e["coverage"] * n); wrong_acc = round(e["joint_error"] * n)
        rows.append({"seed": s, "model": key, "n": n, "accepted": acc, "wrong_accepted": wrong_acc,
                     "joint": e["joint_error"], "coverage": e["coverage"],
                     "conditional": e["selective_error"] if acc else float("nan")})
st = pd.DataFrame(rows); st.to_csv(OUT / "Steel Joint And Conditional.csv", index=False)
f = st[st.model == "fedavg"]
out["SC3"] = {"mean_joint": f.joint.mean(), "mean_coverage": f.coverage.mean(),
              "ratio_of_means": f.joint.mean() / f.coverage.mean(), "mean_of_ratios": f.conditional.mean(),
              "pooled_conditional": f.wrong_accepted.sum() / f.accepted.sum(),
              "pooled_conditional_cp": cp(int(f.wrong_accepted.sum()), int(f.accepted.sum())),
              "pooled_joint": f.wrong_accepted.sum() / f.n.sum(), "pooled_joint_cp": cp(int(f.wrong_accepted.sum()), int(f.n.sum())),
              "accepted_total": int(f.accepted.sum()), "wrong_accepted_total": int(f.wrong_accepted.sum()), "n_total": int(f.n.sum()),
              "runs_conditional_over_10": int((f.conditional > 0.10).sum()), "runs_joint_over_10": int((f.joint > 0.10).sum()),
              "min_cond": f.conditional.min(), "max_cond": f.conditional.max(),
              "dp_runs_with_acceptance": {k: int((st[st.model == k].accepted > 0).sum()) for k in ["dp eps 4", "dp eps 8"]}}
# SC4: RT-IoT
rows = []
for s in range(1, 6):
    for name, obj in [("fedavg", fedavg_scores("iot", "simulated", s))] + [(f"dp eps {e}", dp_scores("iot", "simulated", s, e)) for e in (8, 4, 1)]:
        p, y = obj["test_scores"], obj["test_labels"]
        prev = y.mean()
        pred = (p >= 0.5).astype(int)
        rows.append({"seed": s, "model": name, "n": len(y), "attack_prevalence": prev, "benign_prevalence": 1 - prev,
                     "pr_auc_attack": average_precision_score(y, p), "pr_auc_benign": average_precision_score(1 - y, 1 - p),
                     "benign_recall": float((pred[y == 0] == 0).mean()), "benign_precision": float((y[pred == 0] == 0).mean()) if (pred == 0).any() else float("nan"),
                     "attack_recall": float(pred[y == 1].mean())})
io = pd.DataFrame(rows); io.to_csv(OUT / "RT-IoT Class Metrics.csv", index=False)
out["SC4"] = io.groupby("model").mean(numeric_only=True).round(4).to_dict(orient="index")
a = pd.read_csv(OUT / "Frozen Policy Audit.csv")
r = a[(a.dataset == "iot") & (a.method.isin(["default", "proposed", "nonprivate_ltt"]))]
out["SC4_rates"] = {f"{k[0]}|{k[1]}": v for k, v in r.groupby(["method", "rule"]).apply(lambda d: {"miss": d.misses.sum() / d.n_pos.sum(), "fa": d.false_alarms.sum() / d.n_neg.sum(),
    "esc": d.escalated.sum() / d.n.sum(), "overlap_share": d.overlap_records.sum() / d.n.sum(),
    "miss_cp": cp(int(d.misses.sum()), int(d.n_pos.sum()))}, include_groups=False).to_dict().items()}
# GC1: per-site rates for PARC, FedAvg, epsilon_C = 4, conservative rule
ps = pd.read_csv(OUT / "Frozen Per Site.csv")
ps = ps[(ps.rule == "conservative") & (ps.method.isin(["proposed", "proposed_clipped", "plugin", "nonprivate_ltt"]))]
site = []
for (ds, de, m, cl), d in ps.groupby(["dataset", "design", "method", "client"]):
    k, n = int(d.misses.sum()), int(d.n_pos.sum()); fa, n0 = int(d.false_alarms.sum()), int(d.n_neg.sum())
    cell = d.assign(r=np.where(d.n_pos > 0, d.misses / d.n_pos.replace(0, np.nan), np.nan))
    site.append({"dataset": ds, "design": de, "method": m, "client": cl, "seeds": len(d),
                 "faults": n, "misses": k, "miss_rate": k / n if n else float("nan"), "miss_cp_low": cp(k, n)[0], "miss_cp_high": cp(k, n)[1],
                 "normals": n0, "false_alarms": fa, "fa_rate": fa / n0 if n0 else float("nan"), "fa_cp_high": cp(fa, n0)[1],
                 "escalation": d.escalated.sum() / d.n.sum(), "automation": 1 - d.escalated.sum() / d.n.sum(),
                 "cells_zero_faults": int((d.n_pos == 0).sum()), "worst_cell_miss": float(np.nanmax(cell.r)) if cell.r.notna().any() else float("nan"),
                 "cells_miss_over_10": int((cell.r > 0.10).sum()), "median_faults_per_cell": float(d.n_pos.median())})
sdf = pd.DataFrame(site); sdf.to_csv(OUT / "Per Site Summary.csv", index=False)
json.dump(out, open(OUT / "Small Analyses.json", "w"), indent=1, default=str)
print(json.dumps(out, indent=1, default=str)[:4000])
print(sdf[sdf.method == "proposed_clipped"].round(3).to_string())
