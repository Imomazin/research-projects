# Source data and provenance

All analyses read the archived extracts held in the public repository https://github.com/Imomazin/research-projects at commit `08a16c6ffaa2405098d128fe8fc9f04f3833747c`, folder `Strategy and Leadership/Strategic Superintelligence/datasets`.
The working copy used for the final run was a fresh read-only sparse clone of that commit made on 7 December 2026; it was
byte-identical to the copy used during development (`diff -r` returned no differences; 261 files). `input-file-checksums.csv`
lists every file with its SHA-256 hash and git blob identifier, and flags the folders read by the analysis. The files are not
duplicated in this package.

| Source | Repository folder | Original provider and URL | Retrieval (from repository logs) | Reuse terms as stated in the repository |
|---|---|---|---|---|
| SEC annual reports (text metrics, locators, filing index) and XBRL company facts | `incremental-2026-12-06/company-reports` | U.S. Securities and Exchange Commission, EDGAR APIs, https://www.sec.gov/search-filings/edgar-application-programming-interfaces | 6 December 2026 (see `sec-acquisition-log.json`) | US public filings; full HTML reports were not republished in the repository (dataset README) |
| EU Industrial R&D Investment Scoreboard panel 2003-2024 | `corporate/jrc-rd-panel` | European Commission JRC, https://knowledge-for-policy.ec.europa.eu/economics-industrial-research-innovation-iri/data_en | see `manifest.json` | CC BY 4.0 for EU-owned content unless otherwise indicated (dataset README) |
| Epoch AI model records | `AI capability` | Epoch AI, https://epoch.ai/data/ai-models | see repository acquisition log | Check provider terms; not re-verified in this package |
| Aggregate AI investment series | `incremental-2026-12-06/investment` | Our World in Data (Quid via Stanford AI Index; CSET), https://ourworldindata.org/artificial-intelligence | see repository acquisition log | Check provider terms; not re-verified in this package |
| Case observations | `strategic decisions` | Published studies and company statements cited in the manuscript | see file | Bibliographic facts only |

## Inclusion and exclusion criteria (summary; details in `02 Data Preparation`)

* Firms: 25 purposively selected technology-intensive US-listed firms (list in the filing index file).
* Reports: 111 Forms 10-K and 20-F successfully downloaded and parsed (fiscal periods 2020 to 2026).
* Financial ratios: US-dollar records only (Nokia excluded); numerator and revenue must share a period end; flows cover 363-370 days.
* Fiscal year: period ends in January or February are assigned to the previous year (column `assigned_fiscal_year`).
* Scoreboard: positive R&D and net sales, non-missing sector and operating profit, R&D intensity at most one after 1st/99th percentile winsorisation within year.
