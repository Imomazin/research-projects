"""Audit of the frozen epsilon_C = 4 FedAvg policies: seed-3 exceptions, overlaps, per-site rates, clipping.

The frozen noise draws are regenerated exactly (rng seed + 7, method order of the frozen run)."""
import json, math
import numpy as np, pandas as pd
from common import L, CONFIG, saved, fedavg_scores, OUT
from core import (POL, EDGES, B, BINARY_JOBS, seeds, certify, counts, exact_hist, cp, scan, fast_pvalue)

mu4 = L.calibrate_skellam_mu(4.0, CONFIG["training"]["delta"])
rows, site_rows, diag = [], [], []
for ds, de in BINARY_JOBS:
    for s in seeds(ds):
        obj = fedavg_scores(ds, de, s)
        rng = np.random.default_rng(s + 7)
        frozen = {}
        for method in CONFIG["policy_methods"]:
            if method == "default":
                continue
            frozen[method] = L.binary_policy(obj["cal_scores"], obj["cal_labels"], mu4, POL, method, rng, None)
        n1_true = int(sum(int(y.sum()) for y in obj["cal_labels"]))
        n0_true = int(sum(int((y == 0).sum()) for y in obj["cal_labels"]))
        sv = saved(ds, de, s)["risk_control"]["fedavg"]
        p, y, tc = obj["test_scores"], obj["test_labels"], obj["test_client"]
        policies = {m: (f["t_low"], f["t_high"]) for m, f in frozen.items()}
        policies["default"] = (0.5, 0.5)
        # clipped PARC on the identical frozen noisy histograms of the proposed method
        fp = frozen["proposed"]
        pos, neg = np.array(fp["noisy_pos"]), np.array(fp["noisy_neg"])
        cl = certify(pos, neg, mu4, "proposed", clip=True)
        policies["proposed_clipped"] = (cl["t_low"], cl["t_high"])
        for m, (tl, th) in policies.items():
            for rule in ("pass_first", "conservative"):
                c = counts(p, y, tl, th, rule)
                rows.append({"dataset": ds, "design": de, "seed": s, "method": m, "rule": rule,
                             "t_low": tl, "t_high": th, "overlap": bool(tl > th),
                             "n1_cal": n1_true, "n0_cal": n0_true, **c})
                if rule == "pass_first" and m in sv:
                    a = sv[m]["test"]
                    mr = c["misses"] / c["n_pos"] if c["n_pos"] else float("nan")
                    if not (math.isclose(a["miss_rate"], mr, abs_tol=1e-12) or (math.isnan(mr))):
                        print("TEST MISMATCH", ds, de, s, m, a["miss_rate"], mr)
                # per-site (test records of each federation client)
                for k in np.unique(tc):
                    ck = counts(p[tc == k], y[tc == k], tl, th, rule)
                    site_rows.append({"dataset": ds, "design": de, "seed": s, "method": m, "rule": rule,
                                      "client": int(k), **ck})
                for label, (pe, ye) in obj["extra"].items():
                    ce = counts(pe, ye, tl, th, rule)
                    site_rows.append({"dataset": ds, "design": de, "seed": s, "method": m, "rule": rule,
                                      "client": label, **ce})
        # bin-1 diagnostics of the proposed scan
        m1 = int(pos[0]); n1l = fp["n1_lower"]
        pv1 = L.binomial_skellam_pvalue(m1, n1l, POL.alpha_miss, mu4)
        exact_pos = np.sum(exact_hist(obj)[0], axis=0)
        diag.append({"dataset": ds, "design": de, "seed": s, "n1_cal_true": n1_true, "noisy_total_pos": int(pos.sum()),
                     "n1_lower": n1l, "noisy_bin1": m1, "exact_bin1": int(exact_pos[0]), "p_value_bin1": pv1,
                     "bins_low": fp["bins_low"], "t_low": fp["t_low"], "bins_low_clipped": cl["bins_low"],
                     "clipped_p_value_bin1": L.binomial_skellam_pvalue(max(m1, 0), n1l, POL.alpha_miss, mu4),
                     "ltt_bins_low": frozen["nonprivate_ltt"]["bins_low"]})
pd.DataFrame(rows).to_csv(OUT / "Frozen Policy Audit.csv", index=False)
pd.DataFrame(site_rows).to_csv(OUT / "Frozen Per Site.csv", index=False)
d = pd.DataFrame(diag); d.to_csv(OUT / "Bin One Diagnostics.csv", index=False)
print(d[d.bins_low > 0].query("n1_cal_true < 31").to_string())
print("\nruns where proposed admitted a pass region:", int((d.bins_low > 0).sum()), "of", len(d))
