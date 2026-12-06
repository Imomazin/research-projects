# Strategic Superintelligence — Strategy & Leadership

Practitioner-facing research evidence; separate from other projects.

## Acquired datasets (6 December 2026)

| Source | Records | Location |
|---|---:|---|
| European Commission JRC corporate R&D panel | 96,836 unique company-year records, 2003–2024 | datasets/corporate/jrc-rd-panel/ |
| World Bank WDI | 29,417 nonmissing observations | datasets/economic indicators/ |
| OpenAlex | 1,200 work IDs | datasets/bibliometric/openalex-records-*.csv |
| Crossref | 1,788 DOI records | datasets/bibliometric/crossref-records-*.csv |
| Epoch AI | 3,734 model records | datasets/AI capability/epoch-core/ or full epoch-all-ai-models.csv |
| Earlier case evidence | 6 cases | datasets/strategic decisions/verified-case-observations.csv |
| Earlier manually compiled indicators | 9 rows | datasets/AI capability/verified-indicators.csv; datasets/corporate/factset-ai-earnings-call-counts.csv |

Total 132,975 bulk records before cross-source deduplication; earlier manual observations and references excluded. Epoch core partitions repeat the same model records, not additional data. OpenAlex and Crossref share one DOI in the acquired data; 2,847 distinct DOI strings plus 140 OpenAlex records without a DOI. Candidate literature requires screening. JRC is a selected R&D-investor panel; inspect missing values, firm identity changes and sample selection. Total R&D is not AI-specific spending. World Bank data include regional and economic aggregates. Neither country-level indicators nor model-level records are direct SSI measurements.

Acquisition and direct commits: GitHub Actions run 47704370074 (WDI/OpenAlex, processed commit cf89f447d2dfa7ef50ac551b8b486d9aef77b118); 47710842949 (Crossref/Epoch, commit 0a8176b44f9e93b3524d120f9ffb3328cd4d97b8); 47711210957 (JRC panel, commit 4b690b1cceb3c878787af492b9e0d3addfffeabc). The SEC returned HTTP 403; Crossref hit rate limits. No SEC reports were acquired. See dataset manifests and acquisition logs. The JRC panel supplies independent firm-level R&D and performance indicators.

The repository is public: no confidential data, API credentials or unpublished manuscript. No causal or originality claim follows directly from these data.
