# Strategic Ignorance Observatory — Dataset release v1
**31 December 2026.** Working title: When Learning Destroys Knowledge. Target: Journal of Management Studies. Exploratory research infrastructure, not a paper-ready causal dataset.

## Contents
- CMA full indexed case register (2,003 unique case entries), 2010–2025 opening-date frame (683), outcome-stratified enrichment of 140 cases, 2,922 attachment records, 1,254 change-history timestamps.
- SEC purposive discovery cohort (27 issuers), 3,323 selected-form filings from 2020–2025; 18 merger proxy documents fetched and fingerprinted, 4,065 lexical review candidates. Candidate labels are not validated semantic classifications.
- Pilot: 13 manually inspected and paraphrased disclosure blocks, 13 reviewed public events, 5 regulatory case/family links; four deal families. An evidence graph represents provenance and membership, not causal effects.
- Checks: 17 structural integrity tests; no double-coder or substantive construct validation yet.
- Public sources: GOV.UK CMA case search API, CMA content API, SEC submissions API and official company releases/filings. Source locators are included in each table or via foreign keys. Source documents remain with their respective owners.
- The CSVs ending in .gz are compressed losslessly for repository efficiency; download and open with gzip or Python pandas. Small pilot tables are uncompressed for inspection. Collection code creates normal CSVs. To reproduce, extract compressed CSV files with gzip before running dependent scripts. Python 3 standard library suffices for collection, screening, pilot and validation. Set SEC_CONTACT to a real researcher contact and comply with SEC fair-access rules for further runs. Source sites may revise historical records.

## Boundaries
The publicly stored data contain no confidential interviews, participant identifiers, private company records or reconstructed observations. The thesis's original ethics and consent must be reviewed before collaborative reanalysis. CMA closure and transaction completion are distinct; case entries are not distinct transactions. An open date is missing for 1,211 indexed cases. The analysis frame excludes these, not the source register. Filing metadata is issuer-level until independently linked to deals. Regulatory disagreement does not establish managerial ignorance. A candidate semantic block is not an observation of ignorance. See protocol/research_design_v1.md for definitions, rival explanations and falsification criteria (relative to this release directory).

## Reproduction
Run the collection scripts in code/ to refresh; use code/validate.py to validate the frozen release. Do not overwrite the frozen original without preserving version and provenance. The reviewed pilot was constructed by one analyst from primary sources; independently validate before inference. See validation/integrity.json and validation/cma_collection.json.

No invented data. No claimed effect size. No predetermined paradoxical result.
