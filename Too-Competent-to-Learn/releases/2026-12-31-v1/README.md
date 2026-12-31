# Too Competent to Learn
Public research dataset and replication release 2026-12-31-v1.

Research question: When does a firm's capacity to make strategic choices succeed reduce the information those outcomes contain about the quality and portability of those choices?

This is a bounded public-source discovery corpus and analytic benchmark, not evidence that the proposed theory is true. Data collection and technical integrity checks completed for the declared frame. Human coding is single-analyst and requires independent review. No raw interview data or private thesis evidence is included.

## Release contents
- CMA: 2,003 indexed case entries; all 683 with known opening dates 2010–2025 have detailed metadata. 8,488 attachments and 4,378 distinct publication updates. 1,211 index entries lack opening dates; these are not silently included.
- SEC: 29 issuers (purposive), 3,977 filings (2018–2025), 37,172 selected XBRL facts for fiscal periods 2018–2025 (including reports through 2026). 828 tag/issuer records; 2,578 earliest-reported annual flow facts, 2,440 deal/issuer context joins. These are accounting facts not independent transactions.
- 14 focal transactions (6 completed; 1 completed later spun off; 7 terminated/announced/disputed termination). 10 matched CMA case entries, 18 proxy documents, 199 distinct follow-up SEC documents fetched using a defined window rule. 4,065 earlier proxy screening candidates and 2,140 follow-up candidate blocks are machine screens, not findings.
- 56 selected forecast series, 331 reported forecast values, 52 same-metric/period revision pairs and 30 provisional actual-revenue alignment candidates. The full comparison ledger records every exclusion. No combined-company or non-GAAP mismatch is filled artificially.
- 77 source-reviewed claims with explicit limits across all 14 focal transactions; 59 distinct public source URLs successfully fetched and fingerprinted.
- 31 documented transaction-history events (14 focal + 17 supplementary) and 17 transfer-test pair candidates (14 earlier completions eligible by chronology). Actual transfer and recovery capability availability remain unknown.
- Analytic benchmark: 7,260 parameter combinations + 101 common-recovery scenarios, strictly synthetic mathematics, not real observations.
- Integrity audit and full data dictionary, collection/analysis scripts and falsification protocol.

## What can and cannot be inferred
Three illustrative findings in the public corpus warrant further investigation: (i) Microsoft reported positive acquisition-attributed revenue and an operating loss for Activision through FY2024, with scope and accounting caveats; (ii) Broadcom reported a VMware business divestiture and restructuring expenses after closing; (iii) Boeing explicitly stated combined pro forma revenue and earnings were impracticable to reconstruct because of long-term program-accounting revisions. These are NOT proofs of bad original decisions, rescue effectiveness, managerial ignorance or transfer failure. The iRobot standalone forecast revisions and subsequent financial outcomes are useful negative contrasts; its merger did not close.

The data do not identify causal recovery effects, economic success relative to feasible alternatives, or effects on learning. Use the missingness/coverage ledger rather than filling unobserved constructs. Related deal histories and multiple filings are not independent observations. Financial facts are nominal, scope- and period-specific. Do not mix synthetic grids with observed data.

## Reproduction
Python 3 standard library. The release is a versioned snapshot with datasets and code. Unzip the .csv.gz files into the corresponding data/model directories in a local working copy before running collection or transformation scripts (validation supports gzip directly). No package installation required. Scripts read/write relative to the project root. Set SEC_CONTACT to the actual researcher's contact identity; TCTL_CACHE and TCTL_PROXY_TEXT should point to private local caches outside the publication directory.

Run code/collect_facts.py to refresh SEC issuer facts and filing events; a live refresh can differ from the snapshot. CMA origin index and first 140 details came from the previous Strategic-Ignorance-Observatory release, expanded by code/extend_cma.py; code/cma_api.py contains original retrieval logic. code/build_deals.py creates the explicit focal and linkage tables; code/rebuild_proxy_cache.py recreates public proxy block cache after verifying source fingerprints; code/extract_forecasts.py extracts the selected manually located rows; code/screen_deal_documents.py screens the bounded follow-up set; code/build_evidence.py and code/build_repeat_history.py encode reviewed public observations; code/build_panels.py builds annual, revision and comparison ledgers; code/build_coverage.py checks observational construct coverage; code/audit_sources.py fetches public-source fingerprints; code/model_information.py calculates the analytic grid; code/validate.py verifies data integrity. No raw corpus in the repository.

Read protocol/RESEARCH_DESIGN.md before analysis; protocol/DATA_DICTIONARY.md defines each grain and limitations. The companion qualitative thesis excerpt register is held separately in private research storage; original transcripts require authorization and ethics review. Do not infer 58 independent interviews or upload them to GitHub.

Sources: SEC EDGAR submissions and companyfacts APIs, official SEC filings, CMA public API/case pages, DOJ and European Commission official releases. All relevant source locators in rows. Reuse source material according to its applicable terms; the release does not redistribute raw filing text.
