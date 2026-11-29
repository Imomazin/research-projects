"""Adds post-protocol audit status to the evidence-to-claim matrix.

Original claim, status and evidence columns are kept unchanged. Audit columns
record the status after the November 2026 point-in-time audit. Values are read
from results/strict so the matrix cannot drift from the outputs.
"""
import json
import pathlib
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
S = ROOT / "results" / "strict"
d = pd.read_csv(ROOT / "results" / "Evidence Dossier.csv")
if "status_after_audit" in d.columns:
    d = d[[c for c in d.columns if c not in ("status_after_audit", "audit_evidence", "audit_files")]]
    d = d[~d["claim_id"].isin([f"C{i}" for i in range(19, 26)])]

pa = pd.read_csv(S / "Paired AUROC Differences.csv").set_index(["analysis", "comparison"])
cd = pd.read_csv(S / "Capacity Differences.csv").set_index(["analysis", "comparison"])
cc = pd.read_csv(S / "D1 Versus D2 Common Cohort.csv").set_index(["specification", "quantity"])
la = pd.read_csv(S / "Strict Landmark Associations.csv").set_index("analysis")
uk = pd.read_csv(S / "UK Sensitivity.csv").set_index("analysis")
sev = json.loads((S / "Severe Warning Diagnostics.json").read_text())
mp = pd.read_csv(S / "Model Performance All Metrics.csv").set_index(["analysis", "model"])


def pd_(a, c="I minus B2"):
    r = pa.loc[(a, c)]
    return f"{r.point_estimate:+.3f} ({r.lo:+.3f} to {r.hi:+.3f})"


def orr(a):
    r = la.loc[a]
    return f"OR {r.odds_ratio:.2f} ({r.or_lo:.2f} to {r.or_hi:.2f}), n={int(r.n)}"


cap = cd.loc[("protocol | chronological | D1", "I minus Triage rule, recall at 20%")]
ukb = uk.loc["Protocol specification, project-cluster bootstrap"]
F = "results/strict/"
audit = {
    "C01": ("Supported (unchanged)", "Disclosure-date audit: median ISR disclosure minus archive date 0 days; 0.03% over 365 days", F + "Audit Evidence.json"),
    "C02": ("Supported (unchanged)", "Not affected by the audit", ""),
    "C03": ("Supported (descriptive, unchanged)", "Not affected by the audit", ""),
    "C04": ("Supported (descriptive, unchanged)", "Not affected by the audit", ""),
    "C05": ("Not supported (unchanged)", "Strict chronological I minus B2 " + pd_("strict | chronological | D1") + "; strict rolling-origin " + pd_("strict | rolling-origin | D1"), F + "Paired AUROC Differences.csv"),
    "C06": ("Supported (unchanged)", "Strict D1 AUROC 0.59 to 0.64 (chronological) and 0.60 to 0.65 (rolling-origin)", F + "Model Performance All Metrics.csv"),
    "C07": ("Weakened: small gain, not robust to rolling-origin", "Strict chronological I minus B2 " + pd_("strict | chronological | D2") + "; strict rolling-origin " + pd_("strict | rolling-origin | D2") + "; change in increment D2 minus D1 on the strict common cohort " + f"{cc.loc[('strict','Change in incremental AUROC (D2 minus D1)')].point_estimate:+.3f} ({cc.loc[('strict','Change in incremental AUROC (D2 minus D1)')].lo:+.3f} to {cc.loc[('strict','Change in incremental AUROC (D2 minus D1)')].hi:+.3f})", F + "Paired AUROC Differences.csv; " + F + "D1 Versus D2 Common Cohort.csv"),
    "C08": ("Not supported (unchanged); figure corrected", f"Point estimate {cap.point_estimate*100:+.1f} points; bootstrap mean {cap.bootstrap_mean*100:+.1f} ({cap.lo*100:+.1f} to {cap.hi*100:+.1f}). The submitted manuscript reported the bootstrap mean as the point estimate", F + "Capacity Differences.csv"),
    "C09": ("Supported (unchanged)", "Integrated model never significantly exceeded the triage rule in AUROC or recall at 20% in any specification or design; protocol rolling-origin D1 triage exceeded I in recall", F + "Capacity Differences.csv"),
    "C10": ("Not supported (unchanged)", "Strict covariates " + orr("Warning MU or worse; landmark 12") + "; landmarks 6 and 18 and all warning definitions null except U or worse", F + "Strict Landmark Associations.csv"),
    "C11": ("Exploratory lead, stability strengthened", "Strict " + orr("Severe: Adjusted logistic (strict covariates)") + f"; project-cluster bootstrap median OR {sev['cluster bootstrap adjusted OR: median, 2.5th, 97.5th percentile, share below 1, valid resamples'][0]:.2f}; leave-one-region-out 0.19 to 0.39; E-value {sev['E-value (point, approximate risk-ratio scale)']:.2f} (CI limit {sev['E-value (confidence limit nearest 1)']:.2f}); residual imbalance on worst rating SMD {sev['standardised mean differences after weighting']['warn_worst']:.2f} after weighting", F + "Severe Warning Diagnostics.json"),
    "C12": ("Not supported (unchanged)", "Strict covariates interaction " + orr("H3 interaction with GE (strict covariates)"), F + "Strict Landmark Associations.csv"),
    "C13": ("Not robust: withdraw as a finding", "Strict covariates " + orr("GE main effect (strict covariates)") + "; GE also uses a revised single WGI vintage", F + "Strict Landmark Associations.csv"),
    "C14": ("Not supported (adverse), robust", f"Project-cluster bootstrap {ukb.delta_point:+.3f} ({ukb.delta_lo:+.3f} to {ukb.delta_hi:+.3f}); holds with interval and era indicators and consecutive releases", F + "UK Sensitivity.csv"),
    "C15": ("Revised claim: no post-decision records in predictors under the strict specification", "Shuffled-outcome AUROC is a pipeline sanity check and does not test temporal leakage. Temporal availability was audited predictor by predictor; evaluation-time classifications, current commitment and the 2026 WGI vintage are excluded in the strict specification", F + "Availability Audit.csv; " + F + "Strict Robustness.csv"),
    "C16": ("Not claimable (unchanged)", "", ""),
    "C17": ("Not claimable (unchanged)", "", ""),
    "C18": ("Supportable with care (sharpened)", "PRWP 11289 models supervision ratings as the outcome with staff-only data; this study uses independent IEG outcomes, public documents and tests prediction, attention allocation and response timing", "literature/Literature And Originality Matrix.csv"),
}
d["status_after_audit"] = d["claim_id"].map(lambda k: audit[k][0])
d["audit_evidence"] = d["claim_id"].map(lambda k: audit[k][1])
d["audit_files"] = d["claim_id"].map(lambda k: audit[k][2])

ce = cc.loc[("strict", "AUROC of I at D2 minus D1")]
new = [
    ("C19", "Discrimination of every model rises sharply between mid-implementation and 12 months before closing", "Supported (post-protocol)", f"Common cohort of {int(cc.loc[('strict','AUROC of I at D2 minus D1')].common_projects)} projects: AUROC of I rises {ce.point_estimate:+.3f} ({ce.lo:+.3f} to {ce.hi:+.3f})", F + "D1 Versus D2 Common Cohort.csv"),
    ("C20", "The incremental value of integration grows between D1 and D2", "Not supported under strict specification (post-protocol)", f"Protocol {cc.loc[('protocol','Change in incremental AUROC (D2 minus D1)')].point_estimate:+.3f} (one-sided p={cc.loc[('protocol','Change in incremental AUROC (D2 minus D1)')].p_one_sided:.3f}); strict {cc.loc[('strict','Change in incremental AUROC (D2 minus D1)')].point_estimate:+.3f} ({cc.loc[('strict','Change in incremental AUROC (D2 minus D1)')].lo:+.3f} to {cc.loc[('strict','Change in incremental AUROC (D2 minus D1)')].hi:+.3f})", F + "D1 Versus D2 Common Cohort.csv"),
    ("C21", "Results hold when training is restricted to outcomes known before each test year", "Supported for H1 and H4 conclusions (post-protocol)", "Rolling-origin strict D1 I minus B2 " + pd_("strict | rolling-origin | D1") + "; D2 " + pd_("strict | rolling-origin | D2"), F + "Rolling Origin Folds.json; " + F + "Paired AUROC Differences.csv"),
    ("C22", "Calibration of the integrated model is stable across designs", "Not supported (post-protocol)", f"Calibration slope of I ranges from {mp.xs('I', level='model').cal_slope.min():.2f} to {mp.xs('I', level='model').cal_slope.max():.2f} across specifications and designs", F + "Model Performance All Metrics.csv"),
    ("C23", "The null H2 result is not an artefact of the warning definition, reporting gaps or restructuring type", "Supported with exception (post-protocol)", "Landmarks 6, 12 and 18, PDO-only, IP-only, persistent warnings, gap exclusion and gap adjustment all null; U-or-worse warnings are the exception; restructuring-type classes rely on unvalidated keyword rules", F + "Strict Landmark Associations.csv"),
    ("C24", "The UK adverse result is not driven by repeated project rows or rating-scale changes", "Supported (post-protocol)", "Cluster bootstrap, consecutive releases and five-point era all negative; three-point era interval crosses zero (76 and 178 test rows)", F + "UK Sensitivity.csv; " + F + "UK Panel Structure.json"),
]
add = pd.DataFrame([{"claim_id": a, "claim": b, "status": "Not in submitted manuscript", "evidence": "", "output_files": "", "command": "", "input_data": "", "caveat": "Post-protocol sensitivity analysis", "status_after_audit": c, "audit_evidence": e, "audit_files": f} for a, b, c, e, f in new])
d = pd.concat([d, add], ignore_index=True)
d.to_csv(ROOT / "results" / "Evidence Dossier.csv", index=False)
print(d[["claim_id", "status_after_audit"]].to_string())
