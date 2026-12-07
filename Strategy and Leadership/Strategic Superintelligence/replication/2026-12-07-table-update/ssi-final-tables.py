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

# ------------------------------------------------------------------ Table 1 (neighbouring constructs)
T.append({
    "caption": "Table 1. Strategic superintelligence and neighbouring constructs",
    "headers": ["Construct (sources)", "Domain and explanatory function", "Overlap with SSI", "What SSI adds", "Where SSI adds little"],
    "widths": [1700, 2050, 1700, 1900, 1676],
    "rows": [
        ["§A. Neighbouring organisational constructs", "", "", "", ""],
        ["Dynamic capabilities (Teece, 2007; Schilke et al., 2018)", "Sensing, seizing and reconfiguring the resource base; explains whether firms adapt", "SSI is a higher-order capability of this kind; commitment and revision fall within seizing and reconfiguring", "Separates judgement from commitment, treats post-commitment revision as a distinct component and predicts which component binds as analytical access widens", "Questions about whether a firm adapts at all, without reference to analysis"],
        ["Absorptive capacity (Cohen & Levinthal, 1990)", "Recognising, assimilating and applying external knowledge, conditioned by prior related knowledge", "Underlies intelligence capability", "The step from assimilated knowledge to funded and revisable commitments", "Settings where external knowledge is scarce and acquisition is the binding constraint"],
        ["Strategic agility (Doz & Kosonen, 2010)", "Strategic sensitivity, leadership unity and resource fluidity in business model renewal", "Resource fluidity and leadership unity bear on commitment and authority", "Judges revision by its fit with evidence; specifies when each component limits adaptation", "Fast-moving settings with reversible commitments, where speed of renewal is the main issue"],
        ["Adaptive capability (Wang & Ahmed, 2007)", "One of three component factors of dynamic capabilities, concerned with adjusting to emerging market opportunities", "Adaptation is the outcome SSI is meant to explain", "Keeps the capability apart from its outcome to avoid circular inference", "Studies that observe adaptation only as an outcome"],
        ["Organisational intelligence (Glynn, 1996)", "Organisational capacity to process, interpret and use information, linked to individual intelligence", "Close to intelligence capability and judgement", "Extends to commitment and its revision; comparative claim about diffusing analysis", "Settings where acting on interpreted information is unproblematic"],
        ["Managerial cognition (Helfat & Peteraf, 2015)", "Managerial cognitive capabilities as microfoundations of dynamic capabilities", "Judgement draws on managerial cognition", "Moves from individual managers to the unit holding authority over resources", "Firms in which one person holds all relevant authority"],
        ["Strategic foresight (Rohrbeck & Kum, 2018)", "Practices for anticipating change; future preparedness predicted later performance", "Foresight is an input to intelligence capability", "Asks whether anticipations become commitments and are later revised", "Cases in which the deficit lies in anticipation"],
        ["Organisational ambidexterity (O'Reilly & Tushman, 2013; Enang & Rudd, 2024)", "Balancing exploration and exploitation across units or over time", "Both concern allocation across opportunities", "Applies to conversion and revision within either mode", "Questions about the balance between modes"],
        ["AI capability (Kemp, 2024; Krakowski et al., 2023)", "Value of AI depends on firm-specific complements; human-machine capability can replace traditional sources of advantage", "Shares the view that access alone does not create advantage", "Locates a downstream capability in commitment and review", "Settings where proprietary AI capability is itself the advantage (P1 boundary)"],
        ["Resource orchestration (Sirmon et al., 2011)", "Managerial structuring, bundling and leveraging of resources across scope, life cycle and levels", "Commitment and recalibration are orchestration actions", "Specifies the evidential inputs and review criteria that govern these actions when analysis is abundant", "Orchestration not triggered by analysis"],
        ["Strategic decision-making and allocation capability (Csaszar et al., 2024; Helfat & Maritan, 2024)", "Search, representation and aggregation in strategic decisions; search and selection routines for allocating resources", "Overlaps with judgement and commitment", "Links the decision to its later review and to a comparative claim about analytical access", "One-off decisions with no later review"],
        ["§B. What SSI does not denote", "", "", "", ""],
        ["Artificial general intelligence and artificial superintelligence (Bostrom, 2014)", {"t": "Machine intellect matching or exceeding human cognitive performance. SSI is a property of organisations and makes no claim about machine or human cognitive power.", "span": 4}],
        ["Autonomous AI agents (Csaszar et al., 2026)", {"t": "Systems granted autonomy over tasks. SSI concerns how organisations commit and revise, whoever or whatever produces the analysis.", "span": 4}],
        ["Computational performance and technological sophistication", {"t": "Model scale, compute and tool quality. A firm can have high SSI with ordinary tools and low SSI with advanced ones; superior compute enters only as a boundary condition of P1.", "span": 4}],
        ["Algorithmic decision-making", {"t": "Decisions taken by algorithms. SSI includes the human authority that remains over consequential resources; algorithmic decisions are inputs or delegated tasks within it.", "span": 4}],
    ],
    "note": "Note: Entries summarise the central arguments of the cited works as they bear on this article; they do not report new findings. Source: author's conceptual analysis.",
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
     ["Relationship", "Among rivals with comparable analytical access, judgement, decision authority, commitment and recalibration explain more of the variation in adaptation quality than intelligence capability"],
     ["Mechanism", "Inputs available to all rivals on similar terms cannot sustain differences between them; access to analysis converges faster than the capacity to judge, fund and revise"],
     ["Antecedent", "Diffusion of general-purpose models and comparable access to data, implementation capacity and validation"],
     ["Actors and level", "Executive teams and allocation forums of rival firms; comparison across firms in the same market"],
     ["Timing and relation to other mechanisms", "Unfolds over adoption cycles; sets the condition under which P2 to P4 become the main sources of difference"],
     ["Boundary conditions", "Fails where proprietary data, compute or expertise keep effective analytical capability firm-specific"],
     ["Observable implications", "Decision and allocation measures gain explanatory weight relative to analytical measures as access widens"],
     ["Competing prediction", "Resource-based view: advantage moves to scarce complements such as data and compute; convergence view: shared tools homogenise outputs and narrow differences (Doshi & Hauser, 2024, at individual level)"],
     ["Contradicting evidence", "Intelligence capability explains adaptation as well or better after access widens among firms with comparable access"],
     ["Evidence here", f"Not tested. Top-10 share of the top 1,000 R&D budgets rose from {n(H['conc_top10_2011'], 1, True)} to {n(H['conc_top10_2024'], 1, True)} percent (2011 to 2024), which bears only on the concentration of complements"]),
    ("P2 Constraint amplification",
     ["Relationship", "With fixed decision-processing capacity, more analytical output lengthens the time to commitment decisions and raises the share of analyses that receive no decision"],
     ["Mechanism", "Candidate interpretations accumulate faster than forums can adjudicate them; volume is distinct from quality and relevance"],
     ["Antecedent", "Falling cost of generating analyses; fixed forum time and decision rights"],
     ["Actors and level", "Investment committees, executive teams and the analysts who supply them; decision forum"],
     ["Timing and relation to other mechanisms", "Short-run response to any rise in output; delays commitment and so conditions P3"],
     ["Boundary conditions", "Weakened by filtering, prioritisation, aggregation of evaluations and redesign of decision processes"],
     ["Observable implications", "Decision latency and the no-decision share rise with output when capacity is fixed"],
     ["Competing prediction", "Information-processing view: structures adjust to information load (Joseph & Gaba, 2020), so congestion is transitional; harder problems may attract more analysis and take longer for that reason"],
     ["Contradicting evidence", "Latency and the no-decision share unchanged or lower as output rises with capacity fixed"],
     ["Evidence here", "Not observed. Individual-level experimental evidence of overload (Kanis et al., 2026) does not establish organisational effects"]),
    ("P3 Commitment divergence",
     ["Relationship", "Commitments follow analysis more closely where the unit that controls the resources is accountable for acting on it; without independent challenge, commitments are faster but more often reversed or escalated"],
     ["Mechanism", "Authority, accountability, financing, complementary resources, risk preferences and governance differ among firms with similar analysis"],
     ["Antecedent", "Allocation of decision rights; redeployability; separation of evidence production from approval"],
     ["Actors and level", "Units holding capital authority, those who challenge them and boards; firm or business unit"],
     ["Timing and relation to other mechanisms", "At the point of commitment; its outputs become the commitments reviewed under P4"],
     ["Boundary conditions", "Requires similar opportunities; differences in opportunity sets produce divergence for other reasons"],
     ["Observable implications", "Dispersion of commitments among comparable firms related to authority and challenge; later reversal and escalation reveal differences in quality"],
     ["Competing prediction", "Business-model, demand and financing explanations: divergence follows opportunity sets and constraints, not authority"],
     ["Contradicting evidence", "Alignment of authority and accountability unrelated to the correspondence between analysis and commitment; reversal and escalation equally frequent with and without challenge"],
     ["Evidence here", f"Capex-intensity SD across 19 firms rose {n(H['disp_sd_change_2021_2025_pp'], 1)} points (FY2021 to FY2025), concentrated among five cloud and platform firms; authority and challenge unobserved"]),
    ("P4 Recalibration asymmetry",
     ["Relationship", "Criteria set before commitment produce closer correspondence between later evidence and response, including justified persistence"],
     ["Mechanism", "Review develops more slowly than analytical capability; ownership of a choice biases the reading of later evidence"],
     ["Antecedent", "Review criteria recorded at approval; independent review; incentives that do not penalise justified revision"],
     ["Actors and level", "Owners of commitments, reviewers and boards; commitment nested in firms"],
     ["Timing and relation to other mechanisms", "After commitment and recursive: revisions generate evidence that re-enters intelligence capability"],
     ["Boundary conditions", "Frequent revision may signal instability; lucrative positions can make revision rationally unattractive"],
     ["Observable implications", "Revision when premises fail and persistence when they hold, more often under predefined criteria"],
     ["Competing prediction", "Escalation research: persistence regardless of criteria; real options logic: staging itself improves outcomes, although sequencing, not low initial commitment or reallocation, was associated with new product sales (Klingebiel & Adner, 2015)"],
     ["Contradicting evidence", "No improvement in the correspondence between evidence and response under predefined criteria, or gains achieved only through more revisions"],
     ["Evidence here", "Not tested; cases show redirection, pausing and persistence whose quality cannot be judged without their stated premises"]),
    ("P5 Conditional complementarity",
     ["Relationship", "The effect of intelligence capability on adaptation quality rises with the other components, more strongly for irreversible commitments; for reversible commitments, recalibration partly substitutes for judgement"],
     ["Mechanism", "Upstream errors cannot be repaired downstream when commitments are irreversible; reversible commitments allow later correction"],
     ["Antecedent", "Reversibility of the commitment portfolio"],
     ["Actors and level", "The firm as a whole"],
     ["Timing and relation to other mechanisms", "Conditions the strength of P1 to P4"],
     ["Boundary conditions", "No functional form assumed; equal component levels need not be optimal"],
     ["Observable implications", "Positive interaction of component measures, larger for irreversible commitments"],
     ["Competing prediction", "Additive view: components contribute independently; common causes raise all components together"],
     ["Contradicting evidence", "No interaction, or an effect of intelligence capability independent of the other components for irreversible commitments"],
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
        ["Financial data", "SEC XBRL company facts", f"{int(H['sec_facts_rows']):,} facts; {int(H['sec_panel_rows']):,} annual period records; {int(H['sec_firm_years_all'])} firm-years in US dollars", "Capital intensity, operating margin, revenue growth",
         "Disclosure FY2020 to FY2024: 77 firm-years (23 firms); capital intensity 67 (20); margin 72 (21); growth 76 (22)"],
        ["R&D Scoreboard", "European Commission JRC", f"{int(H['jrc_rows']):,} company-years; {int(H['jrc_companies']):,} companies; 2003 to 2024", "Longitudinal association among the largest R&D investors",
         f"{int(H['jrc_analysis_firm_years']):,} firm-years ({int(H['jrc_analysis_companies']):,} companies); complete windows: {int(H['jrc_h3_complete_firm_years']):,} (3 years), {int(H['jrc_h5_complete_firm_years']):,} (5 years)"],
        ["AI model records", "Epoch AI", f"{int(H['epoch_records']):,} models; {int(H['epoch_with_compute']):,} with training compute", "Context: diffusion of models above a fixed compute threshold",
         f"Organisations with a model at or above 10^23 FLOP: {int(H['epoch_2020_cum_orgs'])} (2020), {int(H['epoch_2023_cum_orgs'])} (2023), {int(H['epoch_2025_cum_orgs'])} (2025)"],
        ["Investment series", "Quid via Stanford AI Index; CSET; Our World in Data", "Annual global totals by deal type, constant 2021 US dollars", "Context only; external deals, not internal spending",
         f"External corporate AI deals: {n(H['corp_total_2013_bn'])} billion (2013), {n(H['corp_total_2021_bn'])} billion (2021), {n(H['corp_total_2025_bn'])} billion (2025)"],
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
rows.append(["§E. Sensitivity of the change in dispersion, FY2021 to FY2025", "Firms", "Statistic", "FY2021", "FY2025", "Change", "95% interval"])
for r in dr.itertuples():
    rows.append([r.specification.replace("Excluding five hyperscale cloud providers", "Excluding the five cloud and platform firms").replace("(to FY2025)", "to FY2025").replace("Start year ", "From "), str(r.firms), r.statistic.upper(), n(r.fy2021, 2), n(r.fy2025, 2), n(r.change, 2), ci(r.boot_lo, r.boot_hi, 2, False)])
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
    rows.append([s_.replace("Excluding five hyperscalers", "Excluding the five cloud and platform firms")] + cells)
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
        ["Documented decision", "Expand data-centre capacity; earlier, restructure the phone hardware business with an impairment of about USD 7.6 billion on the acquired Nokia assets (Microsoft, 2015)",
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
        ["Subsequent revision", "Adopted a partner operating system in 2011; Microsoft completed its acquisition of the Devices and Services business on 25 April 2014 (Microsoft, 2014)", "Withdrawal visible here only as falling R&D; the decision record is not examined", "", ""],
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
    "note": "Note: Panel B gives its column headings in its first row. The framework is derived from the propositions and from research on AI governance and delegation (Grote et al., 2026; Puranam, 2021; Vanneste & Puranam, 2025). It has not been empirically validated. Source: author's analysis.",
})

pathlib.Path(sys.argv[2]).write_text(json.dumps(T, ensure_ascii=False, indent=1))
print(len(T), "tables")
