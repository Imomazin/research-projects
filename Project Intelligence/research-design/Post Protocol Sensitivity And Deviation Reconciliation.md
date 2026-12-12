# Post-protocol sensitivity analyses and deviation reconciliation

Recorded 29 November 2026 after the submitted manuscript draft and before author approval of any revised text. The frozen protocol (`Frozen Protocol.md`) and every result produced under it are unchanged. All analyses below are post-protocol sensitivity analyses. They were designed after the primary results were known and are reported as such.

## Why a point-in-time audit was run

The protocol enforced disclosure-date timing for ISRs and Project Papers but took several predictors from sources that describe projects as they stood when the data were downloaded in November 2026. A model that uses those fields at a decision point can see information that did not exist on that date. A shuffled-outcome test cannot detect this, because it breaks the link between predictors and outcome and says nothing about when a predictor value became known. The shuffled test is kept as a pipeline sanity check only.

## Audit findings by predictor

The full audit is in `results/strict/Availability Audit.csv` with supporting counts in `results/strict/Audit Evidence.json`.

| Predictor or design element | Finding | Strict treatment |
|---|---|---|
| Commitment amount | The Projects API gives the current commitment. It differs from net commitment as of the decision date by more than 10% for 12.1% of projects at D1 and 20.7% at D2 | Replaced by original commitment minus cancellations to date from the monthly IBRD and IDA statements |
| Region | No country changes region in the IEG file, yet 484 approvals from FY2011 to FY2014 carry region names introduced after 2020 | Excluded |
| Practice group | 162 of 181 countries show more than one value and 9 approvals from FY2011 to FY2013 are labelled Digital, a group created later | Excluded |
| Lending group | Current country classification applied to all years (4 countries vary) | Excluded |
| FCS status | Recorded at evaluation; varies within 51 countries | Excluded |
| Government effectiveness | Single WGI vintage downloaded 25 September 2026, which revises the back-series | Excluded from prediction; kept in H2 and H3 association models with a caveat |
| Original closing date | 96.6% of projects have one value across ISRs; for 11 projects at D1 and 5 at D2 the ISR that first reports it was disclosed after the decision date | Those projects excluded |
| ISR availability | Disclosure date minus archive date: median 0 days over 11,044 ISRs; 6.6% negative; 0.03% over one year | Disclosure date rule retained |
| Training outcomes | At the median test project 73.2% (D1) and 45.0% (D2) of training labels were evaluated after the test decision date | Rolling-origin design added |

## Strict as-of specification

Strict features are built by `code/pipeline/Build As Of Features.py`. B1 is the latest PDO and IP ratings. B2 adds disbursed share and log net commitment as of the decision date. I adds the trajectory, cadence and response signals of the protocol without government effectiveness. No categorical classification enters any model. The strict samples are 1,788 projects at D1 (train 1,044 with 199 events; test 744 with 132) and 1,754 at D2 (train 1,033 with 191; test 721 with 122).

The rolling-origin design trains on projects whose first evaluation was in or before fiscal year Y−1 and whose decision date falls before fiscal year Y, then tests on projects whose decision date falls in Y. Folds need at least 80 training events. Test years run from FY2021 to FY2024 at D1 and FY2021 to FY2025 at D2. Pooled rolling-origin test sets hold 331 projects (67 events) at D1 and 591 (104 events) at D2.

## Reconciliation of deviations from the frozen protocol

Items 1 to 8 are in the protocol deviation log. Items 9 onward are new.

9. Capacity figure in the submitted draft. The draft reported the H4 recall difference as −3.6 points. That is the bootstrap mean. The point estimate is −3.0 points (bootstrap interval −11.8 to 4.3). Both are now reported separately for every paired comparison.
10. Shuffled-outcome test. The protocol lists it as a leakage test. It is reinterpreted as a pipeline sanity check. The claim that predictors contain no post-decision information now rests on the predictor-level audit and the strict specification.
11. Availability-lag figure. The protocol cites a pilot median of 15.5 days between archive and disclosure dates. On the full set of 11,044 ISRs with both dates the median is 0 days. The disclosure-date rule is unaffected.
12. Region, practice group, lending group and FCS status were protocol predictors in B2 and I and adjustment variables in H2. They are excluded in the strict specification because they are evaluation-time or current classifications.
13. Government effectiveness was a protocol predictor in I. It is excluded from strict prediction because the 2026 vintage revises historical estimates.
14. Commitment was taken from the current Projects API amount. The strict specification uses net commitment as of the decision date.
15. Training labels. The protocol's chronological split by approval year allowed training on outcomes evaluated after test decision dates. The rolling-origin design removes this.
16. Common-cohort comparison of D1 and D2, full metrics for every model, alternative warning definitions, restructuring classes, reporting-gap adjustments, severity subsets, severe-warning diagnostics and UK dependence checks were not in the protocol. All are post-protocol.
17. Restructuring classes (extension only, substantive, Level 2) use keyword rules on Project Paper text that have not been validated against a manual reading. They are exploratory.

## What changed in the conclusions

| Hypothesis or claim | Protocol result | Strict and rolling-origin result | Status |
|---|---|---|---|
| H1 incremental AUROC at D1 | +0.012 (−0.018 to 0.042) | +0.024 (−0.007 to 0.055) chronological; +0.017 (−0.018 to 0.054) rolling-origin | Unsupported in all designs |
| Secondary: increment at D2 | +0.033 (0.009 to 0.058) | +0.022 (0.001 to 0.044) chronological; +0.019 (−0.008 to 0.046) rolling-origin | Weakened |
| Growth in increment D2 minus D1, common cohort | +0.025 (−0.001 to 0.050), 724 projects | +0.006 (−0.024 to 0.036), 719 projects | Not supported under strict specification |
| Rise in AUROC of I from D1 to D2 | +0.130 (0.087 to 0.174) | +0.131 (0.086 to 0.176) | Robust |
| H4 recall at 20% capacity, D1 | −3.0 points (bootstrap mean −3.6; −11.8 to 4.3) | −2.3 (−8.8 to 3.8) chronological; −6.0 (−14.8 to 3.4) rolling-origin | Unsupported in all designs |
| H2 early restructuring after first warning | OR 0.95 (0.65 to 1.38) | OR 0.94 (0.66 to 1.34) | Unsupported |
| Severe-warning subgroup | OR 0.22 (0.06 to 0.74) | OR 0.32 (0.12 to 0.81); IPW 0.39 (0.16 to 0.76) | Exploratory lead |
| H3 moderation by government effectiveness | OR 1.02 (0.75 to 1.40) | OR 1.10 (0.83 to 1.47) | Unsupported |
| Government effectiveness main effect | OR 0.80 (0.65 to 0.98) | OR 0.81 (0.62 to 1.05) | Not robust; withdraw |
| UK transportability | −0.041 (−0.072 to −0.010) | −0.041 (−0.073 to −0.010) with project-cluster bootstrap | Adverse and robust |

## Severe-warning subgroup diagnostics

Among 146 projects whose first warning was Unsatisfactory or worse (61 events), propensity scores overlap across most of the range and 98.6% of projects fall between 0.05 and 0.95. Stabilised inverse probability weights trimmed at the 1st and 99th percentiles bring standardised mean differences below 0.10 for all covariates except the worst rating at warning (0.17 after weighting). The odds ratio is below 1 in 99.9% of 1,000 project-cluster bootstrap resamples (median 0.28) and lies between 0.19 and 0.39 when each region is left out in turn. An unmeasured confounder would need a risk-ratio association of about 3.0 with both exposure and outcome to explain away the point estimate and about 1.5 to move the confidence limit to 1. Confounding by indication remains the main threat because managers choose to restructure after seeing problems that the public record does not capture.

## UK analysis

The UK panel holds 999 project-release rows from 405 projects (median 2 rows per project, maximum 12). Of the linked intervals 951 are one year and 48 are two years. The adverse result holds with a project-cluster bootstrap, with interval and scale-era indicators and on consecutive releases only. Split by rating-scale era the five-point period (76 test rows) is negative and the three-point period (178 test rows) has an interval that crosses zero.

## Files

Scripts: `code/pipeline/Build As Of Features.py`, `code/analysis/Run Strict Analyses.py`, `code/analysis/Run Strict Response Timing.py`, `code/analysis/Run Strict UK Validation.py`. Outputs: `results/strict/`. The evidence-to-claim matrix (`results/Evidence Dossier.csv`) records the original status and the status after audit for every claim.
