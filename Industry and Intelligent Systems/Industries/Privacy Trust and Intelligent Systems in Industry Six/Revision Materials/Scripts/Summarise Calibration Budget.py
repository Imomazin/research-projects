import numpy as np, pandas as pd, json
from scipy import stats
from common import OUT
df = pd.read_csv(OUT / "Calibration Budget Sweep.csv")
df["miss_rate"] = df.misses / df.n_pos.replace(0, np.nan)
df["fa_rate"] = df.false_alarms / df.n_neg.replace(0, np.nan)
df["auto"] = 1 - df.escalated / df.n
df["exc_miss"] = df.miss_rate > 0.10
df["exc_fa"] = df.fa_rate > 0.05
df["pass_admit"] = df.bins_low > 0
pr = df[df.rep >= 0]
summ = pr.groupby(["eps_c", "dataset", "design", "method"]).agg(
    reps=("rep", "size"), pass_admit=("pass_admit", "mean"), exc_miss=("exc_miss", "mean"), exc_fa=("exc_fa", "mean"),
    auto=("auto", "mean"), miss_pooled=("misses", "sum"), npos=("n_pos", "sum"), overlap=("overlap_records", "sum")).reset_index()
summ["miss_pooled"] = summ.miss_pooled / summ.npos
summ.to_csv(OUT / "Calibration Budget Summary by Design.csv", index=False)
tot = pr.groupby(["eps_c", "method"]).agg(pass_admit=("pass_admit", "mean"), exc_miss=("exc_miss", "mean"), exc_fa=("exc_fa", "mean"),
    auto=("auto", "mean"), n=("rep", "size")).reset_index()
print(tot.round(4).to_string())
# paired primary contrast per run: PARC (as specified) and clipped PARC versus uncorrected
res = []
for e in sorted(pr.eps_c.unique()):
    sub = pr[pr.eps_c == e]
    run = sub.groupby(["dataset", "design", "seed", "method"]).agg(exc=("exc_miss", "mean"), excfa=("exc_fa", "mean"), auto=("auto", "mean"),
        admit=("pass_admit", "mean")).unstack("method")
    for m in ("proposed", "proposed_clipped"):
        for metric in ("exc", "excfa", "auto", "admit"):
            dlt = (run[metric][m] - run[metric]["uncorrected"]).to_numpy()
            rng = np.random.default_rng(3)
            boots = [rng.choice(dlt, len(dlt)).mean() for _ in range(10000)]
            nz = dlt[dlt != 0]
            pos, neg = int((nz > 0).sum()), int((nz < 0).sum())
            p_sign = float(stats.binomtest(min(pos, neg), pos + neg, 0.5).pvalue) if pos + neg else 1.0
            res.append({"eps_c": e, "method": m, "metric": metric, "runs": len(dlt), "mean_diff": dlt.mean(),
                        "ci_lo": np.percentile(boots, 2.5), "ci_hi": np.percentile(boots, 97.5),
                        "runs_higher": pos, "runs_lower": neg, "sign_p": p_sign})
r = pd.DataFrame(res)
# Holm across the four budgets for each method-metric family
r["holm_p"] = np.nan
for (m, met), g in r.groupby(["method", "metric"]):
    order = g.sign_p.sort_values().index; k = len(order); prev = 0
    for i, ix in enumerate(order):
        val = min(1.0, max(prev, (k - i) * r.loc[ix, "sign_p"])); r.loc[ix, "holm_p"] = val; prev = val
r.to_csv(OUT / "Calibration Budget Paired Contrast.csv", index=False)
print(r.round(4).to_string())
# nonprivate reference
npv = df[df.rep < 0].groupby("method").agg(exc=("exc_miss", "mean"), auto=("auto", "mean"), admit=("pass_admit", "mean"))
print(npv.round(4))
fr = pd.read_csv(OUT / "Calibration Budget Frontier.csv")
fr["over"] = (fr.misses / fr.n_pos.replace(0, np.nan)) > fr.alpha_miss
def frontier(keys, runs=False):
    g = fr.groupby(keys).agg(auto=("auto_pass", "sum"), n=("n", "sum"), misses=("misses", "sum"),
                             npos=("n_pos", "sum"), exc=("over", "mean"), runs=("n", "size")).reset_index()
    g.insert(len(keys), "auto_pass", g.pop("auto") / g.n)
    g["miss"] = g.misses / g.npos
    return g if runs else g.drop(columns="runs")
f = frontier(["eps_c", "method", "alpha_miss"])
f.to_csv(OUT / "Calibration Budget Frontier Summary.csv", index=False)
frontier(["dataset", "eps_c", "method", "alpha_miss"], runs=True).to_csv(OUT / "Calibration Budget Frontier by Dataset.csv", index=False)
print(f.round(4).to_string())
