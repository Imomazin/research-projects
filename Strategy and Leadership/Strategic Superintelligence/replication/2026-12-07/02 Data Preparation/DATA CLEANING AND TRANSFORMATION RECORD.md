# Data cleaning and transformation record

All steps are executed by the scripts in `03 Analytical Scripts`; no value is entered by hand.

1. SEC XBRL facts (7,834) are condensed to 1,665 annual period records: duplicate firm-period-metric keys removed keeping the latest filing; flows restricted to 363-370 days; Amazon capital expenditure added from PaymentsToAcquireProductiveAssets; Nokia euro records excluded from ratios; one record dropped where two period ends fell in one fiscal year (`audit-sec-panel.csv`).
2. Tag selection is documented in `xbrl-tag-usage.csv`.
3. Revenue growth is computed within the filing that first reports each year (removes restatement breaks such as IBM-Kyndryl).
4. Fiscal years ending in January or February are assigned to the previous year.
5. Disclosure intensity: dictionary phrase matches per 10,000 words from the archived text metrics.
6. Leads at t+1 and t+2 are formed by explicit firm and fiscal-year matching; principal outcome window ends in FY2025.
7. Estimation samples drop firms with a single observation (`sample-reconciliation.csv`).
8. Scoreboard: duplicates removed; filters as in the provenance file; winsorisation within year at the 1st and 99th percentiles; quintiles within sector and year where at least 20 firms are present; forward windows of three and five years.
