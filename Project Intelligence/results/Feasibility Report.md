# Gate 2 feasibility report

Snapshot date: 29 November 2026. Every figure below comes from files in this repository; the evidence dossier gives the file and command for each.

## Decision

Go, with a narrowed design. Public ISR documents can rebuild the World Bank supervision rating history with very high accuracy, the evaluated cohort is large enough for out-of-time prediction and landmark analysis, and the restructuring record is rich enough to time management responses. Two constraints narrowed the research questions: public ISRs start in 2010, so the primary cohort is restricted to projects approved from FY2011 with complete ISR sequences; and restructuring is observed through disclosed documents, so "response" means a disclosed restructuring rather than every management decision.

## Pilot design

A stratified sample was drawn from 3,303 evaluated World Bank projects with a rated first ICRR, EVM or PCR outcome and at least two public ISRs. Strata crossed region, lending instrument, closing-year band and outcome band; unsatisfactory-side outcomes were sampled at twice their frequency so that negative cases were well represented. Seed 20261129. Proportional allocation with rounding gave 96 projects (target 100). All 1,218 ISRs and Project Papers for those projects were retrieved from the World Bank Documents and Reports text renditions, with each ISR's PDF read independently with pdfplumber.

Code: `code/pipeline/Select Pilot.py`; acquisition `code/acquisition/Acquire Document Text.py --name Pilot --pdf-check`; audit `code/analysis/Run Pilot Audit.py` (all pilot figures in this report come from `results/feasibility/Pilot Audit.json` and the CSV files beside it). Three of the 1,218 documents returned HTTP 404. In the pilot, 42 of the 60 warned projects were later restructured, after a median of 22.0 months; 148 restructuring events (after merging same-project documents within 14 days) occurred in 75 projects.

## Go and no-go thresholds

The thresholds below were written down at the time of the pilot assessment, after the pilot metrics were computed and before full extraction and any outcome modelling. They were not committed to the repository before the pilot metrics existed, which authors should state if the thresholds are reported.

| Criterion | Threshold | Pilot result | Met |
|---|---|---|---|
| Current PDO and IP rating extracted | at least 90% of ISRs | PDO 97.8% old layout, 93.2% new layout; IP 98.9% and 98.1% | Yes |
| Agreement of text reading with independent PDF reading | at least 95% | 100% on every field where both readings exist (430 to 575 documents per field) | Yes |
| Chain consistency (Current in ISR k equals Previous in ISR k+1) | at least 95% | PDO 100% of 859 pairs; IP 100% of 896; risk 99.1% of 700 | Yes |
| Usable availability date | at least 95% of ISRs | All 1,032 parsed ISRs carry a WDS disclosure or document date | Yes |
| Projected warning episodes in full cohort | at least 300 | 60 of 96 pilot projects warned (57.6% after reweighting for oversampling), projecting about 1,900 of 3,303 | Yes |
| Projected unsatisfactory outcomes | at least 100 in a test cohort | 21.5% reweighted share, projecting about 710 overall | Yes |
| Restructuring identifiable from Project Papers | at least 90% classified | 181 of 183 Project Papers classified as restructuring or additional financing | Yes |

## What the pilot found about the sources

ISR text renditions come in two layouts. The layout used from about 2010 to 2016 flattens the ratings table so that values can print above their labels; a dedicated block reader handles it (`code/pipeline/piextract.py`, function `isr_old_block`). Some older PDFs hold the ratings as graphics, so the text rendition is the better primary source. Restructurings before about 2014 often appear as "Data sheet" documents with a "Restructuring Type" field; these are classified as restructurings and documents for the same project within 14 days are merged into one event.

The ISR archive date printed in the document precedes the public disclosure date by a median of 15 days (57 pilot ISRs with both dates; `results/feasibility/Pilot Audit.json`). The protocol uses the disclosure date as the conservative availability time.

The Projects API exposes only the latest ISR rating (`isr_ratings`), which is used for validation and never as a predictor. IEG lessons and IEG sub-ratings are post-outcome and excluded from predictors.

## Coverage audit that fixed the cohort

Among evaluated projects with public ISRs, complete sequences are almost absent for approvals before FY2010 (5 of 994 for FY2005 to FY2009) and close to universal from FY2011 (for example 272 of 281 for FY2011 and 277 of 280 for FY2014). See `results/feasibility/Complete ISR Sequence By Approval FY.csv`. Public ISRs begin in 2010 (666 ISRs dated 2010, 3,242 in 2011). The primary cohort therefore starts at FY2011 approvals.

Evaluations lag closure, so recent approvals are thin: 50 projects approved in FY2020 and 13 in FY2022 have first ICRR outcomes in the cohort. The test cohort (approvals FY2016 or later) is therefore weighted towards FY2016 to FY2019 approvals.

## Full extraction against the pilot

The full run retrieved 73,067 ISR and Project Paper text renditions with 43 failures (29 HTTP 404 and 14 after repeated retries). A fresh random sample of 693 ISRs outside the pilot, stratified by year, was re-read from PDF: text and PDF readings agree on 100% of documents where both exist for every field. Results are in `results/validation/Validation Ledger.csv` and `results/validation/Text Versus PDF Agreement.csv`.

## Missing data versus absence of events

A missing rating is kept missing. A project without a disclosed restructuring paper is coded as having no disclosed restructuring; this can differ from having no restructuring decision. Disbursement data cover IBRD and IDA financing only, so trust-funded projects have missing disbursed share (19.7% missing at the mid-implementation decision point) and are never coded as zero.

## Narrowed research questions

RQ1 and RQ4 are tested at two decision points defined from approval and original closing dates. RQ2 uses disclosed restructurings as the response. RQ3 uses WGI government effectiveness for the year before approval, with regulatory quality as a sensitivity. The six proposed intelligence dimensions are mapped in `research-design/Construct Map.csv`; strategic alignment and value monitoring cannot be measured credibly from these sources and are treated as descriptive or exploratory only.
