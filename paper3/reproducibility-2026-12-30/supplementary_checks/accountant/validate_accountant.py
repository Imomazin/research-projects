"""Recalculate epsilon at the recorded Renyi order for the 1,800 archived D1 to D3 runs.
Integer orders use the exact sum. Order 2.5 uses 128-node Gauss-Hermite quadrature. Needs numpy, scipy and pandas."""
import pathlib, numpy as np, pandas as pd
from scipy.special import gammaln, logsumexp
X, W = np.polynomial.hermite.hermgauss(128)
def log_a(q, s, a):
    if float(a).is_integer():
        a = int(a); k = np.arange(a + 1)
        return logsumexp(gammaln(a + 1) - gammaln(k + 1) - gammaln(a - k + 1) + k * np.log(q) + (a - k) * np.log1p(-q) + k * (k - 1) / (2 * s * s))
    z = np.sqrt(2) * s * X
    return logsumexp(a * np.logaddexp(np.log1p(-q), np.log(q) + (2 * z - 1) / (2 * s * s)) + np.log(W)) - .5 * np.log(np.pi)
def eps(q, s, a, steps=400, delta=1e-5):
    return steps * log_a(q, s, a) / (a - 1) - (np.log(delta) + np.log(a)) / (a - 1) + np.log((a - 1) / a)
d = pd.read_csv(pathlib.Path(__file__).with_name("accountant_validation.csv"))
e = np.array([eps(*r) for r in d[["q_smallest_client", "sigma", "recorded_order"]].itertuples(index=False)])
m = np.abs(e - d.archived_epsilon); f = d.recorded_order % 1 != 0
print(len(d), "runs;", int((~f).sum()), "integer orders, largest difference", m[~f].max(), ";", int(f.sum()), "fractional orders, largest difference", m[f].max())
assert m.max() < 1e-10
