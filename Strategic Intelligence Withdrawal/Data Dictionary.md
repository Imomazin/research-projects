# Strategic intelligence withdrawal: data dictionary

CSV files are canonical. The SQLite database and SQL dump contain the same 18 tables. Source-level educational and advice records remain with their original custodians. No participant identifiers or individual records appear in this archive. Dates use ISO 8601. Rates, R², correlations, differences and interval bounds are stored as proportions, not percentages. Counts are integers. Blank cells mean unavailable or inapplicable, not zero.

## Constructed datasets

- Provider Notices: provider, exact model identifier, earliest documented notice date for the listed retirement, stated retirement date, documentary text, URL and status at the study cutoff. The same policy date may cover several identifiers. These are not observed outage durations.
- Strategic Configurations: published study (crowdfunding or competition), model/role/prompt diversity, maximum evaluation budget, number of evaluators, Pearson and Spearman correlations with expert scores, top/bottom classification metrics and source table. Published configurations, not underlying business plans.
- Sources: evidence identifier, source locator, URL, version/date, observation unit and access route.

## Aggregate analysis datasets

- Education Summary: observation and distinct student/class/teacher counts, means, Pearson correlation and class-bootstrap bounds, counts at zero and perfect practice scores.
- Education Mean Contrasts: arm versus control mean differences with class-bootstrap bounds.
- Interior Scores: arm, paired observations with non-boundary practice scores and Pearson correlation.
- Grouped Prediction: arm, held-out grouping, observations/groups, baseline and assisted-score models' held-out R² and RMSE, R² gain.
- Threshold Audit: matching practice/exam cutoff, sample and pass counts, mismatch and false-reject counts, coverage, conditional mismatch and its bounds, joint mismatch.
- Fixed Requirement Frontier: practice cutoff, exam requirement, admitted and mismatch counts, missed passes, coverage and conditional/per-record mismatch.
- Advice Summary: group, outcome, interaction and participant counts, estimate and participant-bootstrap bounds.
- Advice Contrasts: outcome, standardised AI-label minus human-label difference and bootstrap bounds.
- Advice Tasks: group and task, count, eligible beneficial and harmful advice and accepted beneficial/harmful counts and corresponding rates.
- Expert Descriptives: interactions, participants and eligible/accepted beneficial and harmful advice counts.
- Notice Summary: subset and unit, group count, median, quartiles, minimum and share below 90 calendar days.
- Notice Scenarios: subset, assumed lead time, proportion of identifiers and groups with any shorter notice.
- Strategic Marginal Contrasts: study, varied factor, agreement outcome and average marginal difference across the complete design.
- Strategic Restriction Contrasts: study, restricted dimension, agreement metric, full and restricted values and their difference at equal evaluation budget.
- Strategic Scale Contrasts: study and outcome, mixed configuration at 300 evaluations, comprehensive configuration and their difference.

Confidence intervals are descriptive bootstrap percentile intervals unless the manuscript specifies otherwise. See Analyse.py for executable definitions and the manuscript for inferential limitations. Run Summary.json records the source inputs and execution details.
