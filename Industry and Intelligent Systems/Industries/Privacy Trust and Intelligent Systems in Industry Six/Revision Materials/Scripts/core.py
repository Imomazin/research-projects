"""Shared certification and evaluation functions for the revision-stage PARC analyses."""
import math
import numpy as np
from scipy import stats
from common import L, CONFIG

POL = L.RiskPolicy(**CONFIG["policy"])
EDGES = L.BINARY_EDGES
B = len(EDGES) - 1
DELTA = CONFIG["training"]["delta"]
BINARY_JOBS = [(ds, de) for ds in ["maintenance", "semiconductor", "iot", "bosch", "hai"] for de in CONFIG["designs"][ds]]
METHODS = {"proposed": "proposed", "uncorrected": "ucb_without_noise", "plugin": "plugin",
           "nonprivate_ltt": "nonprivate_ltt", "nonprivate_plugin": "nonprivate_plugin"}

def seeds(ds):
    return list(range(1, 6)) if ds == "iot" else list(range(1, 11))

def fast_pvalue(m, n, alpha, mu_sum):
    """Same quantity as L.binomial_skellam_pvalue, truncating binomial mass below 1e-18."""
    n = int(max(n, 0))
    if n == 0:
        return 1.0
    if mu_sum <= 0:
        return float(stats.binom.cdf(math.floor(m), n, alpha))
    sd = math.sqrt(n * alpha * (1 - alpha))
    lo = max(0, int(n * alpha - 12 * sd - 20)); hi = min(n, int(n * alpha + 12 * sd + 20))
    b = np.arange(lo, hi + 1)
    return float(np.sum(stats.binom.pmf(b, n, alpha) * stats.skellam.cdf(math.floor(m) - b, mu_sum, mu_sum)))

def scan(cum, mu, n_lower, alpha, delta_b, base, clip=False):
    admitted = 0
    for j, m in enumerate(cum):
        if clip:
            m = max(m, 0)
        if base == "plugin":
            ok = n_lower > 0 and m / n_lower <= alpha
        elif base == "ucb_without_noise":
            ok = fast_pvalue(m, n_lower, alpha, 0.0) <= delta_b
        else:
            ok = fast_pvalue(m, n_lower, alpha, (j + 1) * mu) <= delta_b
        if not ok:
            break
        admitted = j + 1
    return admitted

def certify(pos, neg, mu, method, clip=False, alpha_miss=None, alpha_fa=None):
    mu_eff, base = L.resolve_method(METHODS[method], mu)
    a_m = POL.alpha_miss if alpha_miss is None else alpha_miss
    a_f = POL.alpha_false_alarm if alpha_fa is None else alpha_fa
    n1 = L.sample_size_bound(pos.sum(), B, mu_eff, POL.delta_count, base)
    n0 = L.sample_size_bound(neg.sum(), B, mu_eff, POL.delta_count, base)
    lo = scan(np.cumsum(pos), mu_eff, n1, a_m, POL.delta_test, base, clip)
    hi = scan(np.cumsum(neg[::-1]), mu_eff, n0, a_f, POL.delta_test, base, clip)
    return {"t_low": float(EDGES[lo]) if lo > 0 else -np.inf,
            "t_high": float(EDGES[B - hi]) if hi > 0 else np.inf,
            "bins_low": lo, "bins_high": hi, "n1_lower": n1, "n0_lower": n0}

def decide(p, t_low, t_high, rule):
    pass_region, alarm_region = p < t_low, p >= t_high
    if rule == "pass_first":       # rule implemented in the frozen code
        ap, aa = pass_region, alarm_region & ~pass_region
    elif rule == "conservative":   # revision rule: automate only outside the overlap
        ap, aa = pass_region & ~alarm_region, alarm_region & ~pass_region
    else:
        raise ValueError(rule)
    return ap, aa

def counts(p, y, t_low, t_high, rule):
    ap, aa = decide(p, t_low, t_high, rule)
    pos, neg = y == 1, y == 0
    esc = ~ap & ~aa
    return {"n": int(len(y)), "n_pos": int(pos.sum()), "n_neg": int(neg.sum()),
            "misses": int((ap & pos).sum()), "false_alarms": int((aa & neg).sum()),
            "escalated": int(esc.sum()), "auto_pass": int(ap.sum()), "auto_alarm": int(aa.sum()),
            "overlap_records": int(((p < t_low) & (p >= t_high)).sum())}

def exact_hist(obj):
    pos = [L.histogram(s[y == 1], EDGES) for s, y in zip(obj["cal_scores"], obj["cal_labels"])]
    neg = [L.histogram(s[y == 0], EDGES) for s, y in zip(obj["cal_scores"], obj["cal_labels"])]
    return pos, neg

def noisy(hists, mu, rng):
    K = len(hists)
    return np.sum([h + L.skellam_noise(mu / K, len(h), rng) for h in hists], axis=0)

def cp(k, n, conf=0.95):
    if n == 0:
        return (float("nan"), float("nan"))
    a = 1 - conf
    lo = 0.0 if k == 0 else stats.beta.ppf(a / 2, k, n - k + 1)
    hi = 1.0 if k == n else stats.beta.ppf(1 - a / 2, k + 1, n - k)
    return (float(lo), float(hi))
