"""Strategic Superintelligence: incremental analyses for the final revision.

Usage
    python ssi-revision-analysis.py "<path to Strategic Superintelligence/datasets>" "<output folder>"

Reads the corrected firm-year file written by ssi-final-analysis.py (in the output folder) and the
raw Scoreboard and SEC files, then adds:
  A. SEC stream: sample reconciliation, filing timing, XBRL tag audit, symmetric matched-firm
     counts, wild-cluster bootstrap re-estimation (own implementation with 9,999 draws and
     root-found interval end points, cross-checked against the wildboottest package),
     a within-between (Mundlak) decomposition.
  B. Scoreboard stream: window completion counts, 1,999-draw firm-cluster bootstrap,
     adjusted regressions (baseline margin, size, prior growth, sector-by-year effects),
     margin before R&D, lagged-sales intensity, R&D per employee, winsorisation and
     incomplete-window sensitivities.
Random seed 20261207 throughout.
"""
from __future__ import annotations

import glob
import json
import pathlib
import platform
import sys

import numpy as np
import pandas as pd
import scipy
import statsmodels
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy import optimize, stats

D = pathlib.Path(sys.argv[1])
OUT = pathlib.Path(sys.argv[2])
INC = D / "incremental-2026-12-06" / "company-reports"
SEED = 20261207
H: dict[str, object] = {}
LAST = 2025


def save(df, name):
    df.to_csv(OUT / name, index=False)


def cat(pattern):
    return pd.concat([pd.read_csv(f) for f in sorted(glob.glob(str(pattern)))], ignore_index=True)


# ===================================================================== A1. reconciliation
m_all = pd.read_csv(OUT / "disclosure-financial-merged-corrected.csv")
tm = pd.read_csv(INC / "sec-annual-report-text-metrics.csv")
idx = pd.read_csv(INC / "sec-annual-filings-index.csv")
Y1 = ["capex_int_chg_next", "op_margin_next", "rev_growth_next"]
m = m_all.copy()
for c in Y1:
    m.loc[m["fy"] + 1 > LAST, c] = np.nan
rec = [("Annual reports in corpus", len(tm), tm["ticker"].nunique()),
       ("Reports with a US-dollar financial record", len(m_all), m_all["ticker"].nunique())]
win = m[(m["fy"] >= 2020) & (m["fy"] <= LAST - 1)]
rec.append(("Disclosure years FY2020 to FY2024", len(win), win["ticker"].nunique()))
anyo = win[win[Y1].notna().any(axis=1)]
rec.append(("With at least one next-year outcome", len(anyo), anyo["ticker"].nunique()))
for y in Y1:
    d = win.dropna(subset=[y, "ai_broad"])
    rec.append((f"{y}: outcome observed", len(d), d["ticker"].nunique()))
    d2 = d[d.groupby("ticker")["ticker"].transform("size") >= 2]
    rec.append((f"{y}: after removing single-year firms", len(d2), d2["ticker"].nunique()))
save(pd.DataFrame(rec, columns=["step", "firm_years", "firms"]), "sample-reconciliation.csv")

# ===================================================================== A2. filing timing
idx["lag_days"] = (pd.to_datetime(idx["filed"]) - pd.to_datetime(idx["report_date"])).dt.days
tim = idx.merge(tm[["ticker", "report_date"]], on=["ticker", "report_date"], how="inner")
H["filing_lag_median_days"] = float(tim["lag_days"].median())
H["filing_lag_min_days"] = int(tim["lag_days"].min())
H["filing_lag_max_days"] = int(tim["lag_days"].max())
H["filing_lag_p90_days"] = float(tim["lag_days"].quantile(0.9))
H["filing_lag_n"] = len(tim)

# ===================================================================== A3. XBRL tag audit
panel = cat(INC / "sec-fiscal-period-panel-*.csv")
tagcol = "taxonomy_tag" if "taxonomy_tag" in panel.columns else None
if tagcol:
    mcol = "metric" if "metric" in panel.columns else panel.columns[2]
    tags = panel.groupby([mcol, tagcol]).size().reset_index(name="records")
    save(tags, "xbrl-tag-usage.csv")

# ===================================================================== A4. symmetric matched-firm counts
mt = pd.read_csv(OUT / "matched-firms-fy2022-fy2025.csv")
dk = mt["d_capex_pp"]
sym = {"n": len(mt), "broad_up": int((mt["d_broad"] > 0).sum()), "core_up": int((mt["d_core"] > 0).sum()),
       "capex_up": int((dk > 0).sum()), "capex_down": int((dk < 0).sum())}
for t in (1, 2, 5):
    sym[f"up_gt_{t}"] = int((dk > t).sum())
    sym[f"down_gt_{t}"] = int((dk < -t).sum())
    sym[f"abs_gt_{t}"] = int((dk.abs() > t).sum())
    sym[f"revfixed_up_gt_{t}"] = int((mt["d_capex_pp_rev_fixed"] > t).sum())
    sym[f"revfixed_down_gt_{t}"] = int((mt["d_capex_pp_rev_fixed"] < -t).sum())
    sym[f"assets_up_gt_{t}"] = int((mt["d_capex_assets_pp"] > t).sum())
    sym[f"assets_down_gt_{t}"] = int((mt["d_capex_assets_pp"] < -t).sum())
sym["assets_up"] = int((mt["d_capex_assets_pp"] > 0).sum())
sym["revfixed_up"] = int((mt["d_capex_pp_rev_fixed"] > 0).sum())
sym["sign_test_p_capex"] = float(stats.binomtest(sym["capex_up"], sym["capex_up"] + sym["capex_down"]).pvalue)
sym["sign_test_p_broad"] = float(stats.binomtest(sym["broad_up"], sym["n"]).pvalue)
sym["median_d_capex"] = float(dk.median())
rng = np.random.default_rng(SEED)
bm = [np.median(rng.choice(dk.to_numpy(), len(dk))) for _ in range(9999)]
sym["median_d_capex_lo"], sym["median_d_capex_hi"] = map(float, np.percentile(bm, [2.5, 97.5]))
rho_core = stats.spearmanr(mt["d_core"], dk)[0]
sym["spearman_core_capex"] = float(rho_core)
H.update({f"matched_{k}": v for k, v in sym.items()})


# ===================================================================== A5. wild cluster bootstrap re-estimation
def prep(data, y, x="ai_broad"):
    d = data.dropna(subset=[y, x]).copy()
    d = d[(d["fy"] >= 2020) & (d["fy"] <= LAST - 1)]
    d = d[d.groupby("ticker")["ticker"].transform("size") >= 2]
    d["xs"] = (d[x] - d[x].mean()) / d[x].std(ddof=1)
    return d.reset_index(drop=True)


class WCR:
    """Wild cluster restricted bootstrap (WCR-C), CR1 studentisation, Webb six-point weights."""

    def __init__(self, d, y, B=9999, seed=SEED):
        Z = pd.concat([pd.get_dummies(d["ticker"], dtype=float),
                       pd.get_dummies(d["fy"], drop_first=True, dtype=float)], axis=1).to_numpy(float)
        Q, _ = np.linalg.qr(Z)
        self.MZ = lambda v: v - Q @ (Q.T @ v)
        self.xt = self.MZ(d["xs"].to_numpy(float))
        self.yt = self.MZ(d[y].to_numpy(float))
        self.sxx = self.xt @ self.xt
        self.beta = self.xt @ self.yt / self.sxx
        g = pd.factorize(d["ticker"])[0]
        self.G, self.N = g.max() + 1, len(d)
        K = np.linalg.matrix_rank(Z) + 1
        self.c = self.G / (self.G - 1) * (self.N - 1) / (self.N - K)
        self.S = np.zeros((self.G, self.N))
        self.S[g, np.arange(self.N)] = 1.0
        self.se = self._se(self.yt - self.beta * self.xt[None, :] if False else self.yt - self.beta * self.xt)
        webb = np.array([-np.sqrt(1.5), -1, -np.sqrt(0.5), np.sqrt(0.5), 1, np.sqrt(1.5)])
        self.W = np.random.default_rng(seed).choice(webb, size=(B, self.G))
        self.B = B
        self.Wobs = self.W @ self.S                                         # B x N weights by observation
        # projection of x onto fixed-effects space is removed already; bootstrap residuals need M_Z
        # applied after weighting, done in matrix form below
        Qn = Q
        self.Qn = Qn

    def _se(self, e):
        sc = self.S @ (self.xt * e)
        return np.sqrt(self.c * (sc @ sc)) / self.sxx

    def pvalue(self, b0):
        u0 = self.yt - b0 * self.xt                                         # restricted residuals
        t0 = (self.beta - b0) / self.se
        Ustar = self.Wobs * u0[None, :]                                     # B x N
        Ustar = Ustar - (Ustar @ self.Qn) @ self.Qn.T                       # partial out fixed effects
        ys = b0 * self.xt[None, :] + Ustar
        bs = ys @ self.xt / self.sxx
        es = ys - bs[:, None] * self.xt[None, :]
        sc = (es * self.xt[None, :]) @ self.S.T                             # B x G cluster scores
        ses = np.sqrt(self.c * (sc ** 2).sum(axis=1)) / self.sxx
        ts = (bs - b0) / ses
        return (np.sum(np.abs(ts) >= abs(t0)) + 1) / (self.B + 1)

    def interval(self, level=0.05, span=12):
        f = lambda b0: self.pvalue(b0) - level                              # noqa: E731
        grid = np.linspace(self.beta - span * self.se, self.beta + span * self.se, 241)
        pv = np.array([self.pvalue(b) for b in grid])
        inside = np.where(pv > level)[0]
        lo_i, hi_i = inside.min(), inside.max()
        lo = optimize.brentq(f, grid[lo_i - 1], grid[lo_i], xtol=1e-7) if lo_i > 0 else np.nan
        hi = optimize.brentq(f, grid[hi_i], grid[hi_i + 1], xtol=1e-7) if hi_i < len(grid) - 1 else np.nan
        holes = int(((pv[lo_i:hi_i + 1]) <= level).sum())
        return lo, hi, holes, grid, pv


wild_rows, mund_rows, curve_rows = [], [], []
for y in Y1:
    d = prep(m, y)
    w = WCR(d, y)
    p0 = w.pvalue(0.0)
    lo, hi, holes, grid, pv = w.interval()
    G = w.G
    tcrit = stats.t.ppf(0.975, G - 1)
    # independent check with the wildboottest package (WCR11, Webb weights, null imposed)
    pkg_p0 = pkg_plo = pkg_phi = np.nan
    try:
        from wildboottest.wildboottest import wildboottest as wbt
        X = pd.concat([d[["xs"]], pd.get_dummies(d["ticker"], dtype=float),
                       pd.get_dummies(d["fy"], drop_first=True, dtype=float)], axis=1).astype(float)
        def pkg(b0):
            yy = d[y].to_numpy(float) - b0 * d["xs"].to_numpy(float)
            mod = sm.OLS(yy, X)
            r = wbt(mod, B=9999, cluster=pd.factorize(d["ticker"])[0].astype(np.int64), param="xs", weights_type="webb",
                    impose_null=True, bootstrap_type="11", seed=SEED, show=False)
            return float(r["p-value"].iloc[0])
        pkg_p0 = pkg(0.0)
        pkg_plo = pkg(lo) if np.isfinite(lo) else np.nan
        pkg_phi = pkg(hi) if np.isfinite(hi) else np.nan
    except Exception as exc:                                              # pragma: no cover
        H[f"wildboottest_error_{y}"] = repr(exc)
    wild_rows.append({"outcome": y, "n": w.N, "firms": G, "coef": w.beta, "se_cr1": w.se,
                      "cr1_lo": w.beta - tcrit * w.se, "cr1_hi": w.beta + tcrit * w.se,
                      "p_cr1": 2 * stats.t.sf(abs(w.beta / w.se), G - 1),
                      "p_wild": p0, "wild_lo": lo, "wild_hi": hi, "rejection_holes_in_interval": holes,
                      "pkg_p_at_0": pkg_p0, "pkg_p_at_wild_lo": pkg_plo, "pkg_p_at_wild_hi": pkg_phi,
                      "replications": w.B, "seed": SEED})
    curve_rows += [{"outcome": y, "beta0": b, "p": p} for b, p in zip(grid, pv)]
    # influence of each firm on the score: share of the sum of squared cluster scores
    e = w.yt - w.beta * w.xt
    sc = w.S @ (w.xt * e)
    lev = w.S @ (w.xt ** 2)
    firms = pd.factorize(d["ticker"])[1]
    H[f"wild_{y}_top_score_firm"] = firms[np.argmax(sc ** 2)]
    H[f"wild_{y}_top_score_share"] = float((sc ** 2).max() / (sc ** 2).sum())
    H[f"wild_{y}_top_leverage_firm"] = firms[np.argmax(lev)]
    H[f"wild_{y}_top_leverage_share"] = float(lev.max() / lev.sum())
    # Mundlak within-between decomposition with year effects
    d["x_bar"] = d.groupby("ticker")["xs"].transform("mean")
    d["x_dev"] = d["xs"] - d["x_bar"]
    r = smf.ols(f"{y} ~ x_dev + x_bar + C(fy)", data=d).fit(cov_type="cluster", cov_kwds={"groups": d["ticker"]})
    diff = r.params["x_bar"] - r.params["x_dev"]
    v = r.cov_params()
    se_diff = np.sqrt(v.loc["x_bar", "x_bar"] + v.loc["x_dev", "x_dev"] - 2 * v.loc["x_bar", "x_dev"])
    pooled = smf.ols(f"{y} ~ xs + C(fy)", data=d).fit(cov_type="cluster", cov_kwds={"groups": d["ticker"]})
    mund_rows.append({"outcome": y, "n": len(d), "firms": G,
                      "pooled": pooled.params["xs"], "pooled_se": pooled.bse["xs"],
                      "within": r.params["x_dev"], "within_se": r.bse["x_dev"],
                      "between": r.params["x_bar"], "between_se": r.bse["x_bar"],
                      "between_minus_within": diff,
                      "p_diff": 2 * stats.t.sf(abs(diff / se_diff), G - 1)})
wild = pd.DataFrame(wild_rows)
save(wild.round(6), "fe-wild-bootstrap-verified.csv")
save(pd.DataFrame(curve_rows).round(6), "fe-wild-pvalue-curves.csv")
save(pd.DataFrame(mund_rows).round(6), "fe-within-between.csv")

# ===================================================================== B. Scoreboard
j = cat(D / "corporate/jrc-rd-panel/*.csv").drop_duplicates(["company", "year"], keep="last")
j = j[(j["rnd_eur"] > 0) & (j["netsales_eur"] > 0) & j["icb3_short"].notna() & j["profit_eur"].notna()].copy()
j["rd_int_raw"] = j["rnd_eur"] / j["netsales_eur"]
j["margin_raw"] = j["profit_eur"] / j["netsales_eur"]
j["margin_pre_rd_raw"] = (j["profit_eur"] + j["rnd_eur"]) / j["netsales_eur"]


def winsor(s, by, lo, hi):
    a = s.groupby(by).transform(lambda v: v.quantile(lo))
    b = s.groupby(by).transform(lambda v: v.quantile(hi))
    return s.clip(a, b)


j["rd_int"] = winsor(j["rd_int_raw"], j["year"], 0.01, 0.99)
j["margin"] = winsor(j["margin_raw"], j["year"], 0.01, 0.99)
j["margin_pre_rd"] = winsor(j["margin_pre_rd_raw"], j["year"], 0.01, 0.99)
j["margin_w5"] = winsor(j["margin_raw"], j["year"], 0.05, 0.95)
j = j[j["rd_int_raw"] <= 1.0].copy()
prev = j[["company", "year", "netsales_eur"]].rename(columns={"netsales_eur": "sales_prev"})
prev["year"] += 1
j = j.merge(prev, on=["company", "year"], how="left")
j["sales_growth"] = j["netsales_eur"] / j["sales_prev"] - 1
j["rd_int_lagsales"] = j["rnd_eur"] / j["sales_prev"]
j["rd_per_emp"] = np.where(j["emp"] > 0, j["rnd_eur"] / j["emp"], np.nan)
j["log_sales"] = np.log(j["netsales_eur"])
first_year = j.groupby("company")["year"].transform("min")
j["history_years"] = j["year"] - first_year
for c in ("margin", "margin_pre_rd", "margin_raw", "margin_w5"):
    j[f"rel_{c}"] = j[c] - j.groupby(["icb3_short", "year"])[c].transform("median")
H["jrc_analysis_firm_years"] = len(j)


def windows(h, first, last):
    base = j[(j["year"] >= first) & (j["year"] <= last)].copy()
    base = base[base.groupby(["icb3_short", "year"])["company"].transform("size") >= 20].copy()
    q = lambda s: pd.qcut(s.rank(method="first"), 5, labels=False) + 1      # noqa: E731
    base["q_int"] = base.groupby(["icb3_short", "year"])["rd_int"].transform(q)
    base["q_lvl"] = base.groupby(["icb3_short", "year"])["rnd_eur"].transform(q)
    ok = base["rd_int_lagsales"].notna()
    base.loc[ok, "q_lag"] = base[ok].groupby(["icb3_short", "year"])["rd_int_lagsales"].transform(q)
    ok = base["rd_per_emp"].notna()
    base.loc[ok, "q_emp"] = base[ok].groupby(["icb3_short", "year"])["rd_per_emp"].transform(q)
    cols = ["margin", "rel_margin", "rel_margin_pre_rd", "rel_margin_raw", "rel_margin_w5"]
    for k in range(1, h + 1):
        f = j[["company", "year"] + cols].copy()
        f["year"] -= k
        base = base.merge(f.rename(columns={c: f"{c}_{k}" for c in cols}), on=["company", "year"], how="left")
    mc = [f"margin_{k}" for k in range(1, h + 1)]
    base["n_future"] = base[mc].notna().sum(axis=1)
    base["complete"] = base["n_future"] == h
    for c in cols[1:]:
        base[f"w_{c}"] = base[[f"{c}_{k}" for k in range(1, h + 1)]].mean(axis=1)
    base["w_sd"] = base[mc].std(axis=1, ddof=1)
    base["w_any_loss"] = (base[mc] < 0).any(axis=1).astype(float)
    base.loc[base["n_future"] == 0, ["w_any_loss"]] = np.nan
    base["w_min"] = base[mc].min(axis=1)
    return base


OUTC = {"w_rel_margin": ("Sector-relative margin", "median"), "w_sd": ("Margin volatility (SD)", "median"),
        "w_any_loss": ("Any loss year", "mean"), "w_min": ("Lowest margin", "median"),
        "w_rel_margin_pre_rd": ("Sector-relative margin before R&D", "median")}


def boot_diff(g, col, stat, qcol, reps, seed):
    g = g[g[qcol].isin([1, 5]) & g[col].notna()]
    f = np.median if stat == "median" else np.mean
    v, q = g[col].to_numpy(float), g[qcol].to_numpy()
    est = f(v[q == 5]) - f(v[q == 1])
    codes, firms = pd.factorize(g["company"])
    order = np.argsort(codes, kind="stable")
    counts = np.bincount(codes)
    starts = np.concatenate([[0], np.cumsum(counts)[:-1]])
    r = np.random.default_rng(seed)
    out = np.empty(reps)
    for b in range(reps):
        pick = r.integers(0, len(firms), len(firms))
        lens = counts[pick]
        ix = order[np.repeat(starts[pick], lens) + (np.arange(lens.sum()) - np.repeat(np.cumsum(lens) - lens, lens))]
        vv, qq = v[ix], q[ix]
        out[b] = f(vv[qq == 5]) - f(vv[qq == 1])
    return est, np.percentile(out, 2.5), np.percentile(out, 97.5), len(g), len(firms)


comp_rows, diff_rows, adj_rows = [], [], []
REPS = 1999
for h, first, last in ((3, 2005, 2020), (5, 2005, 2018)):
    wdf = windows(h, first, last)
    # completion counts
    for qcol, basis in (("q_int", "R&D intensity"), ("q_lvl", "R&D expenditure")):
        for qv, g in wdf.groupby(qcol):
            comp_rows.append({"horizon": h, "basis": basis, "quintile": int(qv), "eligible_firm_years": len(g),
                              "firms": g["company"].nunique(), "complete_windows": int(g["complete"].sum()),
                              "incomplete_windows": int((~g["complete"]).sum()),
                              "no_future_year": int((g["n_future"] == 0).sum()),
                              "completion_rate": g["complete"].mean()})
    H[f"jrc_h{h}_eligible"] = len(wdf)
    H[f"jrc_h{h}_eligible_firms"] = wdf["company"].nunique()
    H[f"jrc_h{h}_complete"] = int(wdf["complete"].sum())
    H[f"jrc_h{h}_complete_firms"] = wdf.loc[wdf["complete"], "company"].nunique()
    c = wdf[wdf["complete"]]
    # bootstrap differences: principal and sensitivities
    variants = [("principal", c, "q_int", "R&D intensity"), ("principal", c, "q_lvl", "R&D expenditure"),
                ("intensity on prior-year sales", c, "q_lag", "R&D intensity"),
                ("R&D per employee", c, "q_emp", "R&D intensity"),
                ("excluding firms with falling sales", c[c["sales_growth"] >= 0], "q_int", "R&D intensity"),
                ("at least three prior Scoreboard years", c[c["history_years"] >= 3], "q_int", "R&D intensity"),
                ("incomplete windows included (two or more years)", wdf[wdf["n_future"] >= 2], "q_int", "R&D intensity")]
    s = SEED + h
    for lab, g, qcol, basis in variants:
        outs = OUTC if lab == "principal" else {k: OUTC[k] for k in ("w_rel_margin", "w_sd", "w_any_loss")}
        if lab == "principal" and qcol == "q_int":
            outs = dict(outs)
        for col, (name, stat) in outs.items():
            if lab != "principal" and h == 5:
                continue
            est, lo, hi, n, nf = boot_diff(g, col, stat, qcol, REPS, s)
            s += 1
            diff_rows.append({"horizon": h, "specification": lab, "basis": basis, "measure": name, "statistic": stat,
                              "q5_minus_q1": est, "lo": lo, "hi": hi, "n_q1_q5": n, "firms": nf, "reps": REPS})
    if h == 3:
        for col, name in (("w_rel_margin_raw", "unwinsorised"), ("w_rel_margin_w5", "winsorised 5th/95th")):
            est, lo, hi, n, nf = boot_diff(c, col, "median", "q_int", REPS, s)
            s += 1
            diff_rows.append({"horizon": h, "specification": name, "basis": "R&D intensity",
                              "measure": "Sector-relative margin", "statistic": "median",
                              "q5_minus_q1": est, "lo": lo, "hi": hi, "n_q1_q5": n, "firms": nf, "reps": REPS})
    # adjusted regressions: quintile dummies, sector-by-year effects, baseline margin, size, prior growth
    a = c.dropna(subset=["sales_growth", "margin"]).copy()
    a["sg"] = a["sales_growth"].clip(a["sales_growth"].quantile(0.01), a["sales_growth"].quantile(0.99))
    a["sy"] = a["icb3_short"].astype(str) + "_" + a["year"].astype(str)
    for qcol, basis in (("q_int", "R&D intensity"), ("q_lvl", "R&D expenditure")):
        for col, (name, _) in list(OUTC.items())[:4]:
            dd = a.dropna(subset=[col])
            for ctrl, lab in (("", "sector-by-year effects"), (" + margin + log_sales + sg", "plus baseline margin, size and prior growth")):
                f = f"{col} ~ C({qcol}, Treatment(1)) + C(sy){ctrl}"
                r = smf.ols(f, data=dd).fit(cov_type="cluster", cov_kwds={"groups": dd["company"]})
                k = f"C({qcol}, Treatment(1))[T.5]"
                adj_rows.append({"horizon": h, "basis": basis, "measure": name, "controls": lab,
                                 "q5_vs_q1": r.params[k], "se": r.bse[k],
                                 "lo": r.params[k] - 1.96 * r.bse[k], "hi": r.params[k] + 1.96 * r.bse[k],
                                 "n": int(r.nobs), "firms": dd["company"].nunique()})
save(pd.DataFrame(comp_rows).round(4), "jrc-window-completion.csv")
save(pd.DataFrame(diff_rows).round(5), "jrc-q5-minus-q1-1999.csv")
save(pd.DataFrame(adj_rows).round(5), "jrc-adjusted-regressions.csv")

H["software"] = {"python": platform.python_version(), "pandas": pd.__version__, "numpy": np.__version__,
                 "scipy": scipy.__version__, "statsmodels": statsmodels.__version__}
try:
    import importlib.metadata as md
    H["software"]["wildboottest"] = md.version("wildboottest")
except Exception:                                                          # pragma: no cover
    pass
H["seed"] = SEED
(OUT / "revision-results.json").write_text(json.dumps(H, indent=1, default=str))
print(json.dumps(H, indent=1, default=str))
