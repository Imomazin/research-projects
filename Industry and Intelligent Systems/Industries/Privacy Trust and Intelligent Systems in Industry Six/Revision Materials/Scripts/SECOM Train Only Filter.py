"""SC1 revision-stage rerun: SECOM with the >50% missingness filter estimated on training rows only.

Roles, clients, models, seeds and policies are otherwise identical to the frozen runs."""
import numpy as np, pandas as pd
from sklearn.metrics import average_precision_score
from common import L, R, CONFIG, saved, OUT
from core import POL, counts

task = L.load_task("semiconductor"); hp = R.tuned().get("semiconductor", {})
X = task.X.to_numpy(float)
rows = []
for s in range(1, 11):
    prep = L.prepare(task, s, "simulated", clients=CONFIG["clients"], alpha=CONFIG["dirichlet_alpha"])
    tr = np.sort(np.concatenate([c["rows"]["train"] for c in prep.clients]))
    keep = np.isnan(X[tr]).mean(axis=0) <= 0.5
    sc = L.fit_scaler(X[tr][:, keep], task.signed_log)
    Z = L.apply_scaler(X[:, keep], sc)
    clients = []
    for c in prep.clients:
        rr = c["rows"]
        clients.append({**c, "Xtr": Z[rr["train"]], "Xcal": Z[rr["cal"]], "Xte": Z[rr["test"]]})
    te = np.concatenate([c["rows"]["test"] for c in prep.clients])
    Xte = Z[te]; yte = np.concatenate([c["yte"] for c in prep.clients])
    # frozen test ordering is by row index; reorder to match
    order = np.argsort(te); Xte, yte = Xte[order], yte[order]
    d = Z.shape[1]
    sv = saved("semiconductor", "simulated", s)
    for name in ["fedavg", 1, 2, 4, 8]:
        if name == "fedavg":
            model, _ = L.federated_train(clients, R.make_cfg(task, "fedavg", hp), d, 1, s); eps_c = 4.0; key = "fedavg"
        else:
            model, _ = L.federated_train(clients, R.make_cfg(task, "dp", hp, target_epsilon=float(name), secure=True), d, 1, s)
            eps_c = float(name); key = f"dp eps {name}"
        mu = L.calibrate_skellam_mu(eps_c, CONFIG["training"]["delta"])
        rng = np.random.default_rng(s + 7)
        cal = [L.scores(model, c["Xcal"], "binary") for c in clients]; caly = [c["ycal"] for c in clients]
        pt = L.scores(model, Xte, "binary")
        for method in CONFIG["policy_methods"]:
            if method == "default":
                continue
            pol = L.binary_policy(cal, caly, mu, POL, method, rng, None)
            if method == "proposed":
                c_ = counts(pt, yte, pol["t_low"], pol["t_high"], "pass_first")
                rows.append({"seed": s, "model": key, "features": d, "pr_auc_trainonly": average_precision_score(yte, pt),
                             "pr_auc_frozen": sv["metrics"][key]["test"]["pr_auc"],
                             "bins_low": pol["bins_low"], "bins_low_frozen": sv["risk_control"][key]["proposed"]["policy"]["bins_low"],
                             "bins_high": pol["bins_high"], "bins_high_frozen": sv["risk_control"][key]["proposed"]["policy"]["bins_high"],
                             "miss": c_["misses"] / max(c_["n_pos"], 1), "escal": c_["escalated"] / c_["n"],
                             "escal_frozen": sv["risk_control"][key]["proposed"]["test"]["escalation_rate"]})
    print(s, d, flush=True)
df = pd.DataFrame(rows); df.to_csv(OUT / "SECOM Train-only Filter.csv", index=False)
print(df.groupby("model")[["features", "pr_auc_trainonly", "pr_auc_frozen", "escal", "escal_frozen", "miss"]].mean().round(4))
print("policy bins identical:", int(((df.bins_low == df.bins_low_frozen) & (df.bins_high == df.bins_high_frozen)).sum()), "of", len(df))
