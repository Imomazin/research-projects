# Proposed outline and recommendations for the authors

This file is a planning aid. It proposes structure and points to evidence; it does not contain manuscript text. Emerald does not permit generative AI to create, draft or write any part of a submission, and does not permit AI to generate or report results; authors write and interpret the paper themselves and disclose AI assistance in data engineering and analysis code in line with Emerald's policy (https://www.emerald.com/publish-with-us/pages/publication-ethics, checked 29 November 2026).

## Journal requirements (checked 29 November 2026)

Strategy & Leadership accepts research papers of up to 9,000 words including all text, figures and tables, counting 280 words per figure or table, with Harvard referencing (https://www.emerald.com/insight/1087-8572.htm). Articles are expected to define a strategic or leadership problem from a leader's perspective and propose a solution. With five exhibits the text budget is about 7,600 words.

## Recommended framing

Evidence points to a contribution about when project signals become decision-useful and how leaders should allocate scarce attention, rather than a contribution claiming that analytics beat judgement. The strongest defensible line, given the results, is that Project Intelligence as an organisational capability is limited less by analytical sophistication than by when informative signals appear and how slowly formal responses follow. Claims C04, C06, C07, C08 and C09 in `results/Evidence Dossier.csv` carry this line. Avoid claims C16 and C17.

## Proposed structure with word budget

1. Leadership dilemma (about 700 words). Portfolio leaders must decide which projects to escalate with limited review capacity. Evidence: C04 and C09.
2. Construct and theory (about 1,500 words). Define Project Intelligence and its boundaries with project analytics, project governance, business intelligence, strategic foresight and adaptive management, anchored in dynamic capabilities, information processing and sensemaking. Use `research-design/Construct Map.csv` to state which dimensions are observed (predictive warning, execution visibility, adaptation, ecosystem context) and which are not credibly measurable here (strategic alignment, value monitoring). Sources: `literature/Literature And Originality Matrix.csv`.
3. Research questions and design (about 900 words). Frozen protocol, cohort, decision points, outcome definition and the public-only reconstruction of ISR histories. Evidence: C01, C02; `research-design/Frozen Protocol.md`.
4. Findings (about 2,200 words with four exhibits). Exhibit 1 sample flow (`results/figures/Sample Flow.svg`); Exhibit 2 model comparison at both decision points (`results/primary D1` and `results/primary D2`); Exhibit 3 warning-to-restructuring cumulative incidence; Exhibit 4 fixed-capacity review. Report the null primary tests and the UK adverse result (C05, C08, C10, C12, C14).
5. Strategic implications (about 1,500 words). Executive decision model below.
6. Limitations (about 600 words). See list below.
7. Conclusion (about 300 words).

## Executive decision model the evidence can support

Sensing. Supervision ratings at mid-implementation separate eventual failures only weakly (C06), and warning-level ratings stay near a fifth of reports a year while risk ratings rose sharply (C03). Leaders should treat mid-term ratings as weak evidence and ask for corroborating signals, such as reporting gaps and disbursement against plan, rather than more ratings.

Escalation. A transparent rule ranking projects by latest performance rating and then risk matched or beat statistical models for choosing which projects to review under fixed capacity (C08, C09). An explainable rule is a defensible default; model-based ranking earns its place later in the project life, where integrated signals did improve discrimination and calibration (C07).

Intervention. Formal restructuring follows a first warning slowly (28.3% within 12 months, C04), and early restructuring after a typical warning was not associated with better outcomes (C10). The severe-warning result (C11) suggests reserving rapid formal intervention for severe deterioration, which needs a confirmatory test before it is recommended.

Portfolio review. Country government effectiveness is associated with outcomes (C13) but did not change the restructuring association (C12). Context should shape expectations and resourcing rather than the escalation rule.

Human judgement and governance. The results support decision rules that leaders can explain and audit over opaque scores, and they show that public reporting fields alone (UK GMPP, C14) may not carry the signals an organisation holds internally.

## Limitations to state

Outcomes are IEG development outcome ratings, not strategic value. Responses are disclosed restructurings, which may lag decisions. Rating candour and optimism may shape both ISR and IEG ratings. The test cohort is weighted towards FY2016 to FY2019 approvals because evaluations lag closure. Disbursement data cover IBRD and IDA only. WGI estimates carry measurement error and the 2026-09-25 vintage was used throughout. Restructuring content flags are unvalidated keyword rules and are not used in models. Human double-coding of the ISR extraction is still outstanding. The go and no-go thresholds were written down after the pilot metrics were computed.

## Tasks for the authors before drafting

1. Complete the blinded double-coding of 120 ISRs (`results/validation/Author Double Coding Sheet.csv`), compare with the key file only afterwards and report agreement.
2. Read PRWP 11289 (Martin, Leguía and Han, 2026) and its reproducibility package in full and confirm the distinctions in claim C18.
3. Read and verify every source before citing it; the matrix records Crossref metadata only.
4. Agree author order, affiliations and CRediT contributions.
5. Confirm institutional requirements for secondary-data research (see `research-design/Ethics And Data Management.md`).
6. Decide whether the D2 result and the severe-warning lead justify a pre-registered follow-up before submission.
