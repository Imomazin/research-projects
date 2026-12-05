"""All 325 run-model combinations: reproduce frozen policies, count overlaps, recompute H2 under revised rules."""
import numpy as np, pandas as pd, time
from common import L, CONFIG, saved, fedavg_scores, dp_scores, OUT
from core import POL, BINARY_JOBS, seeds, certify, counts

rows = []
t0 = time.time()
for ds, de in BINARY_JOBS:
    for s in seeds(ds):
        sv_all = saved(ds, de, s)["risk_control"]
        for model in ["fedavg", 1, 2, 4, 8]:
            if model == "fedavg":
                obj, eps_c, key = fedavg_scores(ds, de, s), 4.0, "fedavg"
            else:
                obj, eps_c, key = dp_scores(ds, de, s, model), float(model), f"dp eps {model:g}"
            mu = L.calibrate_skellam_mu(eps_c, CONFIG["training"]["delta"])
            rng = np.random.default_rng(s + 7)
            pols = {}
            for method in CONFIG["policy_methods"]:
                if method == "default":
                    continue
                pols[method] = L.binary_policy(obj["cal_scores"], obj["cal_labels"], mu, POL, method, rng, None)
                a = sv_all[key][method]["policy"]
                if (a["bins_low"], a["bins_high"]) != (pols[method]["bins_low"], pols[method]["bins_high"]):
                    print("POLICY MISMATCH", ds, de, s, key, method)
            fp = pols["proposed"]
            cl = certify(np.array(fp["noisy_pos"]), np.array(fp["noisy_neg"]), mu, "proposed", clip=True)
            pols["proposed_clipped"] = cl
            pols["default"] = {"t_low": 0.5, "t_high": 0.5}
            n1 = int(sum(int(y.sum()) for y in obj["cal_labels"]))
            for m, pol in pols.items():
                for rule in ("pass_first", "conservative"):
                    c = counts(obj["test_scores"], obj["test_labels"], pol["t_low"], pol["t_high"], rule)
                    rows.append({"dataset": ds, "design": de, "seed": s, "model": key, "eps_c": eps_c,
                                 "method": m, "rule": rule, "t_low": pol["t_low"], "t_high": pol["t_high"],
                                 "overlap": bool(pol["t_low"] > pol["t_high"]), "n1_cal": n1,
                                 "bins_low": pol.get("bins_low"), **c})
    print(ds, de, f"{time.time()-t0:.0f}s", flush=True)
pd.DataFrame(rows).to_csv(OUT / "All Models Policy Audit.csv", index=False)
