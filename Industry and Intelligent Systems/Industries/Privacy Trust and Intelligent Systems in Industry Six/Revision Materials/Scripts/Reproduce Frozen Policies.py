"""Check that retraining FedAvg reproduces the archived epsilon_C = 4 policies bit for bit."""
import sys, json, time
import numpy as np
from common import L, R, CONFIG, saved, fedavg_scores

def frozen_policy_block(obj, seed, mu):
    pol = L.RiskPolicy(**CONFIG["policy"])
    rng = np.random.default_rng(seed + 7)
    out = {}
    for method in CONFIG["policy_methods"]:
        if method == "default":
            continue
        out[method] = L.binary_policy(obj["cal_scores"], obj["cal_labels"], mu, pol, method, rng, None)
    return out

jobs = [(ds, de) for ds in ["maintenance", "semiconductor", "iot", "bosch", "hai"] for de in CONFIG["designs"][ds]]
mu4 = L.calibrate_skellam_mu(4.0, CONFIG["training"]["delta"])
print("mu at eps_C=4:", mu4)
for ds, de in jobs:
    seeds = range(1, 6) if ds == "iot" else range(1, 11)
    ok = tot = 0
    t = time.time()
    for s in seeds:
        obj = fedavg_scores(ds, de, s)
        pb = frozen_policy_block(obj, s, mu4)
        sv = saved(ds, de, s)["risk_control"]["fedavg"]
        for m, p in pb.items():
            a = sv[m]["policy"]
            tot += 1
            same = (a["bins_low"] == p["bins_low"] and a["bins_high"] == p["bins_high"]
                    and a["n1_lower"] == p["n1_lower"] and a["n0_lower"] == p["n0_lower"])
            ok += same
            if not same:
                print("  MISMATCH", ds, de, s, m, a, {k: p[k] for k in a})
    print(f"{ds} {de}: {ok}/{tot} policies reproduced, features {obj['features']}, params {obj['parameter_count']}, {time.time()-t:.0f}s", flush=True)
