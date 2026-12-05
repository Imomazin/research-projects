"""End-to-end privacy accounting check on AI4I (revision stage).

Every data-dependent step that the frozen pipeline left outside the accounting is replaced by a data-independent
choice fixed before running: preprocessing constants chosen from physical units, no column filter, no class
weighting and DP hyperparameters fixed without tuning. The released outputs (model and noisy calibration
histograms) are then covered by DP-SGD (eps_T = 4) and the Skellam release (eps_C = 4) under parallel composition."""
import dataclasses, json, sys
import numpy as np, pandas as pd
from sklearn.metrics import average_precision_score
from common import L, R, CONFIG, OUT
from core import POL, certify, counts

FIXED = {"Air temperature [K]": (300.0, 10.0), "Process temperature [K]": (300.0, 10.0),
         "Rotational speed [rpm]": (1500.0, 500.0), "Torque [Nm]": (40.0, 20.0), "Tool wear [min]": (100.0, 100.0)}
HP = {"lr": 0.3, "batch": 256, "momentum": 0.5, "pos_weight": 1.0}
task = L.load_task("maintenance")
cols = list(task.X.columns)
Xraw = task.X.to_numpy(float)
Z = np.empty_like(Xraw, dtype=np.float32)
for j, c in enumerate(cols):
    m, s = FIXED.get(c, (0.0, 1.0)); Z[:, j] = (Xraw[:, j] - m) / s
mu4 = L.calibrate_skellam_mu(4.0, CONFIG["training"]["delta"])
rows = []
for seed in range(1, 11):
    prep = L.prepare(task, seed, "simulated", clients=CONFIG["clients"], alpha=CONFIG["dirichlet_alpha"])
    yall = task.y.astype(int)
    cl = []
    for c in prep.clients:
        r = c["rows"]
        cl.append({**c, "Xtr": Z[r["train"]], "Xcal": Z[r["cal"]], "Xte": Z[r["test"]]})
    te = np.concatenate([c["rows"]["test"] for c in prep.clients])
    p2 = dataclasses.replace(prep, clients=cl, Xte=Z[te], yte=yall[te])
    cfg = R.make_cfg(task, "dp", {}, target_epsilon=4.0, secure=True)
    for k, v in HP.items():
        setattr(cfg, k, v)
    model, log = L.federated_train(p2.clients, cfg, Z.shape[1], 1, seed)
    eps_t = log["privacy"]["epsilon_max"] if "privacy" in log else log.get("epsilon_max")
    pr = lambda X: R.predict(model, X, "binary")
    cal_out = [pr(c["Xcal"]) for c in p2.clients]; cal_y = [c["ycal"] for c in p2.clients]
    p, y = pr(p2.Xte), p2.yte
    rng = np.random.default_rng(seed + 7)
    out = {"seed": seed, "eps_training": eps_t, "eps_calibration": 4.0, "pr_auc": float(average_precision_score(y, p)),
           "n_cal_faults": int(sum(int(v.sum()) for v in cal_y))}
    for method in ("nonprivate_ltt", "proposed"):
        pol = L.binary_policy(cal_out, cal_y, mu4 if method == "proposed" else 0.0, POL, method, rng, None)
        polc = {"t_low": pol["t_low"], "t_high": pol["t_high"]}
        if method == "proposed":
            c2 = certify(np.array(pol["noisy_pos"]), np.array(pol["noisy_neg"]), mu4, "proposed", clip=True)
            polc = {"t_low": c2["t_low"], "t_high": c2["t_high"]}
        cc = counts(p, y, polc["t_low"], polc["t_high"], "conservative")
        tag = "parc_clipped" if method == "proposed" else "ltt"
        out.update({f"{tag}_miss": cc["misses"] / cc["n_pos"], f"{tag}_fa": cc["false_alarms"] / cc["n_neg"],
                    f"{tag}_escalation": cc["escalated"] / cc["n"], f"{tag}_misses": cc["misses"], f"{tag}_npos": cc["n_pos"]})
    rows.append(out); print(out, flush=True)
D = pd.DataFrame(rows); D.to_csv(OUT / "End to End Privacy AI4I.csv", index=False)
print(D.describe().round(4).to_string())
