# Frozen analysis protocol, version 1.0

Frozen on 29 November 2026 after the Gate 2 feasibility pilot and before any model was fitted. The git commit that adds this file is the time stamp. Changes after this point are recorded in the deviation log at the end of this file with a date and a reason.

## What the pilot established before freezing

The pilot (96 projects, 1,032 ISRs, 183 Project Papers) showed that supervision ratings can be rebuilt from public ISR text with full agreement against an independent PDF reading where both exist and full agreement between each ISR's Current rating and the next ISR's Previous rating for PDO and IP. Public ISRs begin in 2010, so projects approved before FY2011 have truncated rating histories. These facts fixed the cohort and the measurement rules below. No outcome model, association test or performance metric was computed in the pilot.

## Primary cohort (C1)

World Bank Investment Project Financing operations approved in FY2011 or later, with a complete public ISR sequence (lowest sequence number 1 and at least 90 percent of sequence numbers up to the highest present), and a first independent IEG evaluation of type ICRR with a rated outcome. Development Policy Financing is excluded because supervision runs over a short horizon with few ISRs. Projects that closed before their decision point are excluded.

Secondary cohort (C2) for response timing: all Investment Project Financing operations approved in FY2011 or later with a complete ISR sequence, evaluated or not, so that ongoing projects contribute right-censored time.

## Outcomes

Primary outcome Y1: first IEG ICRR outcome rating of Moderately Unsatisfactory, Unsatisfactory or Highly Unsatisfactory (coded 1) against Moderately Satisfactory or better (coded 0).

Secondary outcome Y2: the six-point IEG outcome scale treated as ordinal.

Sensitivity outcome Y3: Y1 using the latest available IEG evaluation (including PPAR) where it differs from the first.

IEG Quality at Entry, Quality of Supervision, Bank Performance, M&E Quality and IEG lessons are post-outcome ratings and are never predictors.

## Timing rules

Information is available at a decision point only if the ISR or Project Paper disclosure date in the World Bank Documents and Reports metadata is on or before that date. The ISR archive date in the document text precedes disclosure by a median of 15.5 days in the pilot, so the disclosure date is the conservative choice.

Primary decision point D1: the midpoint of the originally planned implementation period, from Board approval to the original closing date stated in the first ISR. Secondary decision point D2: 12 months before the original closing date.

A project enters the prediction sample at a decision point only if at least one ISR has been disclosed by then.

## Signal definitions

Warning: an ISR with Progress towards achievement of PDO or Overall Implementation Progress rated Moderately Unsatisfactory or worse. First warning is the earliest such ISR by disclosure date.

Response: a restructuring, identified from a Disclosable Restructuring Paper or a restructuring data sheet in the Project Paper series. Documents for the same project disclosed within 14 days of each other count as one event. Additional financing is recorded separately and is not a restructuring.

Missing ratings stay missing. An absent restructuring paper means no disclosed restructuring, which may differ from no restructuring decision; this is stated as a limitation.

## Feature sets for RQ1

Baseline B1 (lagged rating): latest PDO and IP ratings at the decision point.

Baseline B2 (ordinary ratings and delivery metrics): B1 plus disbursed share of net commitment at the latest loan or credit statement month on or before the decision point, log commitment, region, practice group, lending group and FCS status.

Integrated model I: B2 plus trajectory and response signals: minimum PDO and IP rating to date, number of downgrades, share of ISRs at warning level, latest overall risk rating and whether risk has risen since the first rated ISR, number of ISRs, longest gap between consecutive ISRs in months, months since last ISR, number of restructurings and additional financings disclosed to date, and country government effectiveness (WGI estimate for the year before approval).

## Split and estimation

Chronological approval-cohort holdout: training on projects approved FY2011 to FY2015 and testing on projects approved FY2016 or later. Projects never appear in both. All preprocessing (imputation medians, scaling, category levels) is fitted on training data only.

Models: logistic regression with L2 penalty chosen by five-fold grouped cross-validation inside training for B1, B2 and I. Gradient boosting (scikit-learn HistGradientBoostingClassifier) for I only if training events number at least 200.

Metrics on the test set: AUROC, AUPRC, Brier score, calibration intercept and slope, and decision-curve net benefit at thresholds from 0.10 to 0.40. Uncertainty by 2,000 project-level bootstrap resamples of the test set; differences between models by paired bootstrap.

## Hypotheses and tests

H1. The integrated model I has higher out-of-time AUROC than B2. Test: paired bootstrap difference in AUROC at D1, one-sided at 0.05 after Holm adjustment across H1 to H4. Brier difference and calibration reported alongside.

H2. Among C1 projects with a warning, restructuring within 12 months of first warning is associated with a lower probability of Y1. Landmark design at 12 months after first warning to avoid immortal time: projects closed before the landmark are excluded; exposure is a restructuring disclosed between first warning and the landmark. Logistic regression adjusted for rating severity at first warning, latest overall risk rating, log commitment, region, practice group, approval FY, months from approval to warning and government effectiveness. Reported as an adjusted association because restructuring is chosen by management in response to observed problems (confounding by indication). Time from first warning to first restructuring in C2 is described with Kaplan-Meier and cumulative incidence with project closure without restructuring as a competing event.

H3. Country government effectiveness modifies the H2 association. Test: interaction between exposure and standardised government effectiveness in the H2 model, two-sided. Direction is left open: higher effectiveness may raise the capacity to act on a restructuring, while lower effectiveness may leave more room for a restructuring to correct course.

H4. Under fixed review capacity, ranking by the integrated model identifies more unsatisfactory-outcome projects than a rules-based triage. Rules-based triage flags projects whose latest PDO or IP rating is at warning level, ordered by lowest rating then highest risk. Capacity scenarios: 10, 20 and 30 percent of the test portfolio at D1. Test: paired bootstrap difference in recall at 20 percent capacity. Utility under assumed false-alarm to missed-failure cost ratios of 1:3, 1:5 and 1:10 is reported as hypothetical.

## Robustness (pre-specified)

D2 decision point; ordinal Y2 (proportional-odds model); Y3 outcome; complete-case analysis against median imputation; warning threshold at Unsatisfactory or worse; alternative split by closing FY; region-held-out validation; exclusion of FY2020 to FY2021 approvals affected by COVID-19 operations; WGI regulatory quality in place of government effectiveness; landmark at 6 and 18 months for H2; leakage test with shuffled outcome.

## External transportability test (UK)

Unit: project-year in the UK Government Major Projects Portfolio data releases. Outcome: next release Delivery Confidence Assessment at Red or Amber/Red (five-point years) or Red (three-point years). Baseline: current assessment. Integrated: current assessment plus in-year budget variance, change in whole-life cost against the previous release and slippage in the latest approved end date against the previous release. Training on releases to 2019 and testing on releases from 2020. The UK labels are never pooled with IEG ratings; only the mechanism (signals beyond the current rating) is compared.

## Deviation log

Recorded 29 November 2026, after the primary models were run.

1. Availability-lag figure. Section "Timing rules" cites a median 15.5-day lag from an interactive check of the archive date against the WDS document date (70 ISRs). The scripted audit comparing the archive date with the disclosure date gives a median of 15 days (57 ISRs; `results/feasibility/Pilot Audit.json`). The timing rule is unchanged.
2. Original closing date. Where the first ISR lacks an original closing date, the earliest ISR that reports one is used.
3. Gradient boosting at D2 was not fitted because training events numbered 192, below the pre-set 200. This follows the protocol.
4. Y3 is uninformative: the first and latest evaluations agree for all 1,799 D1 projects.
5. Gate 5 code corrections made before interpretation: the duration column in the response-timing script was renamed after a pandas transpose clash; the sign of the ordinal concordance score was corrected.
6. Engineering corrections made before any analysis used the affected data: loan-statement dates (MM/DD/YYYY) were first truncated incorrectly and re-aggregated; UK attachments with identical file names were re-downloaded with publication prefixes; artifact merging was changed so that each acquisition job uploads only the files it created.
7. UK release year 2025 (NISTA 2024-25) has no CSV attachment in the collection, so 2024 releases are linked to 2026 releases through the two-year linking rule.
8. The go and no-go thresholds in the feasibility report were written down after the pilot metrics were computed and before full extraction.
