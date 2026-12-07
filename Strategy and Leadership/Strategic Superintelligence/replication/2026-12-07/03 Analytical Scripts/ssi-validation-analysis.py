"""Strategic Superintelligence: validation analyses requested in the final revision.

Usage
    python ssi-validation-analysis.py "<path to Strategic Superintelligence/datasets>" "<output folder>"

Run after ssi-final-analysis.py, ssi-mechanisms.py and ssi-revision-analysis.py (reads their outputs).
Adds
  A. robustness of the dispersion of capital expenditure intensity in the balanced panel;
  B. the scale of the disclosure coefficient (pooled, within-firm and two-way residual SD);
  C. prospective minimum detectable effects (replacing the retrospective power figure);
  D. a publication-aligned timing specification;
  E. further Scoreboard checks (non-overlapping windows, influential observations,
     identifier gaps, euro-area firms).
Seed 20261207 throughout.
"""
from __future__ import annotations

import glob
import json
import pathlib
import sys

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import optimize, stats

D = pathlib.Path(sys.argv[1])
OUT = pathlib.Path(sys.argv[2])
SEED = 20261207
H: dict[str, object] = {}
HYPER = {"MSFT", "GOOGL", "META", "AMZN", "ORCL"}
GROUPS = {"Cloud and platform": ["AMZN", "GOOGL", "META", "MSFT", "ORCL"],
          "Software and services": ["ACN", "ADBE", "CRM", "IBM", "NOW"],
          "Semiconductors": ["AMD", "AVGO", "INTC"],
          "Other": ["AAPL", "KODK", "NFLX", "TSLA", "UBER", "WMT"]}


def save(df, name):
    df.to_csv(OUT / name, index=False)


# ===================================================================== A. dispersion robustness
p = pd.read_csv(OUT / "sec-firm-year-panel-corrected.csv")
p = p[(p["fy"] >= 2017) & (p["fy"] <= 2025)]
ok = p.dropna(subset=["capex_int", "revenue"])
cnt = ok.groupby("ticker")["fy"].nunique()
bal = sorted(cnt[cnt == 9].index)
H["balanced_firms"] = len(bal)
b = ok[ok["ticker"].isin(bal)].copy()
rev21 = b[b["fy"] == 2021].set_index("ticker")["revenue"]
b["capex_rev21"] = b["capex"] / b["ticker"].map(rev21)
b["capex_assets"] = b["capex"] / b["assets"]
W = {v: b.pivot(index="ticker", columns="fy", values=v) * 100 for v in ("capex_int", "capex_rev21", "capex_assets")}


def mad(x):
    x = np.asarray(x, float)
    x = x[~np.isnan(x)]
    return np.median(np.abs(x - np.median(x)))


STAT = {"sd": lambda x: np.nanstd(x, ddof=1), "iqr": lambda x: np.nanpercentile(x, 75) - np.nanpercentile(x, 25), "mad": mad}
rng = np.random.default_rng(SEED)


def change(w, firms, y0, y1, stat="sd", reps=5000):
    m = w.loc[firms, [y0, y1]].to_numpy()
    f = STAT[stat]
    est = f(m[:, 1]) - f(m[:, 0])
    bs = np.empty(reps)
    for r in range(reps):
        i = rng.integers(0, len(m), len(m))
        bs[r] = f(m[i, 1]) - f(m[i, 0])
    return est, np.percentile(bs, 2.5), np.percentile(bs, 97.5), f(m[:, 0]), f(m[:, 1])


rows = []
base_pre = W["capex_int"].loc[bal, [2017, 2018, 2019, 2020, 2021]].mean(axis=1)
infra = sorted(base_pre[base_pre > 10].index)
H["infrastructure_intensive_firms"] = ", ".join(infra)
specs = [("Principal: capex / revenue", "capex_int", bal),
         ("Excluding five hyperscale cloud providers", "capex_int", [t for t in bal if t not in HYPER]),
         ("Excluding infrastructure-intensive firms (FY2017 to FY2021 mean above 10%)", "capex_int", [t for t in bal if t not in infra]),
         ("Capex / FY2021 revenue (constant base)", "capex_rev21", bal),
         ("Capex / total assets", "capex_assets", bal)]
for lab, v, firms in specs:
    for stat in ("sd", "iqr", "mad"):
        e, lo, hi, a0, a1 = change(W[v], firms, 2021, 2025, stat)
        rows.append({"specification": lab, "firms": len(firms), "statistic": stat, "fy2021": a0, "fy2025": a1,
                     "change": e, "boot_lo": lo, "boot_hi": hi})
for y0 in (2017, 2019, 2020):
    for stat in ("sd", "iqr"):
        e, lo, hi, a0, a1 = change(W["capex_int"], bal, y0, 2025, stat)
        rows.append({"specification": f"Start year FY{y0} (to FY2025)", "firms": len(bal), "statistic": stat,
                     "fy2021": a0, "fy2025": a1, "change": e, "boot_lo": lo, "boot_hi": hi})
for stat in ("sd", "iqr"):
    e, lo, hi, a0, a1 = change(W["capex_int"], bal, 2017, 2021, stat)
    rows.append({"specification": "Pre-period trend FY2017 to FY2021", "firms": len(bal), "statistic": stat,
                 "fy2021": a0, "fy2025": a1, "change": e, "boot_lo": lo, "boot_hi": hi})
for g, firms in GROUPS.items():
    fb = [t for t in firms if t in bal]
    if len(fb) >= 3:
        e, lo, hi, a0, a1 = change(W["capex_int"], fb, 2021, 2025, "sd", reps=2000)
        rows.append({"specification": f"Group: {g}", "firms": len(fb), "statistic": "sd", "fy2021": a0, "fy2025": a1,
                     "change": e, "boot_lo": lo, "boot_hi": hi})
disp = pd.DataFrame(rows)
save(disp.round(4), "dispersion-robustness.csv")
# leave-one-firm-out and contributions to the change in variance
loo = []
for t in bal:
    rest = [x for x in bal if x != t]
    m = W["capex_int"].loc[rest, [2021, 2025]]
    loo.append({"dropped": t, "sd_change": m[2025].std(ddof=1) - m[2021].std(ddof=1)})
loo = pd.DataFrame(loo)
save(loo.round(4), "dispersion-leave-one-out.csv")
H["disp_loo_min"], H["disp_loo_max"] = float(loo["sd_change"].min()), float(loo["sd_change"].max())
H["disp_loo_min_firm"] = loo.loc[loo["sd_change"].idxmin(), "dropped"]
m = W["capex_int"].loc[bal, [2021, 2025]]
contrib = ((m[2025] - m[2025].mean()) ** 2 - (m[2021] - m[2021].mean()) ** 2)
contrib = (contrib / contrib.sum()).sort_values(ascending=False)
save(contrib.rename("share_of_variance_change").reset_index().round(4), "dispersion-contributions.csv")
H["disp_top3_contrib"] = {k: round(float(v), 3) for k, v in contrib.head(3).items()}
H["disp_change_by_firm_pp"] = {k: round(float(v), 2) for k, v in (m[2025] - m[2021]).sort_values().items()}

# ===================================================================== B. coefficient scale
m_all = pd.read_csv(OUT / "disclosure-financial-merged-corrected.csv")
Y1 = ["capex_int_chg_next", "op_margin_next", "rev_growth_next"]
for c in Y1:
    m_all.loc[m_all["fy"] + 1 > 2025, c] = np.nan


def prep(data, y, x="ai_broad"):
    d = data.dropna(subset=[y, x]).copy()
    d = d[(d["fy"] >= 2020) & (d["fy"] <= 2024)]
    d = d[d.groupby("ticker")["ticker"].transform("size") >= 2]
    d["xs"] = (d[x] - d[x].mean()) / d[x].std(ddof=1)
    return d.reset_index(drop=True)


scale = []
for y in Y1:
    d = prep(m_all, y)
    pooled = d["ai_broad"].std(ddof=1)
    within = (d["ai_broad"] - d.groupby("ticker")["ai_broad"].transform("mean")).std(ddof=1)
    r = smf.ols("ai_broad ~ C(ticker) + C(fy)", data=d).fit()
    resid = r.resid.std(ddof=1)
    fe = smf.ols(f"{y} ~ xs + C(ticker) + C(fy)", data=d).fit(cov_type="cluster", cov_kwds={"groups": d["ticker"]})
    b_, se_ = fe.params["xs"], fe.bse["xs"]
    G = d["ticker"].nunique()
    c = G / (G - 1) * (len(d) - 1) / (len(d) - fe.df_model - 1)
    scale.append({"outcome": y, "n": len(d), "firms": G, "pooled_sd": pooled, "within_firm_sd": within, "two_way_residual_sd": resid,
                  "coef_per_pooled_sd": b_, "coef_per_within_sd": b_ * within / pooled, "coef_per_residual_sd": b_ * resid / pooled})
save(pd.DataFrame(scale).round(5), "fe-coefficient-scale.csv")

# ===================================================================== C. prospective minimum detectable effects
pr = pd.read_csv(OUT / "fe-principal-estimates.csv")
mde = []
for r in pr.itertuples():
    G = int(r.firms)
    for power in (0.8, 0.9):
        k = stats.t.ppf(0.975, G - 1) + stats.t.ppf(power, G - 1)
        mde.append({"outcome": r.outcome, "firms": G, "power": power, "se_cr1": r.se_cr1, "mde": k * r.se_cr1,
                    "mde_in_outcome_sd": k * r.se_cr1 / r.y_sd})
save(pd.DataFrame(mde).round(5), "fe-minimum-detectable-effects.csv")


# ===================================================================== D. publication-aligned timing
class WCR:
    def __init__(self, d, y, B=9999, seed=SEED):
        Z = pd.concat([pd.get_dummies(d["ticker"], dtype=float), pd.get_dummies(d["fy"], drop_first=True, dtype=float)], axis=1).to_numpy(float)
        Q, _ = np.linalg.qr(Z)
        self.Q = Q
        mz = lambda v: v - Q @ (Q.T @ v)  # noqa: E731
        self.xt, self.yt = mz(d["xs"].to_numpy(float)), mz(d[y].to_numpy(float))
        self.sxx = self.xt @ self.xt
        self.beta = self.xt @ self.yt / self.sxx
        g = pd.factorize(d["ticker"])[0]
        self.G, self.N = g.max() + 1, len(d)
        K = np.linalg.matrix_rank(Z) + 1
        self.c = self.G / (self.G - 1) * (self.N - 1) / (self.N - K)
        self.S = np.zeros((self.G, self.N))
        self.S[g, np.arange(self.N)] = 1.0
        sc = self.S @ (self.xt * (self.yt - self.beta * self.xt))
        self.se = np.sqrt(self.c * sc @ sc) / self.sxx
        webb = np.array([-np.sqrt(1.5), -1, -np.sqrt(0.5), np.sqrt(0.5), 1, np.sqrt(1.5)])
        self.Wobs = np.random.default_rng(seed).choice(webb, size=(B, self.G)) @ self.S
        self.B = B

    def pvalue(self, b0):
        u0 = self.yt - b0 * self.xt
        t0 = (self.beta - b0) / self.se
        U = self.Wobs * u0[None, :]
        U = U - (U @ self.Q) @ self.Q.T
        ys = b0 * self.xt[None, :] + U
        bs = ys @ self.xt / self.sxx
        es = ys - bs[:, None] * self.xt[None, :]
        sc = (es * self.xt[None, :]) @ self.S.T
        ts = (bs - b0) / (np.sqrt(self.c * (sc ** 2).sum(axis=1)) / self.sxx)
        return (np.sum(np.abs(ts) >= abs(t0)) + 1) / (self.B + 1)

    def interval(self):
        grid = np.linspace(self.beta - 12 * self.se, self.beta + 12 * self.se, 241)
        pv = np.array([self.pvalue(x) for x in grid])
        ins = np.where(pv > 0.05)[0]
        f = lambda x: self.pvalue(x) - 0.05  # noqa: E731
        lo = optimize.brentq(f, grid[ins.min() - 1], grid[ins.min()], xtol=1e-7) if ins.min() > 0 else np.nan
        hi = optimize.brentq(f, grid[ins.max()], grid[ins.max() + 1], xtol=1e-7) if ins.max() < len(grid) - 1 else np.nan
        return lo, hi


fy = pd.read_csv(OUT / "sec-firm-year-panel-corrected.csv")
k1 = fy[["ticker", "fy", "capex_int", "op_margin", "rev_growth"]].copy()
k1["fy"] -= 1
k1 = k1.rename(columns={"capex_int": "k_t1", "op_margin": "m_t1", "rev_growth": "g_t1"})
k2 = fy[["ticker", "fy", "capex_int", "op_margin", "rev_growth"]].copy()
k2["fy"] -= 2
k2 = k2.rename(columns={"capex_int": "k_t2", "op_margin": "m_t2", "rev_growth": "g_t2"})
mm = pd.read_csv(OUT / "disclosure-financial-merged-corrected.csv")[["ticker", "fy", "ai_broad"]]
mm = mm.merge(k1, on=["ticker", "fy"], how="left").merge(k2, on=["ticker", "fy"], how="left")
mm["capex_chg_after_pub"] = mm["k_t2"] - mm["k_t1"]
mm.loc[mm["fy"] + 2 > 2025, ["capex_chg_after_pub", "m_t2", "g_t2"]] = np.nan
idx = pd.read_csv(D / "incremental-2026-12-06/company-reports/sec-annual-filings-index.csv")
H["max_filing_lag_days"] = int((pd.to_datetime(idx["filed"]) - pd.to_datetime(idx["report_date"])).dt.days.max())
pub = []
for y, lab in (("capex_chg_after_pub", "Change in capex intensity, t+1 to t+2"), ("m_t2", "Operating margin, t+2"), ("g_t2", "Revenue growth, t+2")):
    d = mm.dropna(subset=[y, "ai_broad"]).copy()
    d = d[(d["fy"] >= 2020) & (d["fy"] <= 2023)]
    d = d[d.groupby("ticker")["ticker"].transform("size") >= 2]
    d["xs"] = (d["ai_broad"] - d["ai_broad"].mean()) / d["ai_broad"].std(ddof=1)
    w = WCR(d.reset_index(drop=True), y)
    G = w.G
    t = stats.t.ppf(0.975, G - 1)
    lo, hi = w.interval()
    pub.append({"outcome": lab, "n": w.N, "firms": G, "coef": w.beta, "se_cr1": w.se, "cr1_lo": w.beta - t * w.se, "cr1_hi": w.beta + t * w.se,
                "p_cr1": 2 * stats.t.sf(abs(w.beta / w.se), G - 1), "p_wild": w.pvalue(0.0), "wild_lo": lo, "wild_hi": hi})
save(pd.DataFrame(pub).round(6), "fe-publication-aligned.csv")

# ===================================================================== E. Scoreboard checks
j = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(str(D / "corporate/jrc-rd-panel/*.csv")))], ignore_index=True)
j = j.drop_duplicates(["company", "year"], keep="last")
j = j[(j["rnd_eur"] > 0) & (j["netsales_eur"] > 0) & j["icb3_short"].notna() & j["profit_eur"].notna()].copy()
j["rd_int_raw"] = j["rnd_eur"] / j["netsales_eur"]
for c, raw in (("rd_int", "rd_int_raw"), ("margin", None)):
    v = j[raw] if raw else j["profit_eur"] / j["netsales_eur"]
    lo = v.groupby(j["year"]).transform(lambda s: s.quantile(0.01))
    hi = v.groupby(j["year"]).transform(lambda s: s.quantile(0.99))
    j[c] = v.clip(lo, hi)
j = j[j["rd_int_raw"] <= 1.0].copy()
yrs = j.groupby("company")["year"].agg(["min", "max", "count"])
gap_firms = set(yrs[(yrs["max"] - yrs["min"] + 1) > yrs["count"]].index)
H["jrc_companies_with_gaps"] = len(gap_firms)
H["jrc_companies_total"] = len(yrs)
EURO = {"AT", "BE", "CY", "DE", "EE", "ES", "FI", "FR", "GR", "HR", "IE", "IT", "LT", "LU", "LV", "MT", "NL", "PT", "SI", "SK"}


def windows(h, years):
    base = j[j["year"].isin(years)].copy()
    base = base[base.groupby(["icb3_short", "year"])["company"].transform("size") >= 20].copy()
    q = lambda s: pd.qcut(s.rank(method="first"), 5, labels=False) + 1  # noqa: E731
    base["q_int"] = base.groupby(["icb3_short", "year"])["rd_int"].transform(q)
    for k in range(1, h + 1):
        f = j[["company", "year", "margin"]].copy()
        f["year"] -= k
        base = base.merge(f.rename(columns={"margin": f"m{k}"}), on=["company", "year"], how="left")
    mc = [f"m{k}" for k in range(1, h + 1)]
    base = base[base[mc].notna().all(axis=1)].copy()
    base["w_sd"] = base[mc].std(axis=1, ddof=1)
    base["w_any_loss"] = (base[mc] < 0).any(axis=1).astype(float)
    return base


def boot(g, col, stat, reps=1999, seed=SEED):
    g = g[g["q_int"].isin([1, 5]) & g[col].notna()]
    f = np.median if stat == "median" else np.mean
    v, q = g[col].to_numpy(float), g["q_int"].to_numpy()
    est = f(v[q == 5]) - f(v[q == 1])
    codes, firms = pd.factorize(g["company"])
    order = np.argsort(codes, kind="stable")
    counts = np.bincount(codes)
    starts = np.concatenate([[0], np.cumsum(counts)[:-1]])
    r = np.random.default_rng(seed)
    out = np.empty(reps)
    for k in range(reps):
        pick = r.integers(0, len(firms), len(firms))
        lens = counts[pick]
        ix = order[np.repeat(starts[pick], lens) + (np.arange(lens.sum()) - np.repeat(np.cumsum(lens) - lens, lens))]
        out[k] = f(v[ix][q[ix] == 5]) - f(v[ix][q[ix] == 1])
    return est, np.percentile(out, 2.5), np.percentile(out, 97.5), len(g), len(firms)


full = windows(3, range(2005, 2021))
vol99 = full["w_sd"].quantile(0.99)
checks = [("Non-overlapping base years (2005, 2008, ..., 2020)", windows(3, range(2005, 2021, 3))),
          ("Excluding top 1% of window volatility", full[full["w_sd"] <= vol99]),
          ("Excluding companies with gaps in Scoreboard presence", full[~full["company"].isin(gap_firms)]),
          ("Euro-area headquartered companies only", full[full["new_country_iso"].isin(EURO)])]
jr = []
for lab, g in checks:
    for col, stat, name in (("w_sd", "median", "Margin volatility (SD)"), ("w_any_loss", "mean", "Any loss year")):
        e, lo, hi, n, nf = boot(g, col, stat)
        jr.append({"specification": lab, "measure": name, "q5_minus_q1": e, "lo": lo, "hi": hi, "n_q1_q5": n, "firms": nf})
save(pd.DataFrame(jr).round(5), "jrc-validation-checks.csv")
(OUT / "validation-results.json").write_text(json.dumps(H, indent=1, default=str))
print(json.dumps(H, indent=1, default=str))
