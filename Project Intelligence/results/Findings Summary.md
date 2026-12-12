# Empirical findings under Frozen Protocol v1.0

Snapshot 29 November 2026. All four primary hypotheses fail after Holm adjustment. The useful result is a pattern: public supervision signals say little about final outcomes at mid-implementation, become informative closer to completion and a transparent rating rule matches statistical integration when review capacity is fixed. Every number below is in the named output file. Associations are observational.

## Data and measurement

The World Bank evidence base comprises 57,754 deduplicated ISRs (59,918 parsed) and 11,175 response events (9,351 restructurings and 1,824 additional financings) for projects in the Documents and Reports index, joined to 12,680 IEG evaluation rows and IBRD and IDA monthly loan statements from April 2011. Current PDO ratings were extracted from 95.4% of ISRs, IP from 97.6% and overall risk from 81.0% (`results/validation/Validation Ledger.csv`).

Extraction reliability, from the same ledger:

| Check | Pairs or documents | Agreement |
|---|---|---|
| PDO Current in ISR k equals Previous in ISR k+1 | 47,051 | 99.93% |
| IP chain consistency | 48,448 | 99.92% |
| Risk chain consistency | 37,439 | 98.88% |
| Last extracted PDO against World Bank Projects API latest rating | 6,194 | 99.85% |
| Last extracted IP against Projects API latest rating | 6,437 | 99.86% |
| Text against PDF reading, independent random sample of 693 ISRs | 127 to 433 per field and layout | 100% |

The restructuring content flags (closing date extension, reallocation, cancellation and so on) are keyword rules that have not been validated against a manual reading. They are reported only as descriptive shares in `results/descriptives/Restructuring Content Shares.csv` and are not used in any model.

## Descriptive evidence

The share of ISRs with PDO or IP at Moderately Unsatisfactory or worse stayed between 12.9% and 21.8% a year from 2011 to 2026. Over the same period the share with overall risk rated Substantial or High rose from 7.9% in 2011 to 66.5% in 2019 and was 61.6% in 2025 (`results/descriptives/ISR Coverage And Ratings By Year.csv`; figure `Warning Signals By Year`). Performance ratings and risk ratings therefore carry different information over time, which matters for any escalation rule built on them.

In the primary cohort (1,825 projects with a rated first ICRR before the date filter), 337 (18.5%) had an unsatisfactory-side outcome: 211 Moderately Unsatisfactory, 83 Unsatisfactory and 43 Highly Unsatisfactory (`results/descriptives/Outcome Distribution C1.csv`).

Of 2,031 projects in the response-timing cohort that received a first warning, the cumulative incidence of a disclosed restructuring was 12.9% by 6 months, 28.3% by 12 months, 50.4% by 24 months and 65.1% by 36 months. Among those restructured, the median time from first warning was 17.3 months; 343 closed without a restructuring after the warning (`results/response timing/Response Timing Summary.json`; figure `Warning To Restructuring`).

## RQ1 and H1: incremental predictive value

At the primary decision point (midpoint of planned implementation), on 749 test projects approved FY2016 or later with 132 unsatisfactory outcomes (`results/primary D1/Model Performance.csv`):

| Model | AUROC (95% CI) | AUPRC | Brier | Calibration slope |
|---|---|---|---|---|
| B1 lagged rating | 0.597 (0.545 to 0.651) | 0.228 | 0.143 | 1.01 |
| B2 ratings and delivery metrics | 0.606 (0.553 to 0.655) | 0.239 | 0.146 | 0.55 |
| I integrated signals | 0.618 (0.566 to 0.667) | 0.272 | 0.142 | 0.70 |
| I gradient boosting | 0.616 (0.561 to 0.667) | 0.267 | 0.142 | 0.69 |
| Rules-based triage ranking | 0.640 (0.587 to 0.694) | 0.285 | n/a | n/a |

I minus B2: +0.012 AUROC (95% CI −0.018 to 0.042), one-sided p = 0.22 (`Paired AUROC Differences.csv`). H1 is not supported. Calibration slopes below one for B2 and I show that the training-cohort models are too confident on the later cohort.

At the secondary decision point (12 months before original closing), on 724 test projects with 122 events (`results/primary D2`): B1 0.711, B2 0.708, I 0.741 and triage 0.737. I minus B2 is +0.034 (0.009 to 0.058), one-sided p = 0.002 and the integrated model is well calibrated (slope 1.01, intercept −0.07). Gradient boosting was not fitted at D2 because the training cohort had 192 events, below the pre-set 200.

## RQ4 and H4: fixed review capacity

At mid-implementation with capacity for 20% of the active test portfolio (150 projects), the integrated ranking captured 28.8% of unsatisfactory-outcome projects (95% CI 21.4% to 35.8%) and the rules-based triage 31.8% (25.0% to 39.4%). The difference is −3.6 points (−11.8 to +4.3), one-sided p = 0.83. H4 is not supported. Triage was ahead at all three capacities at D1 and level with the integrated ranking at 30% capacity at D2 (61.5% each) (`Capacity Simulation.csv`; figure `Capacity Simulation D1`). These are hypothetical review policies, not realised benefits.

## RQ2 and H2: response timing and outcomes

Landmark design 12 months after first warning, 994 warned projects open at the landmark, 266 unsatisfactory outcomes, 245 restructured within the window (`results/response timing/Landmark Associations.csv`): unadjusted OR 0.93 (0.67 to 1.29); adjusted OR 0.95 (0.65 to 1.38), p = 0.78; adjusted risk difference −1.0 percentage point. Landmarks at 6 and 18 months give adjusted ORs of 0.85 and 0.91 with intervals spanning one. H2 is not supported.

Pre-specified sensitivity with the warning threshold at Unsatisfactory or worse: 146 projects, 61 unsatisfactory outcomes, adjusted OR 0.22 (0.06 to 0.74), p = 0.015, with 31.9% unsatisfactory among those restructured early against 46.5% among the rest. The sample is small, the interval is wide, propensity scores for the unexposed include values near zero (limited overlap) and this is one of several sensitivity tests, so it is a lead for a confirmatory design rather than a finding.

## RQ3 and H3: governance context

Interaction between early restructuring and standardised government effectiveness: OR 1.02 (0.75 to 1.40), p = 0.88. H3 is not supported; results with regulatory quality are the same (OR 1.01, `results/robustness/Landmark With Regulatory Quality.csv`). Government effectiveness itself is associated with lower odds of an unsatisfactory outcome among warned projects: OR 0.80 per standard deviation (0.65 to 0.98), p = 0.029. In the severe-warning sensitivity the interaction is OR 6.67 (1.24 to 35.9), meaning the early-restructuring association there is concentrated in lower-effectiveness settings; with 135 projects this is exploratory.

## Multiplicity

Holm-adjusted p-values: H1 0.87, H2 1.00, H3 1.00, H4 1.00 (`results/robustness/Primary Hypotheses Holm.csv`).

## External transportability test (UK GMPP)

Project-release panel from 12 releases (2013 to 2024 as predictor years), 405 linked projects; 655 training rows (175 events) and 344 test rows (69 events). Baseline current Delivery Confidence Assessment AUROC 0.702 (0.635 to 0.766); integrated with budget variance, whole-life cost change and end-date slippage 0.662 (0.584 to 0.736); difference −0.041 (−0.072 to −0.010) (`results/uk validation`). Adding the published financial and schedule signals made out-of-time prediction worse. Whole-life cost change and slippage are available for only 53% and 59% of test rows and the assessment scale changed from five to three points in 2022, so this result says the public GMPP fields do not transport the mechanism, not that the mechanism is absent.

## Robustness appendix

| Check | Result | File |
|---|---|---|
| Shuffled outcome (pipeline sanity check; does not test temporal leakage) | AUROC 0.49 to 0.51 for all models | `results/shuffled D1` |
| Split by closing FY instead of approval FY | I 0.618, B2 0.614, triage 0.648; I minus B2 +0.005 (−0.020 to 0.029) | `results/closing_split D1` |
| Excluding FY2020 and FY2021 approvals | I 0.610, B2 0.595, triage 0.634; I minus B2 +0.016 (−0.016 to 0.050) | `results/no_covid D1` |
| Complete cases only | I 0.616, B2 0.608, triage 0.625 | `results/complete_case D1` |
| Latest instead of first evaluation (Y3) | Identical to Y1: first and latest evaluation agree for all 1,799 projects | `results/robustness/Outcome Agreement.json` |
| Ordinal outcome, proportional odds, concordance | D1: B2 0.621, I 0.639; D2: B2 0.699, I 0.718 | `results/robustness/Ordinal Outcome Concordance.csv` |
| Region held out (seven regions, D1) | I above B2 in three of seven regions; range of I 0.555 to 0.714 | `results/robustness/Region Held Out Validation.csv` |
| Region held out (D2) | I above B2 in four of seven regions; range of I 0.638 to 0.818 | same file |
| Landmark 6 and 18 months | Adjusted OR 0.85 and 0.91, intervals span one | `results/response timing/Landmark Associations.csv` |
| Regulatory quality for governance | Interaction OR 1.01 (0.73 to 1.41) | `results/robustness/Landmark With Regulatory Quality.csv` |

## What the evidence supports

1. Public World Bank supervision records can be turned into a validated, time-stamped signal history at portfolio scale without staff-only data.
2. At mid-implementation, neither ratings nor the richer signal set separate eventual failures well (AUROC about 0.60 to 0.64). The information that discriminates arrives late in the project life.
3. Closer to completion, integrating trajectory, reporting and response signals improves discrimination over ratings and delivery metrics, but a simple, explainable triage rule performs as well when capacity is fixed.
4. Formal responses are slow: fewer than three in ten warned projects are restructured within a year of the first warning.
5. Early restructuring after a typical warning is not associated with better final outcomes once observable risk is adjusted for; after severe warnings there is a signal worth a confirmatory test.
6. Country government effectiveness is associated with outcomes but does not measurably change the restructuring association.

## What the evidence does not support

Any claim that integrated analytics outperform rule-based escalation in these data; any causal effect of restructuring; any strategic value or competitive advantage inferred from development outcome ratings; any claim that the UK public data reproduce the World Bank pattern.
