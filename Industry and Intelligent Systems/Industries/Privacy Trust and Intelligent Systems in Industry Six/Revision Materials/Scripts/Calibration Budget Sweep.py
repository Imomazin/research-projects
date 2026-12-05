"""GC2 revision-stage analysis: PARC versus the uncorrected binomial rule on identical noisy histograms.

Frozen non-private FedAvg scores and partitions; calibration budgets 0.5, 1, 2 and 4; R independent,
reproducibly seeded noise repetitions per run; conservative overlap rule for every method."""
import sys, time, zlib
import numpy as np, pandas as pd
from common import L, CONFIG, fedavg_scores, OUT
from core import BINARY_JOBS, seeds, certify, counts, exact_hist, noisy, POL

R = int(sys.argv[1]) if len(sys.argv) > 1 else 100
ALPHAS = [0.02, 0.05, 0.10, 0.15, 0.20]
EPS = [0.5, 1.0, 2.0, 4.0]
only = sys.argv[2:] if len(sys.argv) > 2 else None
mus = {e: L.calibrate_skellam_mu(e, CONFIG["training"]["delta"]) for e in EPS}
rows, front = [], []
t0 = time.time()
for ds, de in BINARY_JOBS:
    if only and ds not in only:
        continue
    for s in seeds(ds):
        obj = fedavg_scores(ds, de, s)
        hp, hn = exact_hist(obj)
        p, y = obj["test_scores"], obj["test_labels"]
        n1 = int(sum(int(v.sum()) for v in obj["cal_labels"]))
        P, N = np.sum(hp, axis=0), np.sum(hn, axis=0)
        for m in ("nonprivate_ltt", "nonprivate_plugin"):
            pol = certify(P, N, 0.0, m)
            rows.append({"dataset": ds, "design": de, "seed": s, "eps_c": np.nan, "rep": -1, "method": m,
                         "n1_cal": n1, **pol, **counts(p, y, pol["t_low"], pol["t_high"], "conservative")})
        for e in EPS:
            mu = mus[e]
            for r in range(R):
                rng = np.random.default_rng([2026, zlib.crc32(f"{ds}|{de}".encode()), s, int(e * 100), r])
                pos, neg = noisy(hp, mu, rng), noisy(hn, mu, rng)
                for m, clip in (("proposed", False), ("proposed_clipped", True), ("uncorrected", False), ("plugin", False)):
                    pol = certify(pos, neg, mu, m.replace("_clipped", ""), clip=clip)
                    rows.append({"dataset": ds, "design": de, "seed": s, "eps_c": e, "rep": r, "method": m,
                                 "n1_cal": n1, **pol, **counts(p, y, pol["t_low"], pol["t_high"], "conservative")})
                if r < max(1, R // 4):   # frontier on a quarter of the repetitions
                    for a in ALPHAS:
                        for m, clip in (("proposed_clipped", True), ("uncorrected", False)):
                            pol = certify(pos, neg, mu, m.replace("_clipped", ""), clip=clip, alpha_miss=a)
                            c = counts(p, y, pol["t_low"], pol["t_high"], "conservative")
                            front.append({"dataset": ds, "design": de, "seed": s, "eps_c": e, "rep": r, "method": m,
                                          "alpha_miss": a, "auto_pass": c["auto_pass"], "misses": c["misses"],
                                          "n_pos": c["n_pos"], "n": c["n"]})
        print(ds, de, s, f"{time.time()-t0:.0f}s", flush=True)
tag = "-".join(only) if only else "all"
pd.DataFrame(rows).to_csv(OUT / ("Calibration Budget Sweep.csv" if tag == "all" else f"Calibration Budget Sweep {tag}.csv"), index=False)
pd.DataFrame(front).to_csv(OUT / ("Calibration Budget Frontier.csv" if tag == "all" else f"Calibration Budget Frontier {tag}.csv"), index=False)
