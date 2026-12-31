# Dataset dictionary
UTF-8 CSV. Large release files gzip-compressed. Missing numeric means unreported, unavailable or not transcribed, never zero. IDs are strings (CIK retains leading zeros). Dates ISO. Transactions and fiscal periods end 2025-12-31, public retrieval 2026-12-31; 2026 filings can describe 2025 events. Retain filing/publication date to avoid hindsight leakage.

| Data file | Grain / interpretation |
|---|---|
| cma_case_register | one official CMA index entry, not unique deal |
| cma_analysis_frame | case with known opening date 2010–2025; missing dates excluded |
| cma_enrichment_status | one date-known case, API status and attachment/update count |
| cma_document_manifest | case × attachment; metadata only |
| cma_update_events | deduplicated publication update; not underlying event |
| deal_register | focal agreement and terminal milestone; economic success not established |
| deal_cma_links | manual deal × regulator case |
| issuer_cohort | issuer CIK; two supplementary issuers |
| sec_collection_status | SEC source audit, fact count, URL & SHA256 |
| sec_companyfacts | issuer, namespace/tag/unit, start/end, value, accession, filing date, fiscal labels, frame; repeated disclosures retained |
| sec_fact_tags | issuer/namespace/tag availability; selection screen |
| sec_filing_events | issuer × accession; form, items, dates, URLs; issuer-only |
| annual_facts_first_reported | earliest filed 350–380-day USD flow by CIK/namespace/tag/start/end; distinct tags retained |
| deal_annual_context | deal × role × annual fact; phase by actual dates; issuer context not acquisition return |
| deal_proxy_links | focal deal × accession; draft/final and original/amended |
| proxy_status | 18 V1 proxies, source/hash, block count |
| proxy_candidates | V1 regex candidate blocks, unvalidated |
| deal_filing_selection | focal deal × role × accession in bounded windows; selection reason |
| deal_document_status | selected distinct SEC accession; retrieved hash, size, blocks |
| deal_document_candidates | named-deal and keyword candidate within selected report, block ordinal/hash; review needed |
| forecast_series | selected scenario × metric × proxy; explicit block spans |
| forecast_values | figure per scenario/metric/period; USD million; stub/actual/terminal/future labels distinct; no conversion to GAAP |
| forecast_revision_pairs | same issuer, metric and fiscal-year label, consecutive version; change not causal learning |
| forecast_actual_comparison | all forecast value rows including exclusions; candidate revenue alignment to exact actual fact/accession, error forecast minus actual |
| reviewed_evidence | structured single-analyst reviewed public claim: stage, actor, type, value/unit, source, locator/limits. Totals and components may overlap |
| reviewed_source_manifest | exact public source URLs, cross-reference, access status, bytes/hash |
| repeat_acquisition_history | focal 14 and additional 17 issuer events; not acquisition census |
| capability_transfer_candidates | additional prior/overlapping completion × focal agreement; chronology and domain labels; transfer itself unknown |
| deal_evidence_coverage | one focal deal; counts and unobserved theoretical constructs |
| model/analytic_parameter_grid | analytic scenario grid; strictly no empirical rows |
| model/equal_recovery_curve | exact common recovery model in 1-point increments |

Key fields: deal_id, history_id, evidence_id, fact_id, forecast_id, series_id, case_id, document_id, accession are join keys at stated grain. Source URLs are provenance, block ordinal is 1-based in documented parser, block_sha256 fingerprints normalized block. Source locator references section/table. Terminal kind includes completed, terminated, termination announced, disputed date notice or completed later spun off; none equals economic performance. Amount basis distinguishes purchase price, equity value, cash net of acquired cash, asset proceeds, expense and gain; do not sum incomparable values. Review/status/scope/inference_limit fields define epistemic boundaries. Candidate means not independently validated. Publication date is proxy release, not necessarily forecast preparation date. A positive days_before_signing does not show capability reuse. Domain labels are descriptive not validated distance.
