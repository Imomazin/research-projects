"""Strategic Superintelligence (Strategic Change submission): corrected analysis.

Usage
    python ssi-final-analysis.py "<path to Strategic Superintelligence/datasets>" "<output folder>"

Data: commit 08a16c6 of the SSI datasets folder. Python 3.10+, pandas 2.x, numpy, scipy,
statsmodels 0.14+.

Corrections relative to the earlier scripts
  * one- and two-year-ahead outcomes are built by explicit firm and fiscal-year matching
    (value at fiscal year t+k is merged on ticker and fy == t+k), never by grouped shifts;
  * revenue growth is computed within the filing that first reports fiscal year t, so the
    current and prior year share one reporting basis (this removes the IBM-Kyndryl break);
  * the principal outcome window ends in FY2025; FY2026 outcomes, available only for the
    five firms whose FY2026 ended before the data cut, enter one labelled sensitivity;
  * the calendar-year check reassigns BOTH the disclosure and the financial records from
    their own reporting-period end dates before merging and building leads;
  * inference adds CR1 with t(G-1) critical values, a wild-cluster restricted bootstrap
    (Webb six-point weights) with test-inversion intervals and leave-one-firm-out estimates.
Every number in the manuscript is written to the output folder by this script.
"""
from __future__ import annotations

import glob
import pathlib
import sys

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats

D = pathlib.Path(sys.argv[1])
INC = D / "incremental-2026-12-06"
OUT = pathlib.Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
H: dict[str, object] = {}
RNG = np.random.default_rng(20261207)
HYPERSCALERS = {"MSFT", "GOOGL", "META", "AMZN", "ORCL"}
REV_TAGS = ["RevenueFromContractWithCustomerExcludingAssessedTax", "Revenues", "SalesRevenueNet",
            "RevenueFromContractWithCustomerIncludingAssessedTax"]
LAST_OUTCOME_FY = 2025


def cat(pattern) -> pd.DataFrame:
    files = sorted(glob.glob(str(pattern)))
    if not files:
        raise SystemExit(f"No files match {pattern}")
    return pd.concat([pd.read_csv(f, low_memory=False) for f in files], ignore_index=True)


def fiscal_year(dates) -> np.ndarray:
    """Fiscal year = calendar year of the period end, except January and February year-ends,
    which cover mostly the previous calendar year (Nvidia, Salesforce, Snowflake, Walmart)."""
    d = pd.to_datetime(pd.Series(dates))
    return np.where(d.dt.month <= 2, d.dt.year - 1, d.dt.year)


def save(df: pd.DataFrame, name: str) -> None:
    df.to_csv(OUT / name, index=False)


# ===================================================================== A. SEC financial panel
panel = cat(INC / "company-reports/sec-fiscal-period-panel-*.csv")
facts = cat(INC / "company-reports/sec-financial-facts-*.csv")
H["sec_facts_rows"] = len(facts)
H["sec_panel_rows"] = len(panel)
H["sec_panel_tickers"] = panel["ticker"].nunique()
audit = []
audit.append(("panel rows", len(panel)))
audit.append(("duplicate ticker-period-metric rows", int(panel.duplicated(["ticker", "period_end", "metric"]).sum())))
dur = (pd.to_datetime(panel["period_end"]) - pd.to_datetime(panel["period_start"])).dt.days
flow = panel["period_start"].notna()
audit.append(("flow records outside 330-400 days", int((flow & ~dur.between(330, 400)).sum())))
audit.append(("flow duration min", int(dur[flow].min())))
audit.append(("flow duration max", int(dur[flow].max())))
audit.append(("EUR records (Nokia)", int((panel["currency"] == "EUR").sum())))

# Amazon reports capital spending as PaymentsToAcquireProductiveAssets, absent from the panel
am = facts[(facts["ticker"] == "AMZN") & (facts["tag"] == "PaymentsToAcquireProductiveAssets")].copy()
am["dur"] = (pd.to_datetime(am["end"]) - pd.to_datetime(am["start"])).dt.days
am = am[am["dur"].between(330, 400) & am["form"].isin(["10-K", "10-K/A"])].sort_values("filed").groupby("end").tail(1)
am = pd.DataFrame({"ticker": "AMZN", "period_start": am["start"], "period_end": am["end"], "metric": "capex",
                   "value": am["val"], "currency": "USD", "taxonomy_tag": "PaymentsToAcquireProductiveAssets",
                   "filed": am["filed"]})
audit.append(("Amazon capex years added from PaymentsToAcquireProductiveAssets", len(am)))
panel = pd.concat([panel, am], ignore_index=True)
panel = panel[panel["currency"] == "USD"].copy()
panel["fy"] = fiscal_year(panel["period_end"])
panel["cy"] = pd.to_datetime(panel["period_end"]).dt.year
before = len(panel)
panel = panel.sort_values(["filed", "period_end"]).groupby(["ticker", "fy", "metric"]).tail(1)
audit.append(("records dropped: second period end in one fiscal year", before - len(panel)))

ends = panel[panel["metric"] == "revenue"][["ticker", "fy", "cy", "period_end"]]
fy = panel.pivot_table(index=["ticker", "fy"], columns="metric", values="value", aggfunc="first").reset_index()
fy = fy.merge(ends, on=["ticker", "fy"], how="left")
# ratios only where numerator and revenue refer to the same period end
same_end = panel.pivot_table(index=["ticker", "fy"], columns="metric", values="period_end", aggfunc="first")
for m in ("capex", "operating_income", "rd"):
    ok = (same_end[m] == same_end["revenue"]).rename(f"{m}_same_end").reset_index()
    fy = fy.merge(ok, on=["ticker", "fy"], how="left")
    both_ = same_end[m].notna() & same_end["revenue"].notna()
    audit.append((f"{m}: firm-years with both values", int(both_.sum())))
    audit.append((f"{m}: of which period end differs from revenue", int((both_ & (same_end[m] != same_end["revenue"])).sum())))
fy["capex_int"] = np.where(fy["capex_same_end"] == True, fy["capex"] / fy["revenue"], np.nan)  # noqa: E712
fy["op_margin"] = np.where(fy["operating_income_same_end"] == True, fy["operating_income"] / fy["revenue"], np.nan)  # noqa: E712
fy["rd_int"] = np.where(fy["rd_same_end"] == True, fy["rd"] / fy["revenue"], np.nan)  # noqa: E712
fy["capex_assets"] = fy["capex"] / fy["assets"]
fy["log_rev"] = np.log(fy["revenue"])

# revenue growth within the first filing that reports fiscal year t (same reporting basis)
rv = facts[facts["tag"].isin(REV_TAGS) & facts["form"].isin(["10-K", "10-K/A", "20-F"]) & (facts["unit"] == "USD")].copy()
rv["dur"] = (pd.to_datetime(rv["end"]) - pd.to_datetime(rv["start"])).dt.days
rv = rv[rv["dur"].between(330, 400)]
rv = rv.drop_duplicates(["ticker", "accn", "tag", "end"], keep="last")
growth_rows = []
for r in fy.dropna(subset=["period_end"]).itertuples():
    pe = pd.Timestamp(r.period_end)
    cur = rv[(rv["ticker"] == r.ticker) & (pd.to_datetime(rv["end"]) == pe)].sort_values("filed")
    found = None
    for acc in cur["accn"].unique():
        c_acc = cur[cur["accn"] == acc]
        for tag in REV_TAGS:
            c = c_acc[c_acc["tag"] == tag]
            if c.empty:
                continue
            prv = rv[(rv["accn"] == acc) & (rv["tag"] == tag) & (rv["ticker"] == r.ticker)]
            gap = (pe - pd.to_datetime(prv["end"])).dt.days
            p1 = prv[gap.between(330, 400)]
            p2 = prv[gap.between(700, 770)]
            if not p1.empty:
                found = {"ticker": r.ticker, "fy": r.fy, "rev_growth": c["val"].iloc[0] / p1["val"].iloc[0] - 1,
                         "rev_growth_basis_accn": acc, "rev_growth_tag": tag,
                         "rev_2y_back": p2["val"].iloc[0] if not p2.empty else np.nan, "rev_cur_filing": c["val"].iloc[0]}
                break
        if found:
            break
    if found:
        growth_rows.append(found)
gr = pd.DataFrame(growth_rows)
fy = fy.merge(gr, on=["ticker", "fy"], how="left")
naive = fy.sort_values(["ticker", "fy"]).groupby("ticker")["revenue"].pct_change(fill_method=None)
diff = (fy["rev_growth"] - naive).abs()
audit.append(("firm-years where same-filing growth differs from latest-value growth by >1pp", int((diff > 0.01).sum())))
H["ibm_fy2019_growth_latest_values"] = round(float(naive[(fy["ticker"] == "IBM") & (fy["fy"] == 2019)].iloc[0]), 3)
H["ibm_fy2019_growth_same_filing"] = round(float(fy.loc[(fy["ticker"] == "IBM") & (fy["fy"] == 2019), "rev_growth"].iloc[0]), 3)


def lead(df: pd.DataFrame, col: str, k: int, key: str = "fy") -> pd.Series:
    """Value of `col` in exactly fiscal year t+k for the same firm (NaN when that year is absent)."""
    nxt = df[["ticker", key, col]].copy()
    nxt[key] = nxt[key] - k
    out = df[["ticker", key]].merge(nxt, on=["ticker", key], how="left")
    return out[col].to_numpy()


def add_outcomes(df: pd.DataFrame, key: str = "fy") -> pd.DataFrame:
    df = df.copy()
    for k in (1, 2):
        df[f"capex_int_t{k}"] = lead(df, "capex_int", k, key)
        df[f"op_margin_t{k}"] = lead(df, "op_margin", k, key)
        df[f"rev_growth_t{k}"] = lead(df, "rev_growth", k, key)
        df[f"out_year_t{k}"] = df[key] + k
    df["capex_int_chg_next"] = df["capex_int_t1"] - df["capex_int"]
    df["op_margin_next"] = df["op_margin_t1"]
    df["rev_growth_next"] = df["rev_growth_t1"]
    df["capex_int_chg_2y"] = df["capex_int_t2"] - df["capex_int"]
    df["op_margin_2y"] = df["op_margin_t2"]
    # two-year cumulative revenue growth on the basis of the filing that first reports t+2
    rb = df[["ticker", key, "rev_cur_filing", "rev_2y_back"]].copy()
    rb[key] = rb[key] - 2
    rb = df[["ticker", key]].merge(rb, on=["ticker", key], how="left")
    df["rev_growth_2y"] = (rb["rev_cur_filing"] / rb["rev_2y_back"] - 1).to_numpy()
    return df


fy = add_outcomes(fy)
# compare with the grouped-shift construction used earlier
srt = fy.sort_values(["ticker", "fy"])
shift_next = srt.groupby("ticker")["op_margin"].shift(-1)
gap_next = srt.groupby("ticker")["fy"].shift(-1) - srt["fy"]
audit.append(("firm-years where grouped shift would pair non-consecutive years", int((gap_next > 1).sum())))
audit.append(("firm-years 2017-2025 in SEC panel", int(fy["fy"].between(2017, 2025).sum())))
save(pd.DataFrame(audit, columns=["check", "value"]), "audit-sec-panel.csv")
save(fy, "sec-firm-year-panel-corrected.csv")
H["sec_firm_years_2017_2025"] = int(fy["fy"].between(2017, 2025).sum())
H["sec_firm_years_all"] = len(fy)

# ===================================================================== B. disclosure measures
tx = pd.read_csv(INC / "company-reports/sec-annual-report-text-metrics.csv")
H["reports"] = len(tx)
H["report_firms"] = tx["ticker"].nunique()
H["report_words"] = int(tx["word_count"].sum())
tx["fy"] = fiscal_year(tx["report_date"])
tx["cy"] = pd.to_datetime(tx["report_date"]).dt.year
H["report_dup_ticker_fy"] = int(tx.duplicated(["ticker", "fy"]).sum())
per = lambda c: tx[c] / tx["word_count"] * 1e4  # noqa: E731
tx["ai_core"] = per("artificial_intelligence") + per("machine_learning")
tx["ai_broad"] = tx["ai_core"] + per("generative_ai") + per("ai_infrastructure") + per("ai_investment")
tx["ai_broad_x_gen"] = tx["ai_core"] + per("ai_infrastructure") + per("ai_investment")
tx["ai_compound"] = per("generative_ai") + per("ai_infrastructure") + per("ai_investment")
tx["ai_broad_log"] = np.log1p(tx["ai_broad"])
cov = tx.groupby("fy").agg(reports=("ticker", "size"), firms=("ticker", "nunique"),
                           words=("word_count", "sum"),
                           ai_broad_median=("ai_broad", "median"), ai_core_median=("ai_core", "median"),
                           ai_compound_median=("ai_compound", "median")).reset_index()
save(cov.round(3), "disclosure-coverage-by-fy.csv")
H["report_fy_min"], H["report_fy_max"] = int(tx["fy"].min()), int(tx["fy"].max())
H["reports_fy2020"] = int((tx["fy"] == 2020).sum())
H["reports_fy2026"] = int((tx["fy"] == 2026).sum())
H["reports_fy2021_2025"] = int(tx["fy"].between(2021, 2025).sum())
H["reports_with_any_ai_term"] = int((tx[["artificial_intelligence", "generative_ai", "machine_learning", "ai_infrastructure", "ai_investment"]].sum(axis=1) > 0).sum())
# share of broad matches from compound terms (where the bare abbreviation "AI" is captured)
raw = tx[["artificial_intelligence", "machine_learning", "generative_ai", "ai_infrastructure", "ai_investment"]]
H["share_broad_matches_compound_terms_fy2021"] = round(raw[tx["fy"] == 2021][["generative_ai", "ai_infrastructure", "ai_investment"]].sum().sum() / raw[tx["fy"] == 2021].sum().sum(), 3)
H["share_broad_matches_compound_terms_fy2025"] = round(raw[tx["fy"] == 2025][["generative_ai", "ai_infrastructure", "ai_investment"]].sum().sum() / raw[tx["fy"] == 2025].sum().sum(), 3)

# report date must coincide with the financial period end used for the merge
chk = tx[["ticker", "fy", "report_date"]].merge(fy[["ticker", "fy", "period_end"]], on=["ticker", "fy"], how="left")
H["reports_matching_fin_period_end"] = int((chk["report_date"] == chk["period_end"]).sum())
H["reports_with_fin_record"] = int(chk["period_end"].notna().sum())
H["reports_fin_end_mismatch_days_max"] = int((pd.to_datetime(chk["report_date"]) - pd.to_datetime(chk["period_end"])).dt.days.abs().max())

# balanced FY2021-FY2025 disclosure change (all firms with both reports)
for meas in ("ai_broad", "ai_core", "ai_compound"):
    b = tx[tx["fy"].isin([2021, 2025])].pivot_table(index="ticker", columns="fy", values=meas).dropna()
    H[f"disc_2021_2025_firms_{meas}"] = len(b)
    H[f"disc_2021_2025_increase_{meas}"] = int((b[2025] > b[2021]).sum())
    H[f"disc_2021_2025_median21_{meas}"] = round(b[2021].median(), 2)
    H[f"disc_2021_2025_median25_{meas}"] = round(b[2025].median(), 2)

# ---------------------------------------------------- contextual validity check of locators
loc = pd.read_csv(INC / "company-reports/ai-filing-locators.csv")
H["locators"] = len(loc)
H["locator_firms"] = loc["ticker"].nunique()
H["locator_reports_distinct"] = int(loc[["ticker", "report_date"]].drop_duplicates().shape[0])
# Primary coding, assigned by reading each excerpt (one excerpt per report): P product or
# offering; R risk or uncertainty; C resource commitment (spend, investment, assets);
# X market context, definition or glossary. Commitments are split into planned (Cp) and
# implemented or existing (Ci). INT flags explicit internal use of AI by the firm.
CODES = ("Cp Cp Ci Cp X X P P P R "      # 0-9
         "R R P P Ci Ci P R P P "        # 10-19
         "P P Cp P X X X P R R "         # 20-29
         "P P R R R R P P P P "          # 30-39
         "P P X R P P P P P P "          # 40-49
         "P X P R P X Ci P P R "         # 50-59
         "R P P P P R Cp Cp Cp P "       # 60-69
         "Cp X X P P R R R R R "         # 70-79
         "R X P P P P P R R R "          # 80-89
         "P P X P P R R R R R "          # 90-99
         "R R P P X P P").split()       # 100-106
assert len(CODES) == len(loc), (len(CODES), len(loc))
INTERNAL = {66, 67, 68, 95, 96, 97, 98, 99}
loc["code_manual"] = CODES
loc["internal_use_flag"] = loc.index.isin(INTERNAL)
loc["fy"] = fiscal_year(loc["report_date"])


def rule_code(s: str) -> str:
    s = s.lower()
    if any(k in s for k in ("invest", "capital", "years leasehold", " to 30 years", "new stores")):
        return "C"
    if any(k in s for k in ("risk", "may ", "could", "threat", "challenge", "regulat", "obligation", "reluctance",
                            "constraints", "infringement", "losing", "safety")):
        return "R"
    if any(k in s for k in ("offer", "platform", "product", "solution", "designed", "enable", "deliver",
                            "workload", "customers access", "expertise", "provide", "technolog")):
        return "P"
    return "X"


loc["code_rule"] = loc["short_source_locator"].astype(str).map(rule_code)
loc["code_manual_4"] = loc["code_manual"].str[0]
agree = (loc["code_rule"] == loc["code_manual_4"]).mean()
cats = ["P", "R", "C", "X"]
po = agree
pe_ = sum((loc["code_rule"] == c).mean() * (loc["code_manual_4"] == c).mean() for c in cats)
H["locator_rule_manual_agreement"] = round(agree, 3)
H["locator_rule_manual_kappa"] = round((po - pe_) / (1 - pe_), 3)
for c in cats:
    H[f"locator_share_{c}"] = round((loc["code_manual_4"] == c).mean(), 3)
    H[f"locator_n_{c}"] = int((loc["code_manual_4"] == c).sum())
H["locator_n_Cp"] = int((loc["code_manual"] == "Cp").sum())
H["locator_n_Ci"] = int((loc["code_manual"] == "Ci").sum())
H["locator_n_internal"] = int(loc["internal_use_flag"].sum())
early = loc[loc["fy"] <= 2022]
late = loc[loc["fy"] >= 2024]
for c in cats:
    H[f"locator_share_{c}_fy2020_22"] = round((early["code_manual_4"] == c).mean(), 3)
    H[f"locator_share_{c}_fy2024_26"] = round((late["code_manual_4"] == c).mean(), 3)
H["locator_n_fy2020_22"], H["locator_n_fy2024_26"] = len(early), len(late)
# verbatim repetition of the same excerpt across consecutive reports of a firm (boilerplate)
loc = loc.sort_values(["ticker", "report_date"])
loc["same_as_prior"] = loc.groupby("ticker")["short_source_locator"].shift(1) == loc["short_source_locator"]
H["locator_repeated_verbatim"] = int(loc["same_as_prior"].sum())
H["locator_with_prior"] = int(loc.groupby("ticker").cumcount().gt(0).sum())
save(loc.drop(columns=["sha256"]), "locator-context-coding.csv")
lt = loc.groupby(["code_manual_4"]).size().rename("excerpts").reset_index()
save(lt, "locator-context-summary.csv")

# ===================================================================== C. merge
KEEP = ["ticker", "fy", "cy", "ai_broad", "ai_core", "ai_broad_x_gen", "ai_compound", "ai_broad_log", "word_count"]
m_all = tx[KEEP].merge(fy.drop(columns=["cy"]), on=["ticker", "fy"], how="inner")
H["merged_firm_years_all"] = len(m_all)
save(m_all, "disclosure-financial-merged-corrected.csv")
H["fy2026_outcomes_firms"] = ", ".join(sorted(m_all.loc[(m_all["fy"] == 2025) & m_all["op_margin_next"].notna(), "ticker"]))


def cap(df: pd.DataFrame, cols: list[str], last: int = LAST_OUTCOME_FY, k_map: dict | None = None) -> pd.DataFrame:
    """Blank outcomes observed after the last outcome fiscal year (consistent window)."""
    df = df.copy()
    for c in cols:
        k = 2 if c.endswith("_2y") else 1
        df.loc[df["fy"] + k > last, c] = np.nan
    return df


Y1 = ["capex_int_chg_next", "op_margin_next", "rev_growth_next"]
Y2 = ["capex_int_chg_2y", "op_margin_2y", "rev_growth_2y"]
m = cap(m_all, Y1 + Y2)

# ===================================================================== D. matched-firm comparison FY2022-FY2025
w = m_all[m_all["fy"].isin([2022, 2025])].pivot_table(
    index="ticker", columns="fy", values=["ai_broad", "ai_core", "ai_compound", "capex_int", "capex", "revenue", "assets", "rd_int", "capex_assets"])
need = [("ai_broad", 2022), ("ai_broad", 2025), ("capex_int", 2022), ("capex_int", 2025)]
w = w.dropna(subset=need)
mt = pd.DataFrame(index=w.index)
mt["d_broad"] = w[("ai_broad", 2025)] - w[("ai_broad", 2022)]
mt["d_core"] = w[("ai_core", 2025)] - w[("ai_core", 2022)]
mt["d_compound"] = w[("ai_compound", 2025)] - w[("ai_compound", 2022)]
mt["capex_int_2022"] = w[("capex_int", 2022)] * 100
mt["capex_int_2025"] = w[("capex_int", 2025)] * 100
mt["d_capex_pp"] = mt["capex_int_2025"] - mt["capex_int_2022"]
mt["capex_growth"] = w[("capex", 2025)] / w[("capex", 2022)] - 1
mt["revenue_growth"] = w[("revenue", 2025)] / w[("revenue", 2022)] - 1
mt["d_capex_pp_rev_fixed"] = (w[("capex", 2025)] - w[("capex", 2022)]) / w[("revenue", 2022)] * 100   # numerator effect
mt["denominator_effect_pp"] = mt["d_capex_pp"] - mt["d_capex_pp_rev_fixed"]
mt["d_capex_assets_pp"] = (w[("capex_assets", 2025)] - w[("capex_assets", 2022)]) * 100
mt["d_rd_int_pp"] = (w[("rd_int", 2025)] - w[("rd_int", 2022)]) * 100
mt = mt.reset_index().sort_values("d_capex_pp", ascending=False)
save(mt.round(4), "matched-firms-fy2022-fy2025.csv")
n = len(mt)
H["matched_firms"] = n
H["matched_firm_list"] = ", ".join(mt["ticker"])
H["matched_broad_up"] = int((mt["d_broad"] > 0).sum())
H["matched_core_up"] = int((mt["d_core"] > 0).sum())
H["matched_compound_up"] = int((mt["d_compound"] > 0).sum())
H["matched_broad_median_2022"] = round(float(w[("ai_broad", 2022)].median()), 2)
H["matched_broad_median_2025"] = round(float(w[("ai_broad", 2025)].median()), 2)
H["matched_core_median_2022"] = round(float(w[("ai_core", 2022)].median()), 2)
H["matched_core_median_2025"] = round(float(w[("ai_core", 2025)].median()), 2)
H["matched_capex_median_2022"] = round(mt["capex_int_2022"].median(), 2)
H["matched_capex_median_2025"] = round(mt["capex_int_2025"].median(), 2)
H["matched_capex_median_change_pp"] = round(mt["d_capex_pp"].median(), 2)
thr = []
for lab, mask in [("any increase", mt["d_capex_pp"] > 0), ("increase > 2 pp", mt["d_capex_pp"] > 2),
                  ("increase > 5 pp", mt["d_capex_pp"] > 5), ("decrease", mt["d_capex_pp"] < 0),
                  ("decrease > 2 pp", mt["d_capex_pp"] < -2), ("absolute change > 2 pp", mt["d_capex_pp"].abs() > 2),
                  ("absolute change > 5 pp", mt["d_capex_pp"].abs() > 5),
                  ("capex growth above revenue growth", mt["capex_growth"] > mt["revenue_growth"]),
                  ("capex at least doubled", mt["capex_growth"] >= 1.0),
                  ("capex-to-assets increase > 2 pp", mt["d_capex_assets_pp"] > 2),
                  ("capex increase > 2 pp with revenue held at FY2022", mt["d_capex_pp_rev_fixed"] > 2),
                  ("capex increase > 5 pp with revenue held at FY2022", mt["d_capex_pp_rev_fixed"] > 5),
                  ("R&D intensity increase > 2 pp", mt["d_rd_int_pp"] > 2),
                  ("R&D intensity decrease", mt["d_rd_int_pp"] < 0)]:
    valid = mask.notna()
    thr.append({"indicator": lab, "firms": int(mask.sum()), "of": n if lab[:3] != "R&D" else int(mt["d_rd_int_pp"].notna().sum()),
                "tickers": ", ".join(mt.loc[mask.fillna(False), "ticker"])})
thr = pd.DataFrame(thr)
save(thr, "matched-firms-threshold-sensitivity.csv")
for r in thr.itertuples():
    H[f"matched_{r.indicator}"] = f"{r.firms}/{r.of}"
H["matched_rd_available"] = int(mt["d_rd_int_pp"].notna().sum())


def perm_spearman(x, y, reps=200_000):
    x, y = np.asarray(x, float), np.asarray(y, float)
    rho = stats.spearmanr(x, y).statistic
    rx, ry = stats.rankdata(x), stats.rankdata(y)
    sims = np.empty(reps)
    for i in range(reps):
        sims[i] = np.corrcoef(rx, RNG.permutation(ry))[0, 1]
    p = (np.sum(np.abs(sims) >= abs(rho) - 1e-12) + 1) / (reps + 1)
    bs = []
    idx = np.arange(len(x))
    for _ in range(5000):
        s = RNG.choice(idx, len(idx), replace=True)
        if len(np.unique(x[s])) > 2 and len(np.unique(y[s])) > 2:
            bs.append(stats.spearmanr(x[s], y[s]).statistic)
    return rho, p, np.nanpercentile(bs, 2.5), np.nanpercentile(bs, 97.5)


sp = []
for xv, yv in [("d_broad", "d_capex_pp"), ("d_core", "d_capex_pp"), ("d_compound", "d_capex_pp"),
               ("d_broad", "d_capex_pp_rev_fixed"), ("d_broad", "capex_growth"), ("d_broad", "d_capex_assets_pp")]:
    d = mt.dropna(subset=[xv, yv])
    rho, p, lo, hi = perm_spearman(d[xv], d[yv])
    sp.append({"x": xv, "y": yv, "n": len(d), "rho": round(rho, 3), "perm_p": round(p, 3), "boot_lo": round(lo, 2), "boot_hi": round(hi, 2)})
sp = pd.DataFrame(sp)
save(sp, "matched-firms-rank-correlations.csv")
H["matched_rho_broad_capex"] = sp.iloc[0]["rho"]
H["matched_rho_broad_capex_p"] = sp.iloc[0]["perm_p"]
H["matched_rho_broad_capex_ci"] = f"{sp.iloc[0]['boot_lo']} to {sp.iloc[0]['boot_hi']}"
H["matched_rho_core_capex"] = sp.iloc[1]["rho"]
H["matched_rho_core_capex_p"] = sp.iloc[1]["perm_p"]

# ===================================================================== E. fixed-effects estimates


def fe_design(d: pd.DataFrame, year_col: str = "fy", controls: tuple = ()):
    Dm = pd.get_dummies(d["ticker"], drop_first=False, dtype=float)
    Ym = pd.get_dummies(d[year_col], drop_first=True, dtype=float)
    Z = pd.concat([Dm, Ym] + [d[[c]] for c in controls], axis=1).to_numpy(float)
    return Z


def wild_fe(d: pd.DataFrame, y: str, x: str, year_col="fy", controls=(), B=9999):
    """FE estimate with CR1 SE, t(G-1) inference and WCR bootstrap (Webb weights)."""
    yv = d[y].to_numpy(float)
    xv = d[x].to_numpy(float)
    Z = fe_design(d, year_col, controls)
    Q, _ = np.linalg.qr(Z)
    MZ = lambda v: v - Q @ (Q.T @ v)  # noqa: E731
    xt, yt = MZ(xv), MZ(yv)
    sxx = xt @ xt
    beta = (xt @ yt) / sxx
    e = yt - beta * xt
    g = d["ticker"].to_numpy()
    groups = np.unique(g)
    G, N = len(groups), len(d)
    K = np.linalg.matrix_rank(Z) + 1
    idx = [np.where(g == k)[0] for k in groups]
    c = G / (G - 1) * (N - 1) / (N - K)

    def se_of(xt_, e_):
        s = sum((xt_[i] @ e_[i]) ** 2 for i in idx)
        return np.sqrt(c * s) / sxx

    se = se_of(xt, e)
    t = beta / se
    tcrit = stats.t.ppf(0.975, G - 1)
    webb = np.array([-np.sqrt(1.5), -1, -np.sqrt(0.5), np.sqrt(0.5), 1, np.sqrt(1.5)])
    W = RNG.choice(webb, size=(B, G))

    def boot_p(b0):
        u0 = yt - b0 * xt
        t0 = (beta - b0) / se
        cnt = 0
        for b in range(B):
            wobs = np.empty(N)
            for j, i in enumerate(idx):
                wobs[i] = W[b, j]
            ys = b0 * xt + MZ(u0 * wobs)
            bs = (xt @ ys) / sxx
            es = ys - bs * xt
            ts = (bs - b0) / se_of(xt, es)
            cnt += abs(ts) >= abs(t0)
        return (cnt + 1) / (B + 1)

    p_wild = boot_p(0.0)
    # interval by test inversion on a grid (coarser bootstrap for speed)
    grid = np.linspace(beta - 10 * se, beta + 10 * se, 81)
    Bsave = B
    keep = []
    for b0 in grid:
        u0 = yt - b0 * xt
        t0 = (beta - b0) / se
        cnt = 0
        for b in range(999):
            wobs = np.empty(N)
            for j, i in enumerate(idx):
                wobs[i] = W[b, j]
            ys = b0 * xt + MZ(u0 * wobs)
            bs = (xt @ ys) / sxx
            ts = (bs - b0) / se_of(xt, ys - bs * xt)
            cnt += abs(ts) >= abs(t0)
        keep.append((cnt + 1) / 1000 > 0.05)
    keep = np.array(keep)
    wlo, whi = (grid[keep].min(), grid[keep].max()) if keep.any() else (np.nan, np.nan)
    return {"coef": beta, "se_cr1": se, "t": t, "p_t_G1": 2 * stats.t.sf(abs(t), G - 1),
            "ci_lo": beta - tcrit * se, "ci_hi": beta + tcrit * se, "p_wild": p_wild,
            "wild_ci_lo": wlo, "wild_ci_hi": whi, "n": N, "firms": G}


def prep(data: pd.DataFrame, y: str, x: str, year_col="fy", controls=()):
    d = data.dropna(subset=[y, x, *controls]).copy()
    d = d[d.groupby("ticker")["ticker"].transform("size") >= 2]          # singletons carry no within-firm information
    d["xs"] = (d[x] - d[x].mean()) / d[x].std(ddof=1)
    return d


def sm_check(d, y, year_col="fy"):
    r = smf.ols(f"{y} ~ xs + C(ticker) + C({year_col})", data=d).fit(cov_type="cluster", cov_kwds={"groups": d["ticker"]})
    return r.params["xs"], r.bse["xs"]


main_rows = []
for y in Y1:
    d = prep(m, y, "ai_broad")
    r = wild_fe(d, y, "xs")
    b_sm, se_sm = sm_check(d, y)
    r.update({"outcome": y, "spec": "principal", "statsmodels_coef": b_sm, "statsmodels_se": se_sm,
              "x_sd": d["ai_broad"].std(ddof=1), "y_sd": d[y].std(ddof=1)})
    # leave-one-firm-out
    loo = []
    for f in d["ticker"].unique():
        dd = prep(m[m["ticker"] != f], y, "ai_broad")
        res = smf.ols(f"{y} ~ xs + C(ticker) + C(fy)", data=dd).fit()
        loo.append((f, res.params["xs"]))
    loo = pd.DataFrame(loo, columns=["dropped", "coef"])
    save(loo, f"loo-{y}.csv")
    r["loo_min"], r["loo_max"] = loo["coef"].min(), loo["coef"].max()
    r["loo_min_firm"] = loo.loc[loo["coef"].idxmin(), "dropped"]
    r["loo_max_firm"] = loo.loc[loo["coef"].idxmax(), "dropped"]
    r["loo_positive"] = int((loo["coef"] > 0).sum())
    r["loo_total"] = len(loo)
    # within-firm variation in the regressor and outcome
    xd = d["xs"] - d.groupby("ticker")["xs"].transform("mean")
    r["x_within_share"] = (xd ** 2).sum() / ((d["xs"] - d["xs"].mean()) ** 2).sum()
    yd = d[y] - d.groupby("ticker")[y].transform("mean")
    r["y_within_share"] = (yd ** 2).sum() / ((d[y] - d[y].mean()) ** 2).sum()
    r["years"] = f"{int(d['fy'].min())}-{int(d['fy'].max())}"
    r["obs_per_firm_median"] = d.groupby("ticker").size().median()
    main_rows.append(r)
main = pd.DataFrame(main_rows)
save(main.round(5), "fe-principal-estimates.csv")
for r in main.itertuples():
    H[f"fe_{r.outcome}"] = f"b={r.coef:.4f} se={r.se_cr1:.4f} ci=[{r.ci_lo:.4f},{r.ci_hi:.4f}] p={r.p_t_G1:.3f} pw={r.p_wild:.3f} wci=[{r.wild_ci_lo:.4f},{r.wild_ci_hi:.4f}] n={r.n} G={r.firms}"

# descriptive statistics on the principal estimation samples
desc_vars = {"ai_broad": "Broad AI disclosure (per 10,000 words)", "ai_core": "Core AI disclosure (per 10,000 words)",
             "capex_int": "Capex intensity", "op_margin": "Operating margin", "rev_growth": "Revenue growth",
             "capex_int_chg_next": "Change in capex intensity, t to t+1", "op_margin_next": "Operating margin, t+1",
             "rev_growth_next": "Revenue growth, t+1", "log_rev": "Log revenue"}
base = m[m["ticker"].isin(pd.concat([prep(m, y, "ai_broad")["ticker"] for y in Y1]).unique())]
base = base[base["fy"] <= LAST_OUTCOME_FY - 1]
dsc = []
for c, lab in desc_vars.items():
    s = base[c].dropna()
    dsc.append({"variable": lab, "n": len(s), "mean": s.mean(), "sd": s.std(), "p25": s.quantile(.25), "median": s.median(), "p75": s.quantile(.75)})
dsc = pd.DataFrame(dsc)
save(dsc.round(4), "descriptives.csv")
corrv = ["ai_broad", "ai_core", "capex_int", "op_margin", "rev_growth", "log_rev"]
save(base[corrv].corr(method="pearson").round(2).reset_index(), "correlations.csv")
H["desc_firm_years"] = len(base)
H["desc_firms"] = base["ticker"].nunique()
# variance decomposition of the regressor
xb = base["ai_broad"].dropna()
H["ai_broad_within_share_desc"] = round(((base["ai_broad"] - base.groupby("ticker")["ai_broad"].transform("mean")) ** 2).sum() / ((xb - xb.mean()) ** 2).sum(), 3)

# ---------------------------------------------------- robustness (each with a stated purpose)
rob = []


def add(spec, purpose, y, data, x="ai_broad", year_col="fy", controls=(), wild=False):
    d = prep(data, y, x, year_col, controls)
    if len(d) < 15 or d["ticker"].nunique() < 6:
        rob.append({"spec": spec, "purpose": purpose, "outcome": y, "n": len(d), "firms": d["ticker"].nunique(), "note": "too few"})
        return
    f = f"{y} ~ xs + C(ticker) + C({year_col})" + "".join(f" + {c}" for c in controls)
    res = smf.ols(f, data=d).fit(cov_type="cluster", cov_kwds={"groups": d["ticker"]})
    G = d["ticker"].nunique()
    se = res.bse["xs"]
    tc = stats.t.ppf(0.975, G - 1)
    rob.append({"spec": spec, "purpose": purpose, "outcome": y, "coef": res.params["xs"], "se": se,
                "ci_lo": res.params["xs"] - tc * se, "ci_hi": res.params["xs"] + tc * se,
                "p_t_G1": 2 * stats.t.sf(abs(res.params["xs"] / se), G - 1), "n": int(res.nobs), "firms": G})


for y in Y1:
    add("Core terms only", "removes compound phrases that may double count", y, m, "ai_core")
    add("Broad excluding generative AI", "removes the term most exposed to double counting", y, m, "ai_broad_x_gen")
    add("log(1 + broad)", "reduces leverage of high-disclosure firm-years", y, m, "ai_broad_log")
    add("Excluding five hyperscalers", "tests dependence on firms with large AI infrastructure programmes", y, m[~m["ticker"].isin(HYPERSCALERS)])
    yc = {"capex_int_chg_next": "capex_int", "op_margin_next": "op_margin", "rev_growth_next": "rev_growth"}[y]
    add("Prior outcome level and size", "adjusts for current performance and scale (Nickell bias noted)", y, m, controls=(yc, "log_rev"))
    mw = m.copy()
    lo_, hi_ = mw[y].quantile([.05, .95])
    mw[y] = mw[y].clip(lo_, hi_)
    add("Outcome winsorised at 5th/95th percentiles", "limits influence of extreme outcomes", y, mw)
    add("FY2026 outcomes included", "uses all outcomes available at the data cut", y, m_all)
# calendar-year mapping rebuilt from period-end dates on both sides
fyc = fy.drop(columns=[c for c in fy.columns if c.startswith(("capex_int_t", "op_margin_t", "rev_growth_t", "out_year_t"))] +
              ["capex_int_chg_next", "op_margin_next", "rev_growth_next", "capex_int_chg_2y", "op_margin_2y", "rev_growth_2y"])
fyc = fyc.drop(columns=["fy"]).rename(columns={"cy": "fy"})
H["calendar_dup_firm_years"] = int(fyc.duplicated(["ticker", "fy"]).sum())
fyc = add_outcomes(fyc)
txc = tx[KEEP].drop(columns=["fy"]).rename(columns={"cy": "fy"})
mc = txc.merge(fyc, on=["ticker", "fy"], how="inner")
H["calendar_merged_firm_years"] = len(mc)
mc = cap(mc, Y1 + Y2)
for y in Y1:
    add("Calendar-year mapping of both sides", "tests sensitivity to the fiscal-year convention", y, mc)
for y in Y2:
    add("Two-year horizon (t+2)", "allows for slower conversion into outcomes", y, m)
rob = pd.DataFrame(rob)
save(rob.round(5), "fe-robustness.csv")

# pooled rank correlations: descriptive, with firm-cluster bootstrap intervals
pc = []
for y in Y1:
    d = m.dropna(subset=[y, "ai_broad"])
    rho = stats.spearmanr(d["ai_broad"], d[y]).statistic
    firms = d["ticker"].unique()
    bs = []
    for _ in range(2000):
        pick = RNG.choice(firms, len(firms), replace=True)
        dd = pd.concat([d[d["ticker"] == f] for f in pick])
        bs.append(stats.spearmanr(dd["ai_broad"], dd[y]).statistic)
    pc.append({"outcome": y, "n": len(d), "firms": len(firms), "rho": round(rho, 3),
               "cluster_boot_lo": round(np.percentile(bs, 2.5), 3), "cluster_boot_hi": round(np.percentile(bs, 97.5), 3)})
save(pd.DataFrame(pc), "pooled-rank-correlations-descriptive.csv")

# ===================================================================== F. JRC Scoreboard: superiority and stability
j = cat(D / "corporate/jrc-rd-panel/*.csv")
H["jrc_rows"] = len(j)
H["jrc_companies"] = j["company"].nunique()
H["jrc_dup_company_year"] = int(j.duplicated(["company", "year"]).sum())
j = j.drop_duplicates(["company", "year"], keep="last")
j = j[(j["rnd_eur"] > 0) & (j["netsales_eur"] > 0) & j["icb3_short"].notna() & j["profit_eur"].notna()].copy()
j["rd_int"] = j["rnd_eur"] / j["netsales_eur"]
j["margin"] = j["profit_eur"] / j["netsales_eur"]
for c in ("rd_int", "margin"):
    lo = j.groupby("year")[c].transform(lambda s: s.quantile(0.01))
    hi = j.groupby("year")[c].transform(lambda s: s.quantile(0.99))
    j[c] = j[c].clip(lo, hi)
j = j[j["rd_int"] <= 1.0]
H["jrc_analysis_firm_years"] = len(j)
H["jrc_analysis_companies"] = j["company"].nunique()
H["jrc_years"] = f"{int(j['year'].min())}-{int(j['year'].max())}"
j["rel_margin"] = j["margin"] - j.groupby(["icb3_short", "year"])["margin"].transform("median")
j["sales_growth"] = np.nan
prev = j[["company", "year", "netsales_eur"]].copy()
prev["year"] += 1
j = j.merge(prev.rename(columns={"netsales_eur": "sales_prev"}), on=["company", "year"], how="left")
j["sales_growth"] = j["netsales_eur"] / j["sales_prev"] - 1
j["top_q_rel"] = j.groupby(["icb3_short", "year"])["rel_margin"].transform(lambda s: s.rank(pct=True)) > 0.75
key = j.set_index(["company", "year"])


def window(h: int, first: int, last: int) -> pd.DataFrame:
    base = j[(j["year"] >= first) & (j["year"] <= last)].copy()
    cell = base.groupby(["icb3_short", "year"])["company"].transform("size")
    base = base[cell >= 20].copy()
    base["q_int"] = base.groupby(["icb3_short", "year"])["rd_int"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False) + 1)
    base["q_lvl"] = base.groupby(["icb3_short", "year"])["rnd_eur"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False) + 1)
    fut = []
    for k in range(1, h + 1):
        f = j[["company", "year", "margin", "rel_margin", "sales_growth", "top_q_rel"]].copy()
        f["year"] -= k
        f = f.rename(columns={c: f"{c}_{k}" for c in ("margin", "rel_margin", "sales_growth", "top_q_rel")})
        fut.append(f)
    for f in fut:
        base = base.merge(f, on=["company", "year"], how="left")
    mcols = [f"margin_{k}" for k in range(1, h + 1)]
    base["complete"] = base[mcols].notna().all(axis=1)
    base["mean_rel_margin"] = base[[f"rel_margin_{k}" for k in range(1, h + 1)]].mean(axis=1)
    base["margin_sd"] = base[mcols].std(axis=1, ddof=1)
    base["loss_years_share"] = (base[mcols] < 0).sum(axis=1) / h
    base["any_loss"] = (base[mcols] < 0).any(axis=1)
    base["min_margin"] = base[mcols].min(axis=1)
    base["worst_sales_growth"] = base[[f"sales_growth_{k}" for k in range(1, h + 1)]].min(axis=1)
    base["top_q_at_h"] = base[f"top_q_rel_{h}"]
    return base


def cluster_diff(g: pd.DataFrame, col: str, stat="mean", reps=300, qcol="q_int"):
    """Q5 minus Q1 difference with a firm-cluster bootstrap interval."""
    g = g[g[qcol].isin([1, 5]) & g[col].notna()].copy()
    g["q_int"] = g[qcol]
    f = np.median if stat == "median" else np.mean
    vals, qs = g[col].to_numpy(float), g["q_int"].to_numpy()
    est = f(vals[qs == 5]) - f(vals[qs == 1])
    codes, firms = pd.factorize(g["company"])
    order = np.argsort(codes, kind="stable")
    starts = np.searchsorted(codes[order], np.arange(len(firms)))
    ends_ = np.append(starts[1:], len(order))
    bs = []
    for _ in range(reps):
        pick = RNG.integers(0, len(firms), len(firms))
        ix = np.concatenate([order[starts[p]:ends_[p]] for p in pick])
        v, q = vals[ix], qs[ix]
        bs.append(f(v[q == 5]) - f(v[q == 1]))
    return est, np.percentile(bs, 2.5), np.percentile(bs, 97.5)


jrows, jdiff = [], []
for h, first, last in ((3, 2005, 2020), (5, 2005, 2018)):
    wdf = window(h, first, last)
    H[f"jrc_h{h}_base_firm_years"] = len(wdf)
    H[f"jrc_h{h}_complete_firm_years"] = int(wdf["complete"].sum())
    H[f"jrc_h{h}_complete_companies"] = wdf.loc[wdf["complete"], "company"].nunique()
    for q, g in wdf.groupby("q_int"):
        c = g[g["complete"]]
        top = c[c["top_q_rel"]]
        jrows.append({"horizon": h, "rd_int_quintile": int(q), "firm_years": len(g), "share_complete": g["complete"].mean(),
                      "median_rel_margin": c["mean_rel_margin"].median(), "median_margin_sd": c["margin_sd"].median(),
                      "share_years_loss": c["loss_years_share"].mean(), "share_any_loss": c["any_loss"].mean(),
                      "median_min_margin": c["min_margin"].median(), "median_worst_sales_growth": c["worst_sales_growth"].median(),
                      "persistence_top_quartile": top["top_q_at_h"].mean() if len(top) else np.nan, "n_top_at_t": len(top)})
    c = wdf[wdf["complete"]].copy()
    c["top_persist"] = np.where(c["top_q_rel"], c["top_q_at_h"].astype(float), np.nan)
    for col, stat, lab in (("mean_rel_margin", "median", "Sector-relative margin (median)"),
                           ("margin_sd", "median", "Margin volatility, SD (median)"),
                           ("any_loss", "mean", "Any loss year (share)"),
                           ("min_margin", "median", "Lowest margin in window (median)"),
                           ("worst_sales_growth", "median", "Worst annual sales growth (median)"),
                           ("top_persist", "mean", "Top-quartile persistence (share)")):
        c2 = c.copy()
        c2[col] = c2[col].astype(float)
        for qcol, basis in (("q_int", "R&D intensity"), ("q_lvl", "R&D expenditure")):
            est, lo, hi = cluster_diff(c2, col, stat, qcol=qcol)
            jdiff.append({"horizon": h, "basis": basis, "measure": lab, "q5_minus_q1": est, "boot_lo": lo, "boot_hi": hi})
    gq = wdf.groupby("q_int")["complete"].mean()
    H[f"jrc_h{h}_share_complete_q1"] = round(gq.loc[1], 3)
    H[f"jrc_h{h}_share_complete_q5"] = round(gq.loc[5], 3)
jq = pd.DataFrame(jrows)
save(jq.round(4), "jrc-quintile-stability.csv")
jd = pd.DataFrame(jdiff)
save(jd.round(4), "jrc-q5-minus-q1.csv")

# ===================================================================== G. Epoch AI
e = pd.read_csv(D / "AI capability/epoch-all-ai-models.csv", low_memory=False)
H["epoch_records"] = len(e)
e["year"] = pd.to_datetime(e["Publication date"], errors="coerce").dt.year
e["flop"] = pd.to_numeric(e["Training compute (FLOP)"], errors="coerce")
H["epoch_with_compute"] = int(e["flop"].notna().sum())
ab = e[e["flop"] >= 1e23].copy()
ab["org"] = ab["Organization"].astype(str).str.split(",").str[0].str.strip()
rows = []
seen: set = set()
for y in range(2018, int(e["year"].max()) + 1):
    yy = ab[ab["year"] == y]
    seen |= set(yy["org"])
    allc = e[(e["year"] == y) & e["flop"].notna()]
    rows.append({"year": y, "models_ge_1e23": len(yy), "orgs_ge_1e23_in_year": yy["org"].nunique(),
                 "cumulative_orgs_ge_1e23": len(seen), "max_flop": allc["flop"].max() if len(allc) else np.nan,
                 "models_with_compute": len(allc),
                 "open_weights_ge_1e23": int(yy["Model accessibility"].astype(str).str.contains("Open weights", case=False).sum())})
ep = pd.DataFrame(rows)
ep["max_over_threshold"] = ep["max_flop"] / 1e23
save(ep, "epoch-threshold-series.csv")
for y in (2020, 2023, 2025):
    r = ep[ep["year"] == y].iloc[0]
    H[f"epoch_{y}_cum_orgs"] = int(r["cumulative_orgs_ge_1e23"])
    H[f"epoch_{y}_models_ge"] = int(r["models_ge_1e23"])
    H[f"epoch_{y}_max_flop"] = f"{r['max_flop']:.2e}"
    H[f"epoch_{y}_open_weights_ge"] = int(r["open_weights_ge_1e23"])
H["epoch_last_year"] = int(ep["year"].max())
H["epoch_last_year_partial_note"] = str(e["Publication date"].max())

# ===================================================================== H. aggregate and announced investment
corp = pd.read_csv(INC / "investment/corporate-investment-in-artificial-intelligence.csv")
corp.columns = ["type", "year", "usd2021"]
ct = corp.pivot(index="year", columns="type", values="usd2021")
parts = [c for c in ct.columns if c != "Total"]
H["corp_types"] = ", ".join(parts)
H["corp_components_match_total"] = bool(np.allclose(ct[parts].sum(axis=1), ct["Total"], rtol=0.01))
for y in (2013, 2021, int(ct.index.max())):
    H[f"corp_total_{y}_bn"] = round(ct.loc[y, "Total"] / 1e9, 1)
H["corp_mna_share_last"] = round(ct.loc[ct.index.max(), "Merger/acquisition"] / ct.loc[ct.index.max(), "Total"], 3)
save(ct.reset_index(), "aggregate-corporate-ai-deals.csv")
ann = pd.read_csv(INC / "investment/company-ai-investment-announcements.csv")
H["announcements"] = len(ann)
save(ann.groupby(["status", "investment_class"]).size().reset_index(name="events"), "announcement-classification.csv")
H["ann_status_counts"] = "; ".join(f"{k}: {v}" for k, v in ann["status"].value_counts().items())

# ===================================================================== I. case series (SEC, corrected panel)
cases = ["INTC", "MSFT", "IBM", "KODK", "META"]
cs = fy[fy["ticker"].isin(cases) & fy["fy"].between(2017, 2025)][["ticker", "fy", "revenue", "capex", "rd", "capex_int", "rd_int", "op_margin", "rev_growth"]]
save(cs, "case-series-sec-corrected.csv")
for t in cases:
    g = cs[cs["ticker"] == t].set_index("fy")
    for y in (2021, 2022, 2025):
        if y in g.index:
            H[f"case_{t}_{y}"] = f"capex_int={g.loc[y,'capex_int']:.3f} op_margin={g.loc[y,'op_margin']:.3f} rd_int={g.loc[y,'rd_int']:.3f} rev={g.loc[y,'revenue']/1e9:.1f}bn"

pd.Series(H).to_csv(OUT / "headline-results.csv", header=["value"])
print(pd.Series(H).to_string())
