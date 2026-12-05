"""Regenerate the cell values of manuscript Tables A3 to A6 from the raw revision-stage outputs.

Inputs (Outputs/): Calibration Budget Sweep.csv, Calibration Budget Paired Contrast.csv, Frozen Per Site.csv,
Frozen Policy Audit.csv, All Models Policy Audit.csv and Deflation Attack.csv. Writes Outputs/Tables/Table A3.csv
to Table A6.csv, formatted as printed in the manuscript."""
import numpy as np, pandas as pd
from scipy import stats
from common import OUT

T = OUT / "Tables"; T.mkdir(exist_ok=True)
from decimal import Decimal, ROUND_HALF_UP
def pct(v, d=1):
    """Percentage rounded half up from the exact share (shares are ratios of integer counts)."""
    q = Decimal(repr(round(100 * float(v), 9))).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
    return f"{q}%"

def cp_hi(k, n):
    return 1.0 if k == n else float(stats.beta.ppf(0.975, k + 1, n - k))

# ---------------------------------------------------------------- Table A3
sw = pd.read_csv(OUT / "Calibration Budget Sweep.csv")
sw["miss_rate"] = sw.misses / sw.n_pos.replace(0, np.nan)
sw["fa_rate"] = sw.false_alarms / sw.n_neg.replace(0, np.nan)
sw["exc_miss"] = sw.miss_rate > 0.10
sw["exc_fa"] = sw.fa_rate > 0.05
sw["auto"] = 1 - sw.escalated / sw.n
pr = sw[sw.rep >= 0]
tot = pr.groupby(["eps_c", "method"]).agg(exc_miss=("exc_miss", "mean"), exc_fa=("exc_fa", "mean"), auto=("auto", "mean"))
pc = pd.read_csv(OUT / "Calibration Budget Paired Contrast.csv").set_index(["eps_c", "method", "metric"])
rows = []
for e in (0.5, 1.0, 2.0, 4.0):
    g = lambda m, c: tot.loc[(e, m), c]
    a = pc.loc[(e, "proposed", "auto")]; x = pc.loc[(e, "proposed", "exc")]
    rows.append({"eps_c": f"{e:g}",
                 "miss_exceedance": f"{pct(g('proposed','exc_miss'),2)} / {pct(g('proposed_clipped','exc_miss'),2)} / "
                                    f"{pct(g('uncorrected','exc_miss'),2)} / {pct(g('plugin','exc_miss'))}",
                 "fa_exceedance": f"{pct(g('proposed','exc_fa'))} / {pct(g('uncorrected','exc_fa'))}",
                 "automation": f"{pct(g('proposed','auto'))} / {pct(g('uncorrected','auto'))}",
                 "paired_automation": f"{pct(a.mean_diff)[:-1]} ({pct(a.ci_lo)[:-1]} to {pct(a.ci_hi)[:-1]})".replace("-", "−"),
                 "runs_fewer_more": f"{int(x.runs_lower)} / {int(x.runs_higher)}",
                 "holm_p": float(x.holm_p)})
npv = sw[sw.rep < 0].groupby("method").agg(exc=("exc_miss", "mean"), auto=("auto", "mean"))
pd.DataFrame(rows).to_csv(T / "Table A3.csv", index=False)
pd.DataFrame({"method": npv.index, "exceedance": [pct(v) for v in npv.exc], "automation": [pct(v) for v in npv.auto]}).to_csv(
    T / "Table A3 Non-private References.csv", index=False)

# ---------------------------------------------------------------- Table A4
ps = pd.read_csv(OUT / "Frozen Per Site.csv")
ps = ps[(ps.rule == "conservative") & (ps.method == "proposed_clipped")].copy()
machines = ["M01", "M02", "M03"]
def site(r):
    c = str(r.client)
    if not c.lstrip("-").isdigit():
        return c
    k = int(c)
    if r.design == "simulated":
        return "simulated clients"
    if r.design == "sessions":
        return ["test1", "test2", "test3"][k]
    if r.design == "machine holdout":
        seen = [m for m in machines if m != machines[r.seed % 3]]
        return seen[k]
    return machines[k]
ps["site"] = ps.apply(site, axis=1)
names = {("maintenance", "simulated"): "AI4I, simulated", ("semiconductor", "simulated"): "SECOM, simulated",
         ("iot", "simulated"): "RT-IoT, simulated", ("bosch", "machines"): "Bosch, machines",
         ("bosch", "time holdout"): "Bosch, time holdout", ("bosch", "machine holdout"): "Bosch, machine holdout",
         ("hai", "sessions"): "HAI, sessions"}
rows = []
for (ds, de, st), d in ps.groupby(["dataset", "design", "site"], sort=False):
    k, n = int(d.misses.sum()), int(d.n_pos.sum()); fa, n0 = int(d.false_alarms.sum()), int(d.n_neg.sum())
    r = np.where(d.n_pos > 0, d.misses / d.n_pos.replace(0, np.nan), np.nan)
    rows.append({"task": names[(ds, de)], "site": st, "runs": len(d), "faults": n, "missed": k,
                 "miss_rate": f"{pct(k / n)} ({pct(cp_hi(k, n))})", "fa_rate": f"{pct(fa / n0)} ({pct(cp_hi(fa, n0))})",
                 "escalated": pct(d.escalated.sum() / d.n.sum()), "runs_without_test_faults": int((d.n_pos == 0).sum()),
                 "worst_run_miss": pct(np.nanmax(r)) if np.isfinite(r).any() else "n/a"})
pd.DataFrame(rows).to_csv(T / "Table A4.csv", index=False)

# ---------------------------------------------------------------- Table A5
am = pd.read_csv(OUT / "All Models Policy Audit.csv")
fz = pd.read_csv(OUT / "Frozen Policy Audit.csv")
pf = am[am.rule == "pass_first"]
ov = pf.groupby(["dataset", "design", "method"]).agg(runs_overlap=("overlap", "sum"), runs=("overlap", "size")).reset_index()
ov = ov[ov.runs_overlap > 0]
eff = []
for (ds, de, m), d in fz[fz.method.isin(ov.method.unique())].groupby(["dataset", "design", "method"]):
    if not ((ov.dataset == ds) & (ov.design == de) & (ov.method == m)).any():
        continue
    out = {"dataset": ds, "design": de, "method": m}
    for rule in ("pass_first", "conservative"):
        x = d[d.rule == rule]
        out[f"miss_{rule}"] = x.misses.sum() / x.n_pos.sum()
        out[f"auto_{rule}"] = 1 - x.escalated.sum() / x.n.sum()
    x = d[d.rule == "pass_first"]; out["overlap_records_fedavg"] = x.overlap_records.sum() / x.n.sum()
    eff.append(out)
A5 = ov.merge(pd.DataFrame(eff), on=["dataset", "design", "method"], how="left")
# H2 plug-in exceedances under each rule (all 325 run-model combinations, frozen noise)
h2 = {}
for rule in ("pass_first", "conservative"):
    x = am[(am.rule == rule) & (am.n_pos > 0)]
    x = x.assign(exc=(x.misses / x.n_pos) > 0.10)
    h2[rule] = x[x.method.isin(["proposed", "plugin"])].groupby("method").exc.sum().to_dict()
A5.to_csv(T / "Table A5.csv", index=False)
pd.DataFrame(h2).to_csv(T / "Table A5 H2 Counts.csv")

# ---------------------------------------------------------------- Table A6
da = pd.read_csv(OUT / "Deflation Attack.csv")
g = da.groupby(["eps_c", "dataset", "variant", "defence"]).apply(lambda d: pd.Series({
    "pairs": len(d), "pass_region_certified": (d.bins_low > 0).mean(), "pooled_miss": d.misses.sum() / d.n_pos.sum(),
    "repetitions_above_miss_target": ((d.misses / d.n_pos) > 0.10).mean()}), include_groups=False).reset_index()
g.to_csv(T / "Table A6.csv", index=False)
print("Tables A3 to A6 written to", T)
