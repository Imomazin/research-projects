# Intensity and Balance in Organisational Ambidexterity

Aggregate research archive for the secondary analysis by Imo Enang. This repository contains no respondent-level records or private questionnaire export. It does not assert independent organisations, country representation, causal effects or a new survey.

## Reproduction

Install the packages in Requirements.txt. Run the following commands from this directory. The first retrieves the original open dataset and instrument from Mendeley Data (Pangarso, 2020; CC BY 4.0; DOI 10.17632/z2y8gmxtrb.3) and checks the distributor file fingerprints. The manager survey is restricted, and an authorised custodian must supply the original workbook locally under the original consent and institutional conditions.

```sh
python 'Retrieve Sources.py'
python Analyse.py --survey '/authorised/path/Survey.xlsx' --external 'External/Pangarso Data.csv'
python 'Draw Figures.py'
python 'Build Database.py'
```

The manager workbook has a Sheet0 tab with source item codes in the first row, wording in the second row and records thereafter. The code uses 407 completed non-preview records from 408 rows. The public study contains 530 respondent records. No synthetic data are included. The analyses are separate, not pooled. Without the restricted survey, the prepared aggregate tables and SQL dump are available for inspection but the full raw-to-result pipeline cannot be independently rerun.

Research Database.sql reconstructs the aggregate SQLite archive, including CSV output tables and source register. Use sqlite3 Research Database.sqlite and the SQLite .tables command to inspect the database. The analysis compares composite-level models, reports heteroskedasticity-consistent intervals and repeated row-level cross-validation. These uncertainty and prediction measures do not account for unobserved organisation clusters. Model results describe survey score associations, not causal interventions.

No raw records, organisation identifiers, locations, timestamps, IP addresses, response IDs or identifying records have been uploaded. The data audit includes only aggregate counts and original file fingerprints.
