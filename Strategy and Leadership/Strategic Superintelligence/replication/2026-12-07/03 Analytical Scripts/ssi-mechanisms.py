"""Observable implications of the four mechanisms, plus CV3 small-cluster inference.

Usage: python ssi-mechanisms.py "<datasets path>" "<analysis output folder>"
Reads the corrected outputs of ssi-final-analysis.py and the archived Scoreboard and Epoch files.
All outputs are descriptive; none tests a proposition.
"""
from __future__ import annotations

import glob
import pathlib
import sys

import numpy as np
import pandas as pd
from scipy import stats

D = pathlib.Path(sys.argv[1])
OUT = pathlib.Path(sys.argv[2])
H = pd.read_csv(OUT / "headline-results.csv", index_col=0)["value"].to_dict()
RNG = np.random.default_rng(20261207)

# ------------------------------------------------ CV3 (leave-one-cluster-out jackknife) for the principal models
m = pd.read_csv(OUT / "disclosure-financial-merged-corrected.csv")
Y1 = ["capex_int_chg_next", "op_margin_next", "rev_growth_next"]
rows = []
for y in Y1:
    d = m[(m["fy"] + 1 <= 2025)].dropna(subset=[y, "ai_broad"]).copy()
    d = d[d.groupby("ticker")["ticker"].transform("size") >= 2]
    d["xs"] = (d["ai_broad"] - d["ai_broad"].mean()) / d["ai_broad"].std(ddof=1)

    def beta(dd):
        Z = pd.concat([pd.get_dummies(dd["ticker"], dtype=float), pd.get_dummies(dd["fy"], drop_first=True, dtype=float)], axis=1).to_numpy()
        Q, _ = np.linalg.qr(Z)
        xt = dd["xs"].to_numpy() - Q @ (Q.T @ dd["xs"].to_numpy())
        yt = dd[y].to_numpy() - Q @ (Q.T @ dd[y].to_numpy())
        return (xt @ yt) / (xt @ xt)

    b = beta(d)
    firms = d["ticker"].unique()
    G = len(firms)
    bj = np.array([beta(d[d["ticker"] != f]) for f in firms])     # regressor kept at full-sample scaling
    se3 = np.sqrt((G - 1) / G * np.sum((bj - bj.mean()) ** 2))
    tc = stats.t.ppf(0.975, G - 1)
    rows.append({"outcome": y, "coef": b, "se_cv3": se3, "ci_lo": b - tc * se3, "ci_hi": b + tc * se3,
                 "p_t_G1": 2 * stats.t.sf(abs(b / se3), G - 1), "firms": G, "n": len(d)})
cv3 = pd.DataFrame(rows)
cv3.to_csv(OUT / "fe-cv3-jackknife.csv", index=False)
for r in cv3.itertuples():
    H[f"cv3_{r.outcome}"] = f"b={r.coef:.4f} se={r.se_cv3:.4f} ci=[{r.ci_lo:.4f},{r.ci_hi:.4f}] p={r.p_t_G1:.3f}"

# ------------------------------------------------ commitment divergence: dispersion of capital intensity over time
fy = pd.read_csv(OUT / "sec-firm-year-panel-corrected.csv")
bal = fy[fy["fy"].between(2017, 2025)].pivot_table(index="ticker", columns="fy", values="capex_int").dropna()
disp = pd.DataFrame({"fy": bal.columns.astype(int),
                     "firms": len(bal),
                     "median_pct": bal.median().values * 100,
                     "p25_pct": bal.quantile(0.25).values * 100,
                     "p75_pct": bal.quantile(0.75).values * 100,
                     "iqr_pp": (bal.quantile(0.75) - bal.quantile(0.25)).values * 100,
                     "sd_pp": bal.std().values * 100,
                     "max_pct": bal.max().values * 100})
chg = bal.diff(axis=1)
disp["sd_annual_change_pp"] = [np.nan] + list(chg.std().values[1:] * 100)
disp.to_csv(OUT / "capex-intensity-dispersion.csv", index=False)
H["disp_firms_balanced"] = len(bal)
H["disp_firm_list"] = ", ".join(bal.index)
for yv in (2017, 2021, 2025):
    r = disp[disp["fy"] == yv].iloc[0]
    H[f"disp_{yv}"] = f"median={r.median_pct:.2f} iqr={r.iqr_pp:.2f} sd={r.sd_pp:.2f} max={r.max_pct:.1f}"
# bootstrap interval for the change in SD 2021 -> 2025 (resampling firms)
sd_diff = []
for _ in range(5000):
    s = bal.sample(len(bal), replace=True, random_state=int(RNG.integers(1e9)))
    sd_diff.append((s[2025].std() - s[2021].std()) * 100)
H["disp_sd_change_2021_2025_pp"] = round((bal[2025].std() - bal[2021].std()) * 100, 2)
H["disp_sd_change_ci"] = f"{np.percentile(sd_diff, 2.5):.2f} to {np.percentile(sd_diff, 97.5):.2f}"
# year-to-year rank persistence of capital intensity (speed of commitment adjustment)
pers = [stats.spearmanr(bal[a], bal[a + 1]).statistic for a in range(2017, 2025)]
H["capex_rank_persistence_mean"] = round(float(np.mean(pers)), 3)
H["capex_rank_persistence_min"] = round(float(np.min(pers)), 3)
H["capex_rank_2017_2025"] = round(stats.spearmanr(bal[2017], bal[2025]).statistic, 3)

# ------------------------------------------------ strategic amplification
mt = pd.read_csv(OUT / "matched-firms-fy2022-fy2025.csv")
r1 = stats.spearmanr(mt["capex_int_2022"], mt["d_capex_pp"])
H["amp_rho_capex2022_dcapex"] = f"{r1.statistic:.2f} (p={r1.pvalue:.2f})"
rev = fy[fy["fy"] == 2022].set_index("ticker")["revenue"]
mt["log_rev_2022"] = np.log(mt["ticker"].map(rev))
r2 = stats.spearmanr(mt["log_rev_2022"], mt["d_capex_pp"])
H["amp_rho_size2022_dcapex"] = f"{r2.statistic:.2f} (p={r2.pvalue:.2f})"

j = pd.concat([pd.read_csv(f, low_memory=False) for f in sorted(glob.glob(str(D / "corporate/jrc-rd-panel/*.csv")))])
j = j.drop_duplicates(["company", "year"], keep="last")
j = j[j["rnd_eur"] > 0]
conc = []
for yv, g in j.groupby("year"):
    s = g["rnd_eur"].sort_values(ascending=False)
    top = s.head(1000)
    conc.append({"year": int(yv), "firms": len(s), "top10_share_of_top1000": top.head(10).sum() / top.sum(),
                 "top100_share_of_top1000": top.head(100).sum() / top.sum()})
conc = pd.DataFrame(conc)
conc.to_csv(OUT / "jrc-rd-concentration.csv", index=False)
for yv in (2011, 2017, 2024):
    H[f"conc_top10_{yv}"] = round(float(conc.loc[conc["year"] == yv, "top10_share_of_top1000"].iloc[0]), 3)

# ------------------------------------------------ recalibration asymmetry: pace of the technical frontier
ep = pd.read_csv(OUT / "epoch-threshold-series.csv")
e20, e25 = ep.loc[ep["year"] == 2020, "max_flop"].iloc[0], ep.loc[ep["year"] == 2025, "max_flop"].iloc[0]
H["frontier_growth_2020_2025_x"] = round(float(e25 / e20), 0)
H["frontier_growth_per_year_x"] = round(float((e25 / e20) ** (1 / 5)), 2)

pd.Series(H).to_csv(OUT / "headline-results.csv", header=["value"])
print(pd.Series({k: v for k, v in H.items() if k.startswith(("cv3", "disp", "capex_rank", "amp", "conc", "frontier"))}).to_string())
