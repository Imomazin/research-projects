"""Builds the manuscript tables (JSON) from the outputs of ssi-final-analysis.py.

Usage: python ssi-final-tables.py <analysis output folder> <tables.json>
Numeric cells are read from the analysis outputs; text cells are the author's classifications.
"""
from __future__ import annotations

import json
import pathlib
import sys

import pandas as pd

IN = pathlib.Path(sys.argv[1])
H = pd.read_csv(IN / "headline-results.csv", index_col=0)["value"]
M = "−"


def n(x, d=1, pct=False):
    v = float(x) * (100 if pct else 1)
    s = f"{v:,.{d}f}"
    return s.replace("-", M)


def ci(lo, hi, d=1, pct=True):
    return f"{n(lo, d, pct)} to {n(hi, d, pct)}"


T = []

import json as _json
R = _json.loads((IN / "revision-results.json").read_text())
T = []

V = _json.loads((IN / "validation-results.json").read_text())

# ------------------------------------------------------------------ Table 1 (adjacent theories and concepts)
T.append({
    "caption": "Table 1. Strategic superintelligence relative to adjacent theories and concepts",
    "headers": ["Theory or concept", "What it already explains", "What remains less specified for the present question", "Extension or qualification proposed by SSI"],
    "widths": [1600, 2500, 2400, 2526],
    "rows": [
        ["Dynamic capabilities (Teece, 2007; Helfat & Peteraf, 2015)", "Sensing, seizing and reconfiguring as sources of adaptation; managerial cognition as a microfoundation", "Which component limits adaptation when the cost of analysis falls; the separation of judgement from commitment within seizing", "Specifies four components and predicts a shift in their relative importance as analytical access widens"],
        ["Resource-based theory (Barney, 1991; Helfat et al., 2023)", "Advantage from valuable, rare and costly-to-imitate resources; AI as a new context for resources", "How advantage relocates when an analytical input becomes widely available while complements do not", "Constraint migration among rivals with comparable access; persistence of intelligence advantages where data and compute are proprietary (P1)"],
        ["Attention-based view (Ocasio, 1997; Joseph & Ocasio, 2012)", "How structures channel managerial attention to issues and responses", "Effects of a rise in the volume of analysis on attention and decision forums", "Constraint amplification: congestion of fixed decision capacity by additional output (P2)"],
        ["Resource allocation and commitment (Bower, 1970; Burgelman, 1994; Ghemawat, 1991; Helfat & Maritan, 2024)", "Why allocation processes shape strategy and why irreversible commitments create advantage and risk", "Why firms with similar analytical access commit differently; the role of challenge separated from authority", "Commitment divergence explained by effective authority and independent challenge (P3)"],
        ["Escalation, real options and organisational learning (Staw, 1981; Klingebiel & Adner, 2015; Balasubramanian et al., 2022)", "Persistence after sunk costs; staged allocation; effects of automation on learning", "Distinguishing justified persistence from escalation when analysis improves faster than review", "Recalibration judged by the fit between evidence and response, with criteria set before commitment (P4)"],
        ["Strategic cognition and strategic agility (Csaszar et al., 2024; Doz & Kosonen, 2010)", "Representation, search and foresight; sensitivity, leadership unity and resource fluidity", "The organisational step from improved representation to resources; its review over time", "Links cognition to commitment and revision through distinct but interdependent components (P5)"],
        ["Organisational intelligence (Glynn, 1996)", "An organisation's capacity to process, interpret and act on information", "Comparative predictions about which capability matters as analysis diffuses", "Narrower construct with comparative predictions"],
        ["Organisational ambidexterity (O'Reilly & Tushman, 2013; Enang & Rudd, 2024)", "Balancing exploration and exploitation across units or over time", "Conversion and revision of commitments within either mode", "Applies within exploratory and exploitative commitments alike"],
        ["Human and AI complementarity (Raisch & Fomina, 2025; Dell'Acqua et al., 2026a)", "How human and AI contributions combine in tasks and teams", "Whether task-level gains change firm-level commitments", "Moves the question from task outputs to organisational commitment; task evidence is not treated as firm-level evidence"],
        ["AI delegation and organisation design (Puranam, 2021; Csaszar et al., 2026)", "Which cognitive tasks are delegated to AI, under which conditions, with which oversight and accountability", "Organisational differences in exercising the commitment authority that humans retain; post-commitment revision", "Treats retained human authorisation and its later review as a capability that varies across firms"],
        ["Artificial superintelligence and general intelligence (Bostrom, 2014)", "Machine intellects matching or exceeding human cognitive performance", "Not concerned with organisational conversion", "No overlap beyond terminology; SSI makes no claim about machine or human cognitive power"],
    ],
    "note": "Note: Entries summarise the arguments of the sources cited as examined for this study (Appendix C and the replication package give the verification status of each source). Source: author's conceptual analysis.",
})

# ------------------------------------------------------------------ Table 2 (construct specification)
T.append({
    "caption": "Table 2. Specification of the SSI construct and its separation from outcomes",
    "headers": ["Element", "Intelligence capability", "Strategic judgement", "Strategic commitment", "Strategic recalibration"],
    "widths": [1350, 1900, 1900, 1900, 1976],
    "rows": [
        ["Definition", "Acquiring, validating and integrating information into evidence bearing on strategic choices", "Deciding which evidence matters for which choice and weighing alternatives against goals", "Allocating or withdrawing consequential, partly irreversible resources in support of a choice", "Revising or deliberately maintaining an existing commitment in response to evidence on its premises"],
        ["Kind of interpretation or action", "Evidential: what is likely and with what confidence", "Evaluative: what matters and what should be done", "Approval on prior evidence at a decision point", "Review of evidence arriving after resources are sunk"],
        ["Distinguishing test", "Units with the same priorities but different evidence differ here", "Units with the same evidence but different priorities differ here", "Announcement or intention without opportunity cost is excluded", "Withdrawal without evidence on the premise is excluded; justified persistence is included"],
        ["Proposed antecedents", "Proprietary data, validation routines, analytical staff", "Decision forums, attention structures, managerial cognition", "Decision rights, redeployability, financing, allocation routines", "Review criteria set in advance, independent reviewers, incentives"],
        ["Prospective capability indicator (measured before outcomes)", "Share of analyses with documented validation and stated uncertainty", "Decision records listing alternatives, assumptions and trade-offs", "Allocation register recording sources of funds and withdrawals", "Share of commitments with review criteria recorded at approval"],
        ["Typical failure", "Unvalidated AI output treated as evidence", "Interpretive overload; homogenised recommendations", "Announcement without funding; rigid budgets", "Escalation, oscillation or premature abandonment"],
        ["Indicator in this study", "AI-related disclosure (communication only)", "None", "Capital expenditure and R&D intensity (partial)", "None; documented in cases"],
        ["§Separation of constructs", "", "", "", ""],
        ["Capability", {"t": "SSI: the organisation's standing capacity, observed through prospective indicators before outcomes are known", "span": 4}],
        ["Decisions and implementation", {"t": "Particular commitments, withdrawals and their execution; one successful decision does not establish the presence of all four components", "span": 4}],
        ["Revision", {"t": "Observed responses to later evidence: maintain, scale, pause, redirect or terminate", "span": 4}],
        ["Adaptation outcome", {"t": "Correspondence over time between commitments and the evidence about their premises, assessed after the event", "span": 4}],
        ["Financial performance", {"t": "Distal consequence affected by many other factors; never used to infer SSI", "span": 4}],
    ],
    "note": "Note: SSI is the higher-order capability constituted by the four components. No functional form for their combination is assumed; Proposition 5 states the conditional complementarity proposed. Unit of analysis: the organisational unit holding authority over consequential resources, normally the firm. Source: author's conceptual analysis.",
})

# ------------------------------------------------------------------ Table 3 (propositions in detail)
P = [
    ("P1 Constraint migration",
     ["Relationship", "Among rivals with comparable analytical access, downstream capabilities explain more of the variation in adaptation quality than intelligence capability"],
     ["Mechanism", "Inputs available to all rivals cannot sustain differences; analytical access converges faster than capacity to judge, fund and revise"],
     ["Antecedents", "Diffusion of general-purpose models; comparability of access to data, implementation capacity and validation"],
     ["Unit of analysis", "Firms competing in the same market"],
     ["Boundary conditions", "Fails where proprietary data, compute or expertise keep effective analytical capability firm-specific; complements concentrated in large firms may widen differences"],
     ["Observable implications", "Rising explanatory weight of decision and allocation measures relative to analytical measures as access widens"],
     ["Rival explanations", "Differences in data assets or implementation capacity masquerading as downstream differences"],
     ["Contradicting evidence", "Intelligence capability explains adaptation as well or better after access widens among firms with comparable access"],
     ["Evidence here", f"Not tested. Top-10 share of top 1,000 R&D budgets rose from {n(H['conc_top10_2011'], 1, True)} to {n(H['conc_top10_2024'], 1, True)} percent (2011 to 2024); bears only on concentration of complements"]),
    ("P2 Constraint amplification",
     ["Relationship", "With fixed decision-processing capacity, more analytical output lengthens time to commitment decisions and raises the share of analyses never decided"],
     ["Mechanism", "Volume of candidate interpretations exceeds the capacity of forums to adjudicate them; volume is distinct from quality and relevance"],
     ["Antecedents", "Cheap generation of analyses; fixed forum time and decision rights"],
     ["Unit of analysis", "Decision forum or firm"],
     ["Boundary conditions", "Weakened by filtering, prioritisation, aggregation of multiple evaluations and redesign of decision processes"],
     ["Observable implications", "Decision latency and no-decision share rise with output when capacity is fixed"],
     ["Rival explanations", "Harder problems attract more analysis and take longer for that reason"],
     ["Contradicting evidence", "Latency and no-decision share unchanged or lower as output rises with capacity fixed"],
     ["Evidence here", "Not observed. Experimental evidence of overload at individual level (Kanis et al., 2026) does not establish organisational effects"]),
    ("P3 Commitment divergence",
     ["Relationship", "Commitments follow analysis more closely where the resource-controlling unit is accountable for acting; without independent challenge, commitments are faster but more often reversed or escalated"],
     ["Mechanism", "Authority, accountability, financing, complementary resources, risk preferences and governance differ among firms with similar analysis"],
     ["Antecedents", "Allocation of decision rights; redeployability; separation of evidence production from approval"],
     ["Unit of analysis", "Firm or business unit holding capital authority"],
     ["Boundary conditions", "Requires similar opportunities; differences in opportunity sets produce divergence for other reasons"],
     ["Observable implications", "Dispersion of commitment levels among comparable firms related to authority and challenge; differences in commitment quality shown by later reversal and escalation"],
     ["Rival explanations", "Business models (selling compute capacity), demand shocks, financing constraints"],
     ["Contradicting evidence", "Authority alignment unrelated to analysis-commitment correspondence; reversal and escalation equal with and without challenge"],
     ["Evidence here", f"Capex-intensity SD across 19 firms rose {n(H['disp_sd_change_2021_2025_pp'], 1)} points (FY2021 to FY2025), concentrated in five cloud and platform firms; determinants of authority unobserved"]),
    ("P4 Recalibration asymmetry",
     ["Relationship", "Criteria set before commitment produce closer correspondence between later evidence and response, including justified persistence"],
     ["Mechanism", "Review and learning develop more slowly than analytical capability; ownership of a choice biases reading of later evidence"],
     ["Antecedents", "Staged allocation; independent review; incentives that do not penalise justified revision"],
     ["Unit of analysis", "Commitment, nested in firms"],
     ["Boundary conditions", "Frequent revision may signal instability; lucrative positions can make revision rationally unattractive"],
     ["Observable implications", "Revision when premises fail and persistence when they hold, more often with predefined criteria"],
     ["Rival explanations", "Financial constraints driving withdrawals; leadership change"],
     ["Contradicting evidence", "No improvement in evidence-response correspondence with predefined criteria, or gains only through more revisions"],
     ["Evidence here", "Not tested; cases show redirection, pausing and persistence whose quality cannot be judged without stated premises"]),
    ("P5 Conditional complementarity",
     ["Relationship", "The effect of intelligence capability on adaptation quality rises with the other components, more strongly for irreversible commitments; for reversible commitments, recalibration partly substitutes for judgement"],
     ["Mechanism", "Upstream errors cannot be repaired downstream when commitments are irreversible; reversible commitments allow later correction"],
     ["Antecedents", "Reversibility of the commitment portfolio"],
     ["Unit of analysis", "Firm"],
     ["Boundary conditions", "No functional form assumed; equal component levels need not be optimal"],
     ["Observable implications", "Positive interaction of component measures, larger for irreversible commitments"],
     ["Rival explanations", "Common causes raising all components together"],
     ["Contradicting evidence", "No interaction, or an effect of intelligence capability independent of other components for irreversible commitments"],
     ["Evidence here", "Not tested; requires component measures"]),
]
rows = []
for title, *els in P:
    rows.append([f"§{title}", ""])
    rows += [list(e) for e in els]
T.append({
    "caption": "Table 3. Propositions: relationships, mechanisms, conditions and contradicting evidence",
    "headers": ["Element", "Statement"],
    "widths": [2000, 7026],
    "rows": rows,
    "note": "Note: The propositions concern theoretical constructs and are stated for future testing. Evidence reported in this study bears on observable implications and does not test any proposition. Sources: see text; U.S. Securities and Exchange Commission (2026); European Commission Joint Research Centre (2025); author's analysis.",
})

# ------------------------------------------------------------------ Table 3
T.append({
    "caption": "Table 4. Evidence streams, coverage, analytical roles and estimation samples",
    "headers": ["Evidence stream", "Source", "Unit and coverage", "Analytical role", "Sample used"],
    "widths": [1450, 1500, 2350, 1650, 2076],
    "rows": [
        ["AI-related disclosure", "SEC Forms 10-K and 20-F", f"{int(H['reports'])} reports from {int(H['report_firms'])} firms; FY2020 ({int(H['reports_fy2020'])}), FY2021 to FY2025 ({int(H['reports_fy2021_2025'])}), FY2026 ({int(H['reports_fy2026'])}); {int(H['report_words']):,} words",
         "Direct observation of corporate communication", f"Matched comparison: {int(H['matched_firms'])} firms (FY2022, FY2025); fixed effects: disclosure FY2020 to FY2024"],
        ["Disclosure excerpts", "Excerpts archived with the reports", f"{int(H['locators'])} excerpts, one per report containing an AI phrase", "Exploratory only (Appendix C); selection rule within reports not documented", f"{int(H['locators'])} excerpts from {int(H['locator_firms'])} firms"],
        ["Financial data", "SEC XBRL company facts", f"{int(H['sec_facts_rows']):,} facts; {int(H['sec_panel_rows']):,} annual period records; {int(H['sec_firm_years_all'])} firm-years in US dollars", "Capital intensity, operating margin, revenue growth",
         "Disclosure FY2020 to FY2024: 77 firm-years (23 firms); capital intensity 67 (20); margin 72 (21); growth 76 (22)"],
        ["R&D Scoreboard", "European Commission JRC", f"{int(H['jrc_rows']):,} company-years; {int(H['jrc_companies']):,} companies; 2003 to 2024", "Longitudinal association among the largest R&D investors",
         f"{int(H['jrc_analysis_firm_years']):,} firm-years ({int(H['jrc_analysis_companies']):,} companies); complete windows: {int(H['jrc_h3_complete_firm_years']):,} (3 years), {int(H['jrc_h5_complete_firm_years']):,} (5 years)"],
        ["AI model records", "Epoch AI", f"{int(H['epoch_records']):,} models; {int(H['epoch_with_compute']):,} with training compute", "Context: diffusion of models above a fixed compute threshold",
         f"Organisations with a model at or above 10^23 FLOP: {int(H['epoch_2020_cum_orgs'])} (2020), {int(H['epoch_2023_cum_orgs'])} (2023), {int(H['epoch_2025_cum_orgs'])} (2025)"],
        ["Investment series", "Quid via Stanford AI Index; CSET; Our World in Data", "Annual global totals by deal type, constant 2021 US dollars", "Context only; external deals, not internal spending",
         f"External corporate AI deals: {n(H['corp_total_2013_bn'])} billion (2013), {n(H['corp_total_2021_bn'])} billion (2021), {n(H['corp_total_2025_bn'])} billion (2025)"],
        ["Company announcements", "Company statements", f"{int(H['announcements'])} records ({H['ann_status_counts']})", "Context for cases; not summed", "Classified by status and type"],
        ["Comparative cases", "SEC, Scoreboard, company releases, published studies", "Six firms", "Illustration and alternative explanations", "Microsoft, Meta, Intel, IBM, Nokia, Kodak"],
    ],
    "note": "Note: Units differ across streams, so the records are not added into a total sample. The Epoch threshold of 10^23 floating-point operations is fixed and is far below the largest training run in later years (5.0 × 10^26 in 2025, about " + f"{int(float(H['frontier_growth_2020_2025_x'])):,}" + " times the 2020 maximum); the count is cumulative and does not measure releases, adoption or capability. Sources: U.S. Securities and Exchange Commission (2026); European Commission Joint Research Centre (2025); Epoch AI (2026); Quid via Stanford HAI and Our World in Data (2026); CSET via Our World in Data (2026); author's analysis.",
})

# ------------------------------------------------------------------ Table 4
d = pd.read_csv(IN / "descriptives.csv")
c = pd.read_csv(IN / "correlations.csv").set_index("index")
rows = [["A. Descriptive statistics (firm-years with disclosure in FY2020 to FY2024)", "", "", "", "", "", ""]]
pct_vars = {"Capex intensity", "Operating margin", "Revenue growth", "Change in capex intensity, t to t+1", "Operating margin, t+1", "Revenue growth, t+1"}
for r in d.itertuples():
    p = r.variable in pct_vars
    unit = " (%)" if p else ""
    rows.append([r.variable + unit, str(r.n), n(r.mean, 2, p), n(r.sd, 2, p), n(r.p25, 2, p), n(r.median, 2, p), n(r.p75, 2, p)])
rows.append(["§B. Pearson correlations", "Broad", "Core", "Capex int.", "Margin", "Growth", "Log rev."])
lab = {"ai_broad": "Broad disclosure", "ai_core": "Core disclosure", "capex_int": "Capex intensity", "op_margin": "Operating margin", "rev_growth": "Revenue growth", "log_rev": "Log revenue"}
keys = list(lab)
for i, k in enumerate(keys):
    rows.append([lab[k]] + [n(c.loc[k, k2], 2) if j <= i else "" for j, k2 in enumerate(keys)])
T.append({
    "caption": "Table 5. Descriptive statistics and correlations for the SEC estimation samples",
    "headers": ["Variable", "N", "Mean", "SD", "25th pct.", "Median", "75th pct."],
    "widths": [2900, 900, 1050, 1050, 1050, 1050, 1026],
    "rows": rows,
    "note": f"Note: Panel A covers firm-years in any of the three estimation samples ({int(H['desc_firm_years'])} firm-years, {int(H['desc_firms'])} firms); N differs by variable. Disclosure is dictionary phrase matches per 10,000 words; its pooled standard deviation in the capital-intensity sample is 1.68 and its within-firm standard deviation 1.00. Panel B correlations are pooled and descriptive. Source: U.S. Securities and Exchange Commission (2026); author's analysis.",
})

# ------------------------------------------------------------------ Table 6 (matched firms, symmetric)
NAMES = {"ORCL": "Oracle", "MSFT": "Microsoft", "AMZN": "Amazon", "AMD": "Advanced Micro Devices", "KODK": "Eastman Kodak", "AAPL": "Apple",
         "TSLA": "Tesla", "UBER": "Uber", "AVGO": "Broadcom", "IBM": "IBM", "NOW": "ServiceNow", "PLTR": "Palantir", "ADBE": "Adobe", "INTC": "Intel"}
mt = pd.read_csv(IN / "matched-firms-fy2022-fy2025.csv")
sp = pd.read_csv(IN / "matched-firms-rank-correlations.csv")
rows = [["§A. Firm-level changes, FY2022 to FY2025", "", "", "", "", "", ""]]
for r in mt.itertuples():
    rows.append([NAMES[r.ticker], n(r.d_broad, 2), n(r.d_core, 2), f"{n(r.capex_int_2022, 1)} to {n(r.capex_int_2025, 1)}", n(r.d_capex_pp, 1),
                 n(r.d_capex_pp_rev_fixed, 1), n(r.d_capex_assets_pp, 1)])
rows.append(["§B. Counts of firms by direction and threshold (n = 14)", "Rose", "Fell", "Above +2 pp", "Below −2 pp", "Above +5 pp", "Below −5 pp"])
dk, rf, ac = mt["d_capex_pp"], mt["d_capex_pp_rev_fixed"], mt["d_capex_assets_pp"]
for lab_, v in (("Capex intensity (capex / revenue)", dk), ("Capex change over FY2022 revenue", rf), ("Capex / total assets", ac),
                ("Broad disclosure", mt["d_broad"]), ("Core disclosure", mt["d_core"])):
    if "disclosure" in lab_:
        rows.append([lab_, str(int((v > 0).sum())), str(int((v < 0).sum())), "", "", "", ""])
    else:
        rows.append([lab_, str(int((v > 0).sum())), str(int((v < 0).sum())), str(int((v > 2).sum())), str(int((v < -2).sum())), str(int((v > 5).sum())), str(int((v < -5).sum()))])
rows.append(["§C. Rank correlations and uncertainty", "rho", "Perm. p", {"t": "Bootstrap 95% interval", "span": 4}])
names = {("d_broad", "d_capex_pp"): "Broad disclosure and capex intensity", ("d_core", "d_capex_pp"): "Core disclosure and capex intensity",
         ("d_broad", "d_capex_pp_rev_fixed"): "Broad disclosure and capex, revenue at FY2022", ("d_broad", "d_capex_assets_pp"): "Broad disclosure and capex to assets"}
for r in sp.itertuples():
    if (r.x, r.y) in names:
        rows.append([names[(r.x, r.y)], n(r.rho, 2), n(r.perm_p, 2), {"t": ci(r.boot_lo, r.boot_hi, 2, False), "span": 4}])
rows.append(["Median change in capex intensity (pp)", n(R["matched_median_d_capex"], 2), "", {"t": ci(R["matched_median_d_capex_lo"], R["matched_median_d_capex_hi"], 2, False), "span": 4}])
dsp = pd.read_csv(IN / "capex-intensity-dispersion.csv")
rows.append(["§D. Capex intensity across a balanced panel of 19 firms", "Median (%)", "25th pct.", "75th pct.", "IQR (pp)", "SD (pp)", "SD of annual change (pp)"])
for r in dsp.itertuples():
    rows.append([f"FY{int(r.fy)}", n(r.median_pct, 2), n(r.p25_pct, 2), n(r.p75_pct, 2), n(r.iqr_pp, 2), n(r.sd_pp, 2), "" if pd.isna(r.sd_annual_change_pp) else n(r.sd_annual_change_pp, 2)])
dr = pd.read_csv(IN / "dispersion-robustness.csv")
rows.append(["§E. Robustness of the change in dispersion, FY2021 to FY2025", "Firms", "Statistic", "FY2021", "FY2025", "Change", "95% interval"])
for r in dr.itertuples():
    rows.append([r.specification.replace("(to FY2025)", "to FY2025").replace("Start year ", "From "), str(r.firms), r.statistic.upper(), n(r.fy2021, 2), n(r.fy2025, 2), n(r.change, 2), ci(r.boot_lo, r.boot_hi, 2, False)])
rows.append(["Leave-one-firm-out range of the SD change", "18", "SD", "", "", f"{n(V['disp_loo_min'], 2)} to {n(V['disp_loo_max'], 2)}", ""])
T.append({
    "caption": "Table 6. AI-related disclosure and capital expenditure intensity: matched firms (FY2022 to FY2025) and dispersion in a balanced panel",
    "headers": ["Firm or measure", "Change in broad disclosure", "Change in core disclosure", "Capex intensity (%)", "Change (pp)", "Change, revenue at FY2022 (pp)", "Change in capex to assets (pp)"],
    "widths": [2500, 1050, 1050, 1250, 950, 1150, 1076],
    "rows": rows,
    "note": "Note: Panels A to C cover the 14 firms with annual reports and US-dollar capital expenditure and revenue in FY2022 and FY2025. Disclosure is matches per 10,000 words; pp = percentage points. Thresholds apply symmetrically. 'Revenue at FY2022' divides the change in capital expenditure by FY2022 revenue. Capital expenditure is not AI-specific. Permutation p-values use 200,000 permutations; correlation intervals use 5,000 and the median interval 9,999 bootstrap draws. Panel D covers the 19 firms with US-dollar capital expenditure and revenue in every year from FY2017 to FY2025 (" + H['disp_firm_list'] + "); the bootstrap interval for the change in SD from FY2021 to FY2025 is " + H['disp_sd_change_ci'].replace('-', M) + " points. In Panel E, the FY2021 and FY2025 columns give the statistic in the start and end year of each comparison; MAD is the median absolute deviation; infrastructure-intensive firms are " + V['infrastructure_intensive_firms'] + "; groups are descriptive and small; intervals use 5,000 (groups 2,000) firm bootstrap draws. Source: U.S. Securities and Exchange Commission (2026); author's analysis.",
})

# ------------------------------------------------------------------ Table 7 (fixed effects)
pr = pd.read_csv(IN / "fe-principal-estimates.csv").set_index("outcome")
wv = pd.read_csv(IN / "fe-wild-bootstrap-verified.csv").set_index("outcome")
mu = pd.read_csv(IN / "fe-within-between.csv").set_index("outcome")
cv3 = pd.read_csv(IN / "fe-cv3-jackknife.csv").set_index("outcome")
rb = pd.read_csv(IN / "fe-robustness.csv")
outs = ["capex_int_chg_next", "op_margin_next", "rev_growth_next"]
rows = [["§A. Principal estimates", "", "", ""]]
rows.append(["Firm-years (firms)"] + [f"{int(pr.loc[o, 'n'])} ({int(pr.loc[o, 'firms'])})" for o in outs])
rows.append(["Coefficient per 1 SD of disclosure (pp)"] + [n(pr.loc[o, "coef"], 2, True) for o in outs])
rows.append(["CR1 standard error (pp)"] + [n(pr.loc[o, "se_cr1"], 2, True) for o in outs])
rows.append(["95% interval, CR1 with t(G − 1)"] + [ci(pr.loc[o, "ci_lo"], pr.loc[o, "ci_hi"]) for o in outs])
rows.append(["p, CR1 with t(G − 1)"] + [n(pr.loc[o, "p_t_G1"], 3) for o in outs])
rows.append(["95% interval, CV3 jackknife with t(G − 1)"] + [ci(cv3.loc[o, "ci_lo"], cv3.loc[o, "ci_hi"]) for o in outs])
rows.append(["Wild-cluster restricted bootstrap p"] + [n(wv.loc[o, "p_wild"], 3) for o in outs])
rows.append(["Wild-cluster bootstrap 95% interval"] + [ci(wv.loc[o, "wild_lo"], wv.loc[o, "wild_hi"]) for o in outs])
rows.append(["Independent check: p at 0 / at interval ends"] + [f"{n(wv.loc[o, 'pkg_p_at_0'], 3)} / {n(wv.loc[o, 'pkg_p_at_wild_lo'], 3)}, {n(wv.loc[o, 'pkg_p_at_wild_hi'], 3)}" for o in outs])
rows.append(["Leave-one-firm-out range (pp)"] + [ci(pr.loc[o, "loo_min"], pr.loc[o, "loo_max"]) for o in outs])
rows.append(["Outcome SD (pp)"] + [n(pr.loc[o, "y_sd"], 1, True) for o in outs])
rows.append(["Within-firm share of disclosure variance"] + [n(pr.loc[o, "x_within_share"], 2) for o in outs])
sc_ = pd.read_csv(IN / "fe-coefficient-scale.csv").set_index("outcome")
md_ = pd.read_csv(IN / "fe-minimum-detectable-effects.csv")
rows.append(["Disclosure SD: pooled / within-firm / after firm and year effects"] + [f"{n(sc_.loc[o, 'pooled_sd'], 2)} / {n(sc_.loc[o, 'within_firm_sd'], 2)} / {n(sc_.loc[o, 'two_way_residual_sd'], 2)}" for o in outs])
rows.append(["Coefficient per within-firm SD (pp)"] + [n(sc_.loc[o, "coef_per_within_sd"], 2, True) for o in outs])
rows.append(["Minimum detectable effect, 80% power (pp)"] + [n(md_[(md_["outcome"] == o) & (md_["power"] == 0.8)]["mde"].iloc[0], 1, True) for o in outs])
rows.append(["§B. Within-between (Mundlak) decomposition, pp (SE)", "", "", ""])
rows.append(["Within-firm coefficient"] + [f"{n(mu.loc[o, 'within'], 2, True)} ({n(mu.loc[o, 'within_se'], 2, True)})" for o in outs])
rows.append(["Between-firm coefficient"] + [f"{n(mu.loc[o, 'between'], 2, True)} ({n(mu.loc[o, 'between_se'], 2, True)})" for o in outs])
rows.append(["p, difference"] + [n(mu.loc[o, "p_diff"], 2) for o in outs])
rows.append(["§C. Sensitivity: coefficient (95% interval), pp; firm-years / firms", "", "", ""])
specs = ["Core terms only", "Broad excluding generative AI", "log(1 + broad)", "Excluding five hyperscalers", "Prior outcome level and size",
         "Outcome winsorised at 5th/95th percentiles", "FY2026 outcomes included", "Calendar-year mapping of both sides"]
for s_ in specs:
    cells = []
    for o in outs:
        r = rb[(rb["spec"] == s_) & (rb["outcome"] == o)].iloc[0]
        cells.append(f"{n(r.coef, 2, True)} ({ci(r.ci_lo, r.ci_hi)}); {int(r.n)}/{int(r.firms)}")
    rows.append([s_] + cells)
cells = []
for o in ["capex_int_chg_2y", "op_margin_2y", "rev_growth_2y"]:
    r = rb[(rb["spec"] == "Two-year horizon (t+2)") & (rb["outcome"] == o)].iloc[0]
    cells.append(f"{n(r.coef, 2, True)} ({ci(r.ci_lo, r.ci_hi)}); {int(r.n)}/{int(r.firms)}")
rows.append(["Two-year horizon (outcome at t+2)"] + cells)
pa_ = pd.read_csv(IN / "fe-publication-aligned.csv")
rows.append(["§D. Publication-aligned timing: outcome measured over year t+2, after the report for year t is filed", "", "", ""])
rows.append(["Outcome"] + list(pa_["outcome"]))
rows.append(["Coefficient (CR1 95% interval), pp"] + [f"{n(r.coef, 2, True)} ({ci(r.cr1_lo, r.cr1_hi)})" for r in pa_.itertuples()])
rows.append(["Wild-cluster bootstrap p (95% interval)"] + [f"{n(r.p_wild, 3)} ({ci(r.wild_lo, r.wild_hi)})" for r in pa_.itertuples()])
rows.append(["Firm-years / firms"] + [f"{int(r.n)} / {int(r.firms)}" for r in pa_.itertuples()])
T.append({
    "caption": "Table 7. Within-firm associations between AI-related disclosure and next-year outcomes",
    "headers": ["", "Change in capex intensity, t to t+1", "Operating margin, t+1", "Revenue growth, t+1"],
    "widths": [3000, 2000, 2000, 2026],
    "rows": rows,
    "note": "Note: Models include firm and fiscal-year fixed effects; disclosure (broad measure unless stated) is standardised within each sample. The wild-cluster restricted bootstrap imposes the null, uses Webb six-point weights, partials out fixed effects and studentises with CR1; 9,999 replications, seed 20261207, interval end points found by root-finding on the bootstrap p-value. The independent check reports p-values from the wildboottest package (version 0.3.2) at zero and at the two interval end points. The Mundlak model regresses the outcome on firm-demeaned disclosure and firm-mean disclosure with year effects. Coefficients are per one pooled-sample SD of disclosure; identification comes from within-firm variation net of year effects. The within-firm and residual SDs show the variation actually used. The minimum detectable effect is (t0.975 + t0.80) times the CR1 standard error with G − 1 degrees of freedom. Panel C intervals use CR1 with t(G − 1). In Panel D, reports for year t are filed at most 76 days after the year end, so the whole of year t+2 follows publication; the outcome for capital intensity is K(t+2) − K(t+1). Estimates are associations. Source: U.S. Securities and Exchange Commission (2026); author's analysis.",
})

# ------------------------------------------------------------------ Table 8 (Scoreboard)
comp = pd.read_csv(IN / "jrc-window-completion.csv")
jd = pd.read_csv(IN / "jrc-q5-minus-q1-1999.csv")
adj = pd.read_csv(IN / "jrc-adjusted-regressions.csv")
rows = [["§A. Forward windows by R&D intensity quintile", "", "", "", "", "", ""]]
for h in (3, 5):
    for r in comp[(comp["horizon"] == h) & (comp["basis"] == "R&D intensity")].itertuples():
        rows.append([f"{h}-year window, quintile {r.quintile}", f"{r.eligible_firm_years:,}", f"{r.firms:,}", f"{r.complete_windows:,}", f"{r.incomplete_windows:,}", n(r.completion_rate, 1, True), f"{r.no_future_year:,}"])
rows.append(["§B. Top minus bottom quintile, three-year windows, pp (95% interval)", "Relative margin", "Volatility", "Any loss year", "Lowest margin", "Margin before R&D", "n / firms"])
for basis in ("R&D intensity", "R&D expenditure"):
    for h in (3, 5):
        g = jd[(jd["horizon"] == h) & (jd["basis"] == basis) & (jd["specification"] == "principal")].set_index("measure")
        order = ["Sector-relative margin", "Margin volatility (SD)", "Any loss year", "Lowest margin", "Sector-relative margin before R&D"]
        rows.append([f"{basis}, {h}-year windows"] + [f"{n(g.loc[m_, 'q5_minus_q1'], 1, True)} ({ci(g.loc[m_, 'lo'], g.loc[m_, 'hi'])})" for m_ in order]
                    + [f"{int(g['n_q1_q5'].iloc[0]):,} / {int(g['firms'].iloc[0]):,}"])
rows.append(["§C. Adjusted regressions, top versus bottom quintile, pp (95% interval)", "Relative margin", "Volatility", "Any loss year", "Lowest margin", "", "n / firms"])
for basis in ("R&D intensity", "R&D expenditure"):
    for h in (3, 5):
        for ctl, lab_ in (("sector-by-year effects", "sector-by-year effects"), ("plus baseline margin, size and prior growth", "plus baseline margin, size, growth")):
            g = adj[(adj["horizon"] == h) & (adj["basis"] == basis) & (adj["controls"] == ctl)].set_index("measure")
            order = ["Sector-relative margin", "Margin volatility (SD)", "Any loss year", "Lowest margin"]
            rows.append([f"{basis}, {h} years: {lab_}"] + [f"{n(g.loc[m_, 'q5_vs_q1'], 1, True)} ({ci(g.loc[m_, 'lo'], g.loc[m_, 'hi'])})" for m_ in order]
                        + ["", f"{int(g['n'].iloc[0]):,} / {int(g['firms'].iloc[0]):,}"])
rows.append(["§D. Sensitivity, R&D intensity, three-year windows, pp (95% interval)", "Relative margin", "Volatility", "Any loss year", "", "", "n / firms"])
for spec in ["intensity on prior-year sales", "R&D per employee", "excluding firms with falling sales", "at least three prior Scoreboard years", "incomplete windows included (two or more years)"]:
    g = jd[jd["specification"] == spec].set_index("measure")
    rows.append([spec[0].upper() + spec[1:]] + [f"{n(g.loc[m_, 'q5_minus_q1'], 1, True)} ({ci(g.loc[m_, 'lo'], g.loc[m_, 'hi'])})" for m_ in ["Sector-relative margin", "Margin volatility (SD)", "Any loss year"]]
                + ["", "", f"{int(g['n_q1_q5'].iloc[0]):,} / {int(g['firms'].iloc[0]):,}"])
for spec in ["unwinsorised", "winsorised 5th/95th"]:
    g = jd[jd["specification"] == spec].iloc[0]
    rows.append([f"Margin {spec}", f"{n(g.q5_minus_q1, 1, True)} ({ci(g.lo, g.hi)})", "", "", "", "", f"{int(g.n_q1_q5):,} / {int(g.firms):,}"])
vc_ = pd.read_csv(IN / "jrc-validation-checks.csv")
rows.append(["§F. Further checks, R&D intensity, three-year windows, pp (95% interval)", "Volatility", "Any loss year", "", "", "", "n / firms"])
for spec in vc_["specification"].unique():
    g = vc_[vc_["specification"] == spec].set_index("measure")
    rows.append([spec, f"{n(g.loc['Margin volatility (SD)', 'q5_minus_q1'], 1, True)} ({ci(g.loc['Margin volatility (SD)', 'lo'], g.loc['Margin volatility (SD)', 'hi'])})",
                 f"{n(g.loc['Any loss year', 'q5_minus_q1'], 1, True)} ({ci(g.loc['Any loss year', 'lo'], g.loc['Any loss year', 'hi'])})", "", "", "", f"{int(g['n_q1_q5'].iloc[0]):,} / {int(g['firms'].iloc[0]):,}"])
conc = pd.read_csv(IN / "jrc-rd-concentration.csv")
rows.append(["§E. Concentration of R&D among the top 1,000 investors", "Year", "Top 10 share (%)", "Top 100 share (%)", "", "", ""])
for yv in (2005, 2011, 2017, 2020, 2024):
    r = conc[conc["year"] == yv].iloc[0]
    rows.append(["", str(yv), n(r.top10_share_of_top1000, 1, True), n(r.top100_share_of_top1000, 1, True), "", "", ""])
T.append({
    "caption": "Table 8. R&D intensity, R&D expenditure and the level and dispersion of later operating margins (EU Industrial R&D Investment Scoreboard)",
    "headers": ["Panel and specification", "Eligible firm-years", "Firms", "Complete windows", "Incomplete windows", "Completion (%)", "No later year"],
    "widths": [2600, 1150, 1100, 1100, 1100, 1100, 876],
    "rows": rows,
    "note": "Note: Column headings refer to Panel A; Panels B to E give their own headings in their first row. Quintiles are formed within sector and year (cells of at least 20 firms) for base years 2005 to 2020 (three-year windows) and 2005 to 2018 (five-year windows). A window is complete when the firm appears in all h following years; disappearance from the Scoreboard can reflect a fall in R&D rank, acquisition, restructuring, identifier changes or coverage and is not evidence of failure. Panels B and D use complete windows unless stated and 1,999 bootstrap draws that resample whole firm histories (seed 20261207). Margin before R&D adds R&D expense back to operating profit. Panel B compares medians (means for loss incidence) of complete windows without controls; Panel C reports OLS coefficients on the top-quintile indicator, with indicators for quintiles 2 to 4 included and quintile 1 as reference, so it compares conditional means; it adds sector-by-year effects, firm-clustered standard errors and, in the second row of each pair, baseline operating margin, log net sales and prior sales growth. Operating margin and R&D intensity are winsorised at the 1st and 99th percentiles within year unless stated. Panel F uses non-overlapping base years, removes the top 1% of window volatility, excludes 470 companies with gaps in Scoreboard presence or restricts to euro-area headquarters to remove currency effects. Volatility is the within-firm standard deviation of operating margin over the window. Panel E reports the share of the combined R&D of the 1,000 largest investors accounted for by the largest 10 and 100. Associations only. Source: European Commission Joint Research Centre (2025); author's analysis.",
})
# ------------------------------------------------------------------ Table 9 (cases)
cs = pd.read_csv(IN / "case-series-sec-corrected.csv").set_index(["ticker", "fy"])


def kv(t, y, c_):
    return n(cs.loc[(t, y), c_], 1, True)


rows = [["§A. Contemporary cases", "", "", "", ""],
        ["Selection rationale", "Documented pause within a continuing infrastructure commitment; large public record", "Documented redirection after cancelled projects", "Documented retrenchment alongside a maintained strategy", "Documented withdrawals through separation and sale"],
        ["Strategic information available", "Rapid growth in cloud and AI demand; annual reports from FY2021 describe AI capabilities as rapidly advancing",
         "Revenue fell 1% in 2022; management attributed engagement gains to its AI discovery engine (Meta Platforms, 2023)",
         "Revenue fell 20% in 2022 and margins declined; management stated in 2024 that revenue had not grown as expected (Intel, 2024)",
         "Management framed demand as shifting to hybrid cloud and AI at the Kyndryl separation (IBM, 2021)"],
        ["Documented decision", "Expand data-centre capacity; earlier, restructure the phone hardware business (Microsoft, 2015)",
         "Restructure, cancel several data-centre projects and adopt a design serving AI and other workloads (Meta Platforms, 2023)",
         "Announced cuts of more than 20% to planned 2024 capex and about 15% of the workforce plus suspension of the dividend while keeping the manufacturing strategy (Intel, 2024)",
         "Separate managed infrastructure services; sell healthcare data and analytics assets; announce a five-year US investment programme (IBM, 2021, 2022, 2025)"],
        ["Timing", "2015; FY2023 to FY2025", "Q4 2022 to February 2023", "1 August 2024", "November 2021; January 2022; April 2025"],
        ["Resource commitment or withdrawal (SEC data)", f"Capex intensity {kv('MSFT', 2021, 'capex_int')}% (FY2021) to {kv('MSFT', 2025, 'capex_int')}% (FY2025)",
         f"Capex intensity {kv('META', 2021, 'capex_int')}% (2021), {kv('META', 2022, 'capex_int')}% (2022), {kv('META', 2023, 'capex_int')}% (2023), {kv('META', 2025, 'capex_int')}% (2025)",
         f"Capex intensity {kv('INTC', 2021, 'capex_int')}% (2021), {kv('INTC', 2022, 'capex_int')}% (2022), {kv('INTC', 2024, 'capex_int')}% (2024), {kv('INTC', 2025, 'capex_int')}% (2025)",
         f"Capex intensity {kv('IBM', 2021, 'capex_int')}% (2021) to {kv('IBM', 2025, 'capex_int')}% (2025); R&D intensity {kv('IBM', 2021, 'rd_int')}% to {kv('IBM', 2025, 'rd_int')}%"],
        ["Evidence of execution", "Capital expenditure recorded in filings; country programmes announced (announcements are not spending)",
         "Restructuring charges recorded in 2022; capital expenditure recorded in later filings",
         f"Capex fell from {n(cs.loc[('INTC', 2024), 'capex'] / 1e9, 1)} billion USD (2024) to {n(cs.loc[('INTC', 2025), 'capex'] / 1e9, 1)} billion (2025)",
         "Separation completed 3 November 2021; asset sale agreed 2022"],
        ["Subsequent revision", "Some early-stage projects slowed or paused in 2025 while planned spending was maintained (O'Brien, 2025)",
         "2023 capex outlook lowered, then spending raised sharply in 2024 and 2025",
         "Partial retrenchment with the core programme maintained; outcome of the strategy not yet observable",
         "Not observed; whether evidence on the premises of earlier commitments drove the exits is unknown"],
        ["Competing explanations", "Cloud demand; changes in partner contracts; access to capital; capacity sold as a product",
         "Advertising cycle; founder control; rivals' investment", "Semiconductor cycle; long fab lead times; public subsidies; competitive position",
         "Portfolio and capital-light strategy; debt reduction"],
        ["Mechanism illustrated", "M3 divergence; M4 pausing within a continuing commitment", "M4 redirection: neither persistence nor withdrawal",
         "M4: justified persistence and escalation indistinguishable without stated premises", "Withdrawal as commitment, not necessarily recalibration"],
        ["§B. Historical cases", "", "", "", ""],
        ["Selection rationale", "Well-known historical case chosen for theoretical contrast; outcome-selected", "Well-known historical case chosen for theoretical contrast; outcome-selected", "", ""],
        ["Strategic information available", "Managers were aware of the smartphone threat (Vuori & Huy, 2016)", "In-house digital imaging invention and patents (Lucas & Goh, 2009)", "", ""],
        ["Documented decision and timing", "Delayed platform commitment amid distributed attention and shared fear, mid-2000s to 2010", "Slow commitment to digital imaging, 1975 to 2012", "", ""],
        ["Resource commitment (Scoreboard)", "R&D EUR 5.3 billion (2007) and 4.9 billion (2011); operating profit EUR 8.1 billion (2007) and −1.0 billion (2011)", "R&D EUR 756 million (2005) to 127 million (2012)", "", ""],
        ["Subsequent revision", "Adopted a partner operating system in 2011; sold its devices business to Microsoft", "Chapter 11 filing in January 2012", "", ""],
        ["Competing explanations", "Platform competition and network effects", "Collapse of film demand that no strategy could offset", "", ""],
        ["Mechanism illustrated", "M2: attention congestion; M3", "Boundary of P1: information available while commitment lagged", "", ""],
        ]
T.append({
    "caption": "Table 9. Comparative corporate evidence",
    "headers": ["Dimension", "Microsoft (Panel A); Nokia (Panel B)", "Meta (Panel A); Eastman Kodak (Panel B)", "Intel", "IBM"],
    "widths": [1700, 1830, 1830, 1830, 1836],
    "rows": rows,
    "note": "Note: Capex intensity is capital expenditure over revenue from SEC XBRL data; it is not AI-specific. Interpretations are the author's and are separated from documented decisions; financial success or failure is not used to grade decisions or to infer SSI. Retrospective cases are exposed to outcome bias. Sources: U.S. Securities and Exchange Commission (2026); European Commission Joint Research Centre (2025); Microsoft (2015); IBM (2021, 2022, 2025); Meta Platforms (2023); Intel (2024); O'Brien (2025); Lucas and Goh (2009); Vuori and Huy (2016).",
})

# ------------------------------------------------------------------ Table 10 (governance framework)
st = ["1 Intelligence acquisition and validation", "2 Strategic interpretation and prioritisation", "3 Decision ownership, authority and challenge",
      "4 Consequential resource allocation or withdrawal", "5 Organisational execution", "6 Evidence-responsive strategic recalibration"]
A = [
    ["Evidence whose quality and limits are known", "Which sources and models to rely on and what validation each needs", "Analytics or strategy function; model owner; independent validation", "Data provenance; out-of-sample accuracy; known failure domains of AI tools"],
    ["Decide which evidence bears on which choice and with what priority", "Which issues reach allocation forums and which alternatives are compared", "Executive committee; strategy office as triage owner", "Issue register; alternatives considered; stated assumptions"],
    ["Clear ownership with independent challenge", "Level of AI delegation; named owner; who challenges the analysis", "Board sets delegation policy; chief executive names owners; challenger without a stake in the outcome", "Decision-rights and delegation register; challenge and override records"],
    ["Commit at the scale and stage the evidence warrants", "Amount, source of funds, staging, reversibility and what is withdrawn to fund it", "Investment committee; chief financial officer; board for irreversible items", "Premises of the business case; opportunity cost; reversibility assessment"],
    ["Turn commitments into changed structures, people and processes", "Who executes, milestones and which resources are redeployed", "Business-unit leaders; programme office", "Milestone delivery; staff and assets redeployed"],
    ["Maintain, scale, pause, redirect or terminate as premise-relevant evidence arrives", "Which of the five responses applies at each review", "Review owner distinct from the sponsor; board for terminating major commitments", "Review criteria set before commitment; tracked premises; leading indicators"],
]
B = [
    ["Validation records; share of analyses stating uncertainty", "Unvalidated AI output treated as evidence; errors outside the AI capability frontier", "Validation protocols; human benchmarks; documented limits", "Intelligence capability; boundary of P1"],
    ["Time from analysis to decision; share of analyses with no decision; issues per forum", "Interpretive overload; conflicting or homogenised recommendations; competing issues", "Triage rules; aggregation of several evaluations; agenda limits; assumption logs", "Judgement; M2 and P2"],
    ["Share of consequential decisions with a named owner and recorded challenge; override rates and their results", "Authority separated from accountability; interpretation and allocation consolidated without challenge", "Align control with accountability; separate analysis production from approval; record overrides with reasons", "Link from judgement to commitment; M3 and P3"],
    ["Allocation register including withdrawals; share of commitments staged; time from decision to funding", "Announcement without funding; funding without withdrawal elsewhere; escalation of prior commitments", "Periodic reallocation reviews; staged tranches; explicit funding sources", "Commitment; M3"],
    ["Milestone variance; staff and assets in use", "Commitment absorbed by existing routines; capacity limits", "Dedicated teams; release of funds against milestones", "Generates the evidence used in recalibration"],
    ["Correspondence between evidence and response; reviews held on schedule; terminations triggered by criteria", "Escalation; oscillation; premature abandonment; budget cuts presented as learning; lock-in", "Criteria agreed before approval; independent reviewer; recorded reasons; post-decision audits", "Recalibration; M4 and P4"],
]
rows = [["§A. Objectives, decisions, responsibilities and evidence", "", "", "", ""]]
rows += [[s] + a for s, a in zip(st, A)]
rows.append(["§B. Indicators, failures, corrective actions and relationship to SSI", "Observable indicators", "Common failure mechanisms", "Corrective actions", "Relationship to SSI"])
rows += [[s] + b for s, b in zip(st, B)]
T.append({
    "caption": "Table 10. An intelligence-to-commitment governance framework for boards and executive teams",
    "headers": ["Stage", "Strategic objective", "Decision required", "Governance responsibility", "Relevant evidence"],
    "widths": [1800, 1800, 1800, 1800, 1826],
    "rows": rows,
    "note": "Note: Panel B gives its column headings in its first row. The framework is derived from the propositions and from research on AI governance and delegation (Grote et al., 2026; Kellogg et al., 2020; Puranam, 2021; Vanneste & Puranam, 2025). It has not been empirically validated. Source: author's analysis.",
})

pathlib.Path(sys.argv[2]).write_text(json.dumps(T, ensure_ascii=False, indent=1))
print(len(T), "tables")
