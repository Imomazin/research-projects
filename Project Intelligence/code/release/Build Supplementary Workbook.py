"""Builds the supplementary results workbook from results/strict and the evidence matrix.

Run: python "code/release/Build Supplementary Workbook.py" <output path>
"""
import json
import sys
from pathlib import Path

import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

P = Path(__file__).resolve().parents[2]
S = P / "results" / "strict"
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else P / "results" / "Project Intelligence Supplementary Results.xlsx"
FONT = "Calibri Light"
F = Font(name=FONT, size=10.5, color="000000")
FB = Font(name=FONT, size=10.5, color="000000", bold=True)
HEAD = PatternFill("solid", fgColor="D9D9D9")
ALT = PatternFill("solid", fgColor="F2F2F2")
WRAP = Alignment(wrap_text=True, vertical="top")


def split_analysis(a):
    parts = [x.strip() for x in str(a).split("|")]
    return (parts + ["", "", ""])[:3]


def model_performance():
    d = pd.read_csv(S / "Model Performance All Metrics.csv")
    sp = d.analysis.map(split_analysis)
    out = pd.DataFrame({"Specification": sp.str[0].str.title(), "Design": sp.str[1].str.capitalize(), "Decision Point": sp.str[2],
                        "Model": d.model, "Test Projects": d.n, "Events": d.events})
    for m, lab in [("auroc", "AUROC"), ("auprc", "AUPRC"), ("brier", "Brier Score"), ("cal_intercept", "Calibration Intercept"), ("cal_slope", "Calibration Slope")]:
        out[lab] = d[m]
        out[lab + " Lower"] = d[m + "_lo"]
        out[lab + " Upper"] = d[m + "_hi"]
    return out


def comparisons():
    rows = []
    for f, table in [("Paired AUROC Differences.csv", "AUROC difference"), ("Capacity Differences.csv", "Recall difference at 20% capacity")]:
        d = pd.read_csv(S / f)
        for _, r in d.iterrows():
            sp, de, dp = split_analysis(r.analysis)
            rows.append({"Table": table, "Specification": sp.title(), "Design": de.capitalize(), "Decision Point": dp, "Comparison": r.comparison.replace(", recall at 20%", ""),
                         "Point Estimate": r.point_estimate, "Bootstrap Mean": r.bootstrap_mean, "Lower": r.lo, "Upper": r.hi, "One-Sided p": r.p_one_sided, "Projects": None, "Events": None})
    d = pd.read_csv(S / "D1 Versus D2 Common Cohort.csv")
    for _, r in d.iterrows():
        rows.append({"Table": "Common cohort D1 and D2", "Specification": r.specification.title(), "Design": "Chronological", "Decision Point": "D1 and D2", "Comparison": r.quantity,
                     "Point Estimate": r.point_estimate, "Bootstrap Mean": r.bootstrap_mean, "Lower": r.lo, "Upper": r.hi, "One-Sided p": r.p_one_sided, "Projects": r.common_projects, "Events": r.events})
    d = pd.read_csv(S / "UK Sensitivity.csv")
    for _, r in d.iterrows():
        rows.append({"Table": "UK transportability", "Specification": r.analysis, "Design": "Release split (train to 2019)", "Decision Point": "Next release", "Comparison": "Integrated minus baseline AUROC",
                     "Point Estimate": r.delta_point, "Bootstrap Mean": r.delta_bootstrap_mean, "Lower": r.delta_lo, "Upper": r.delta_hi, "One-Sided p": None, "Projects": r.test_projects, "Events": r.events_test})
    return pd.DataFrame(rows)


def associations():
    d = pd.read_csv(S / "Strict Landmark Associations.csv")
    out = pd.DataFrame({"Analysis": d.analysis, "Projects": d.n, "Events": d.events, "Exposed": d.exposed, "Odds Ratio": d.odds_ratio, "Lower": d.or_lo, "Upper": d.or_hi,
                        "p Value": d.p_value, "Risk Difference": d.risk_difference, "Risk Difference Lower": d.rd_lo, "Risk Difference Upper": d.rd_hi})
    sev = json.loads((S / "Severe Warning Diagnostics.json").read_text())
    extra = []
    b = sev["cluster bootstrap adjusted OR: median, 2.5th, 97.5th percentile, share below 1, valid resamples"]
    extra.append({"Analysis": "Severe: project-cluster bootstrap (1,000 resamples), median OR", "Odds Ratio": b[0], "Lower": b[1], "Upper": b[2]})
    extra.append({"Analysis": "Severe: share of bootstrap resamples with OR below 1", "Odds Ratio": b[3]})
    for k, v in sev["leave-one-region-out adjusted OR"].items():
        extra.append({"Analysis": f"Severe: leave out {k}", "Odds Ratio": v})
    extra.append({"Analysis": "Severe: E-value for point estimate (risk-ratio scale)", "Odds Ratio": sev["E-value (point, approximate risk-ratio scale)"]})
    extra.append({"Analysis": "Severe: E-value for confidence limit nearest 1", "Odds Ratio": sev["E-value (confidence limit nearest 1)"]})
    extra.append({"Analysis": "Severe: share of projects with propensity 0.05 to 0.95", "Odds Ratio": sev["share in common support 0.05 to 0.95"]})
    for k in sev["standardised mean differences before weighting"]:
        extra.append({"Analysis": f"Severe: standardised mean difference, {k}, before and after weighting",
                      "Odds Ratio": sev["standardised mean differences before weighting"][k], "Lower": sev["standardised mean differences after weighting"][k]})
    return pd.concat([out, pd.DataFrame(extra)], ignore_index=True)


def metadata():
    a = json.loads((S / "Audit Evidence.json").read_text())
    s = pd.read_csv(S / "Strict Sample Sizes.csv")
    rows = [
        ("Workbook", "Supplementary results for Project Intelligence: post-protocol point-in-time audit and sensitivity analyses"),
        ("Prepared", "29 November 2026"),
        ("Status", "Post-protocol sensitivity analyses. Protocol results are unchanged and remain in the repository under results/"),
        ("Primary data", "World Bank Projects API, IEG Project Performance Ratings (as of 27 November 2026), Implementation Status and Results Reports and Project Papers (Documents and Reports API), IBRD and IDA monthly statements, Worldwide Governance Indicators (vintage 25 September 2026), UK Government Major Projects Portfolio releases 2013 to 2026"),
        ("Strict sample D1", f"{int(s.iloc[0].projects_strict)} projects; train {int(s.iloc[0].train)} ({int(s.iloc[0].train_events)} events); test {int(s.iloc[0].test)} ({int(s.iloc[0].test_events)} events)"),
        ("Strict sample D2", f"{int(s.iloc[1].projects_strict)} projects; train {int(s.iloc[1].train)} ({int(s.iloc[1].train_events)} events); test {int(s.iloc[1].test)} ({int(s.iloc[1].test_events)} events)"),
        ("Training labels unavailable at test date", f"D1 {a['D1: share of training labels not yet available at test decision dates (median over test projects)']:.1%}; D2 {a['D2: share of training labels not yet available at test decision dates (median over test projects)']:.1%} (median over test projects)"),
        ("Uncertainty", "2,000 project-level bootstrap resamples of the test set for model metrics and paired differences; 1,000 project-cluster resamples for the severe-warning subgroup; UK intervals resample projects rather than rows"),
        ("Point estimate and bootstrap mean", "Point estimates are computed on the observed test set. Bootstrap means are reported separately and are not substitutes for the point estimate"),
        ("Shuffled-outcome test", "Pipeline sanity check only. It does not test temporal leakage; temporal availability is addressed by the Availability Audit sheet and the strict specification"),
        ("Software", "Python 3.13, scikit-learn, statsmodels, pandas, numpy; versions in code/Requirements Lock.txt; seed 20261129"),
        ("Code", "code/pipeline/Build As Of Features.py; code/analysis/Run Strict Analyses.py; Run Strict Response Timing.py; Run Strict UK Validation.py"),
        ("Sheets", "Model Performance; Comparisons; Associations; Availability Audit; Evidence Matrix; Data Dictionary"),
    ]
    return pd.DataFrame(rows, columns=["Item", "Description"])


def dictionary():
    rows = [
        ("Specification", "Protocol: predictors as frozen. Strict: only values available as of the decision date; no evaluation-time classifications, current commitment or WGI"),
        ("Design", "Chronological: train on approvals FY2011 to FY2015 and test on approvals FY2016 or later, as in the protocol. Rolling-origin: for each test fiscal year train only on outcomes evaluated in earlier years with decision dates before that year"),
        ("Decision Point", "D1: midpoint of the originally planned implementation period. D2: 12 months before the original closing date"),
        ("B1, B2, I, Triage rule", "B1 latest PDO and IP ratings. B2 adds disbursed share and commitment (plus classifications in the protocol specification). I adds trajectory, cadence and response signals. Triage rule ranks by lowest latest rating then highest risk"),
        ("AUROC", "Area under the receiver operating characteristic curve"),
        ("AUPRC", "Area under the precision-recall curve"),
        ("Brier Score", "Mean squared error of predicted probabilities"),
        ("Calibration Intercept and Slope", "From logistic recalibration of the outcome on the logit of predicted risk; ideal values 0 and 1"),
        ("Point Estimate", "Statistic on the observed test set"),
        ("Bootstrap Mean", "Mean of the statistic over bootstrap resamples"),
        ("Lower and Upper", "2.5th and 97.5th bootstrap percentiles, or the 95% Wald interval for odds ratios"),
        ("One-Sided p", "Share of bootstrap resamples with a difference at or below zero"),
        ("Odds Ratio", "Adjusted odds of an unsatisfactory IEG outcome for projects restructured within 12 months of first warning against those not restructured. For diagnostic rows the column holds the stated statistic"),
        ("Risk Difference", "Weighted difference in outcome probability (IPW rows only)"),
        ("Evidence Matrix status", "Original status as reported in the submitted draft and status after the post-protocol audit"),
    ]
    return pd.DataFrame(rows, columns=["Field", "Definition"])


def write(ws, df, widths=None, num_cols=()):
    ws.sheet_view.showGridLines = False
    ws.sheet_properties.tabColor = "BFBFBF"
    cols = list(df.columns)
    for j, c in enumerate(cols, 1):
        cell = ws.cell(row=1, column=j, value=c)
        cell.font, cell.fill, cell.alignment = FB, HEAD, WRAP
    for i, row in enumerate(df.itertuples(index=False), 2):
        for j, v in enumerate(row, 1):
            if isinstance(v, float) and pd.isna(v):
                v = None
            cell = ws.cell(row=i, column=j, value=v)
            cell.font, cell.alignment = F, WRAP
            if i % 2 == 1:
                cell.fill = ALT
            if isinstance(v, float):
                cell.number_format = "0.000"
    for j, c in enumerate(cols, 1):
        w = (widths or {}).get(c)
        if w is None:
            longest = max([len(str(c))] + [len(str(x)) for x in df[c].head(200)])
            w = min(max(10, longest * 0.95 + 2), 60)
        ws.column_dimensions[get_column_letter(j)].width = w
    import math
    for i in range(1, len(df) + 2):
        lines = 1
        for j in range(1, len(cols) + 1):
            v = ws.cell(row=i, column=j).value
            if v is None:
                continue
            txt = f"{v:.3f}" if isinstance(v, float) else str(v)
            lines = max(lines, math.ceil(len(txt) / max(ws.column_dimensions[get_column_letter(j)].width * 1.05, 1)))
        ws.row_dimensions[i].height = 15 * lines + 2
    ws.freeze_panes = "B2" if len(cols) > 6 else "A2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(cols))}{len(df) + 1}"


def main():
    wb = Workbook()
    wb.remove(wb.active)
    ev = pd.read_csv(P / "results" / "Evidence Dossier.csv")
    ev = ev.rename(columns={"claim_id": "Claim", "claim": "Claim Text", "status": "Status In Submitted Draft", "evidence": "Evidence In Submitted Draft",
                            "status_after_audit": "Status After Audit", "audit_evidence": "Evidence After Audit", "audit_files": "Audit Files", "caveat": "Caveat"})
    ev = ev[["Claim", "Claim Text", "Status In Submitted Draft", "Evidence In Submitted Draft", "Status After Audit", "Evidence After Audit", "Audit Files", "Caveat"]]
    sheets = [
        ("Metadata", metadata(), {"Item": 34, "Description": 110}),
        ("Model Performance", model_performance(), {"Specification": 13, "Design": 15, "Decision Point": 10, "Model": 12}),
        ("Comparisons", comparisons(), {"Table": 24, "Specification": 34, "Design": 18, "Comparison": 34}),
        ("Associations", associations(), {"Analysis": 58}),
        ("Availability Audit", pd.read_csv(S / "Availability Audit.csv"), {"Predictor or design element": 36, "Source": 24, "Timestamp used": 32, "Point-in-time status": 40, "Strict specification": 44}),
        ("Evidence Matrix", ev, {"Claim": 8, "Claim Text": 40, "Status In Submitted Draft": 22, "Evidence In Submitted Draft": 44, "Status After Audit": 28, "Evidence After Audit": 60, "Audit Files": 34, "Caveat": 30}),
        ("Data Dictionary", dictionary(), {"Field": 30, "Definition": 110}),
    ]
    for name, df, w in sheets:
        write(wb.create_sheet(name), df, w)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT)
    print(OUT)


if __name__ == "__main__":
    main()
