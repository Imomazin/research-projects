"""GC3 / R2-C2 revision-stage attack: one client deflates low-score fault counts in its calibration histogram.

Attacker capabilities: controls client 0's submitted positive histogram only (not the model, other clients,
the server or the noise of others). Bounded variant: valid non-negative counts with the client's true total
(its faults are moved to the top score bin). Unbounded variant: d faults are removed from the lowest bin
(negative counts allowed) and added to the top bin, keeping the submitted total. Honest clients add
Skellam(mu/K) noise; the attacker adds its noise share too. Defence compared: none versus clipping the
cumulative counts at zero before testing. Frozen FedAvg scores; 200 noise repetitions per run."""
import zlib
import numpy as np, pandas as pd
from common import L, CONFIG, fedavg_scores, OUT
from core import seeds, certify, counts, exact_hist, noisy, B

R = 200
JOBS = [("maintenance", "simulated"), ("hai", "sessions"), ("bosch", "machines"), ("semiconductor", "simulated")]
rows = []
for eps in (4.0, 1.0):
    mu = L.calibrate_skellam_mu(eps, CONFIG["training"]["delta"])
    for ds, de in JOBS:
        for s in seeds(ds):
            obj = fedavg_scores(ds, de, s)
            hp, hn = exact_hist(obj)
            p, y = obj["test_scores"], obj["test_labels"]
            own = hp[0].copy()
            variants = {"honest": own}
            for f in (0.5, 1.0):
                v = own.copy(); k = int(round(f * own.sum())); moved = 0
                for j in range(B):                      # move the lowest-scoring k faults to the top bin
                    take = min(v[j], k - moved); v[j] -= take; moved += take
                    if moved >= k: break
                v[-1] += moved
                variants[f"bounded move {f:g}"] = v
            for d in (2, 5, 10, 20):
                v = own.copy(); v[0] -= d; v[-1] += d
                variants[f"unbounded deflate {d}"] = v
            for name, sub in variants.items():
                for r in range(R):
                    rng = np.random.default_rng([77, zlib.crc32(f"{ds}|{de}".encode()), s, int(eps * 10), r])
                    pos = noisy([sub] + hp[1:], mu, rng); neg = noisy(hn, mu, rng)
                    for clip in (False, True):
                        pol = certify(pos, neg, mu, "proposed", clip=clip)
                        c = counts(p, y, pol["t_low"], pol["t_high"], "conservative")
                        rows.append({"eps_c": eps, "dataset": ds, "design": de, "seed": s, "variant": name,
                                     "attacker_true_faults": int(own.sum()), "rep": r,
                                     "defence": "clip at zero" if clip else "none", "bins_low": pol["bins_low"],
                                     **c})
        print(eps, ds, flush=True)
df = pd.DataFrame(rows)
df.to_csv(OUT / "Deflation Attack.csv", index=False)
g = df.groupby(["eps_c", "dataset", "variant", "defence"]).apply(lambda d: pd.Series({
    "pass_admitted": (d.bins_low > 0).mean(), "miss_pooled": d.misses.sum() / d.n_pos.sum(),
    "share_miss_over_10": ((d.misses / d.n_pos) > 0.10).mean(), "auto_pass": d.auto_pass.sum() / d.n.sum()}),
    include_groups=False)
g.to_csv(OUT / "Deflation Attack Summary.csv")
print(g.round(3).to_string())
