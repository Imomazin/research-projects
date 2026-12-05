"""R2-C2 revision-stage checks of the frozen pairwise-mask secure aggregation (no code changes)."""
import json
import numpy as np
from common import L, OUT

rng = np.random.default_rng(5)
res = {}
# 1 mask cancellation on signed integer histograms (calibration channel)
ok = 0
for t in range(200):
    K = int(rng.integers(2, 9)); n = int(rng.integers(1, 60))
    vecs = [rng.integers(-1000, 5000, n) for _ in range(K)]
    sa = L.SecureAggregator(K, f"t{t}".encode())
    ok += int(np.array_equal(sa.sum_integers(vecs, counter=t), np.sum(vecs, axis=0)))
res["integer_sum_exact_trials"] = [ok, 200]
# 2 masked inputs reveal nothing obvious: masked vector differs from plain input and looks uniform
sa = L.SecureAggregator(3, b"u"); v = np.zeros(10000, dtype=np.int64)
m = sa.masked_input(0, (v % sa.MOD).astype(np.uint32), 0).astype(np.float64)
res["masked_zero_vector_mean_over_2^32"] = float(m.mean() / 2 ** 32)
# 3 fixed-point parameter mean: quantisation error versus clear weighted mean
errs = []
for t in range(50):
    K = int(rng.integers(2, 6)); shapes = [(7, 5), (5,)]
    params = [[rng.normal(0, 1, s).astype(np.float32) for s in shapes] for _ in range(K)]
    w = rng.integers(50, 500, K)
    sa = L.SecureAggregator(K, f"p{t}".encode())
    sec = sa.mean_parameters(params, counter=t, weights=w)
    clear = L.aggregate(params, "mean", w)
    errs.append(max(float(np.max(np.abs(a - b))) for a, b in zip(sec, clear)))
res["weighted_mean_max_abs_error"] = max(errs); res["quantisation_bound_K_over_2^21"] = 5 / 2 ** 21
# 4 modular overflow: signed sums beyond +-2^31 wrap
sa = L.SecureAggregator(2, b"o")
big = [np.array([2 ** 30 + 5]), np.array([2 ** 30 + 5])]
res["overflow_sum_returned"] = int(sa.sum_integers(big)[0]); res["overflow_sum_true"] = int(2 ** 31 + 10)
# parameter clipping at +-1000 before encoding: values beyond are silently clipped
sa = L.SecureAggregator(2, b"c")
outp = sa.mean_parameters([[np.array([5000.0], np.float32)], [np.array([0.0], np.float32)]], counter=0)
res["parameter_5000_and_0_mean_returned"] = float(outp[0][0])
# 5 dropout after masking: the sum of the survivors is not recoverable
sa = L.SecureAggregator(4, b"d"); vecs = [rng.integers(0, 50, 26) for _ in range(4)]
masked = [sa.masked_input(i, (np.asarray(v) % sa.MOD).astype(np.uint32), 0) for i, v in enumerate(vecs)]
surv = np.zeros(26, dtype=np.uint64)
for mk in masked[:3]:
    surv = (surv + mk.astype(np.uint64)) % sa.MOD
res["dropout_survivor_sum_equals_clear"] = bool(np.array_equal(surv.astype(np.int64), np.sum(vecs[:3], axis=0)))
# 6 malformed counts are accepted: negative and inflated entries pass through unchanged
sa = L.SecureAggregator(3, b"m"); honest = [rng.integers(0, 20, 26) for _ in range(2)]
bad = np.zeros(26, dtype=np.int64); bad[0] = -15; bad[-1] = 10 ** 6
total = sa.sum_integers(honest + [bad])
res["malformed_counts_detected"] = False
res["malformed_sum_equals_clear_sum"] = bool(np.array_equal(total, np.sum(honest + [bad], axis=0)))
json.dump(res, open(OUT / "Secure Aggregation Checks.json", "w"), indent=1)
print(json.dumps(res, indent=1))
