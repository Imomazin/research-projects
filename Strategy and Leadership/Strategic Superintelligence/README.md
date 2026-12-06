# Strategic Superintelligence — Strategy & Leadership

Practitioner-facing research evidence; separate from Strategic Organization and other projects.

## Acquired datasets (6 December 2026)

| Source | Records | Location |
|---|---:|---|
| World Bank WDI | 29,417 nonmissing observations | datasets/economic indicators/ |
| OpenAlex | 1,200 work IDs | datasets/bibliometric/openalex-records-*.csv |
| Crossref | 1,788 DOI records | datasets/bibliometric/crossref-records-*.csv |
| Epoch AI | 3,734 model records | datasets/AI capability/epoch-all-ai-models.csv |
| Earlier case evidence | 6 cases | datasets/strategic decisions/verified-case-observations.csv |
| Earlier manually compiled indicators | 9 rows | datasets/AI capability/verified-indicators.csv; datasets/corporate/factset-ai-earnings-call-counts.csv |

The 36,139 bulk records count excludes earlier manual cases, indicators and references. OpenAlex and Crossref may overlap; deduplicate on DOI before combined analysis. Publication metadata is an unscreened candidate corpus. World Bank data include geographic aggregates, not only countries; macro context is not firm-level SSI. Epoch model data are not measurements of organisational capability.

Original acquisition: GitHub Actions run 47704370074; processed data commit cf89f447d2dfa7ef50ac551b8b486d9aef77b118. Expanded acquisition: run 47710842949; data commit 0a8176b44f9e93b3524d120f9ffb3328cd4d97b8. The expanded Crossref request encountered rate limits and the SEC returned HTTP 403; no bulk SEC observations were acquired.

See datasets/README.md and acquisition logs. All material is intended for evidence screening, not as proof of causal claims or originality. The repository is public: no confidential data, API credentials, unpublished manuscript or copyrighted filing narratives.
