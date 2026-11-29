# Project Intelligence: research execution brief

Repository: https://github.com/Imomazin/research-projects/tree/main/Project%20Intelligence
Dataset register: https://github.com/Imomazin/research-projects/blob/main/Project%20Intelligence/datasets/source_register.csv
Research protocol: https://github.com/Imomazin/research-projects/blob/main/Project%20Intelligence/research-design/protocol.md
Analysis plan: https://github.com/Imomazin/research-projects/blob/main/Project%20Intelligence/methodology/analysis-plan.md
Code: https://github.com/Imomazin/research-projects/tree/main/Project%20Intelligence/code
Journal: https://www.emerald.com/sl/

## Mission
Develop a defensible empirical foundation for a joint Enang–Ambituuni paper provisionally titled Beyond Project Management: Project Intelligence as a Strategic Organisational Capability. No surveys or interviews. No paid integrations. Focus on strategic leadership decisions and the conversion of project signals into action. Respect existing repository contents. Work within this directory; use a dedicated research branch and a pull request for substantial additions. Do not upload restricted data or unpublished manuscripts to this public repository.

## Gate 1 — Source acquisition
Read all existing files. Verify publisher terms and exact downloadable endpoints for every registered source. Acquire project master and IEG ratings first; test metadata joins. Retrieve ISR and restructuring metadata and licensed document text using public APIs, with pagination, retry, caching and date provenance. Acquire IBRD historical finance and identify the comparable IDA source. Add WGI and procurement only when temporal coverage supports valid use. Register UK GMPP historical releases; assess US data feeds separately. Use checksummed immutable snapshots, manifests, and clear attribution. Do not invent rows or download counts. If access fails, record precise error and attempt documented alternatives; never bypass access controls.

## Gate 2 — Feasibility
Pilot a stratified sample (target 100 projects, actual count determined by availability). Audit join rates, missingness, repeated evaluations, report coverage, disclosure dates, intervention timestamps, outcome availability, cohort bias and document extraction accuracy. Propose explicit go/no-go thresholds before full extraction. Do not claim adequate power before measuring event counts. If timestamps or data linkage fail, narrow RQs transparently. Do not treat a latest project master field as historical. Distinguish missing data from absence of events.

## Gate 3 — Theory and protocol
Verify relevant literature including the World Bank 2026 restructuring working paper and its reproducibility package. Establish construct boundaries and distinguish direct measures from proxies. Develop the six proposed intelligence dimensions and clear construct-to-variable map; identify dimensions that cannot be measured credibly. Freeze hypotheses and primary outcomes after feasibility but before fitting models. Maintain protocol versions and deviations. Use institution-specific secondary-data ethics and data management requirements. Assess author contributions and journal AI/authorship rules; no automated generation of publishable scholarly manuscript text in conflict with those rules.

## Gate 4 — Data engineering
Build a reproducible Python pipeline, environment lock and tests. Produce project master, report panel, event table, finance aggregates, governance crosswalk, independent outcome table, eligibility flow and model feature table. Join project ID and time; enforce one-to-many cardinality and aggregate before joins. Document all transformations. Validate schema, unique keys, temporal order, as-of availability, source hashes, row counts and joins. Keep analysis split files frozen; exclude post-outcome reports and lessons from predictors.

## Gate 5 — Empirical work
Start with descriptive evidence: distributions, trends, coverage, delays and outcome frequencies. Compare simple lagged-rating and regularised regression baselines with an integrated model; add gradient boosting only where supported. Use chronological, project-disjoint holdout; evaluate calibration, discrimination, utility and uncertainty. Use transparent NLP, validate extraction manually from public records and quantify reliability. Model time to response with censoring, time-varying exposure and competing events. Control for confounding by indication and avoid causal language absent valid identification. Test governance moderation, missingness sensitivity, alternate outcome mapping and grouped robustness. Simulation of constrained portfolio attention must clearly separate hypothetical utility from realised benefits. Validate in UK GMPP separately; do not pool incompatible labels. US validation conditional. Report null and adverse findings as well as favourable results.

## Gate 6 — Deliverables
Return (1) audited source register and download manifest with actual counts, (2) reproducible scripts, tests and environment instructions, (3) frozen dataset and data dictionary or lawful reconstruction instructions, (4) feasibility report, sample-flow figure and validation ledger, (5) model comparison tables, calibration and risk plots, robustness appendix and run manifest, (6) literature and originality matrix, (7) author-facing evidence dossier mapping each possible claim to source data and output. Use publication-quality figures with editable originals, accessible greyscale and vector output where appropriate. Provide a proposed journal outline and evidence-backed recommendations for authors to develop their own manuscript. Consult the journal's current length and formatting requirements. Never claim outcomes before real execution. Do not fabricate citations, performance metrics, project records, cost savings, causal effects or validation. Keep repository public contents lawful and non-confidential.

## Executive implications
If supported by findings, translate results into an executive decision model for sensing, escalation, intervention and portfolio review. Clearly distinguish strategic relevance from delivery confidence and avoid claiming competitive advantage directly from development ratings. Define strategic value only when evidence permits. Highlight human judgement, governance, institutional context and decision trade-offs.

## Completion criteria
Every claimed result traces to a frozen dataset hash, commit, executable command and output; every source has a rights and provenance record; independent reproduction succeeds; gaps and exclusions are reported. Send exact GitHub links to the authors and a concise summary of actual progress and remaining blockers.
