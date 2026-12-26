# Strategic Rehearsal: Preparing Organisations for Transformation Before Commitment

**Provisional research question:** Does documented rehearsal of strategic alternatives before a major irreversible commitment predict stronger subsequent transformation delivery, conditional on project characteristics?

## Unit and design
Longitudinal project-year panel from the Government Major Projects Portfolio, linked by GMPP ID, complemented by public business cases, gateway/assurance material and National Audit Office reports. The 8-row convenience seed demonstrates schema/measurement, not an analytic sample. Include a census of eligible transformation/service-delivery and relevant ICT projects across available annual releases (initial target 2018–2025; confirm availability, join rate and category changes). Include projects that exit and code exit reasons; avoid survivorship bias. Freeze criteria without outcomes; separate national-security/redacted entries and record missingness.

## Seed dictionary
- `gmpp_id`, `snapshot_date`: project key and source reporting date; project name, department and category as reported (case normalised).
- `ipa_dca_reported`, `sro_dca_reported`: raw independent/sponsor rating fields, not interchangeable. "Not set" is missing, not a low rating; retain both and audit published narratives against structured fields before deriving a DCA.
- `baseline_gbp_m`, `forecast_gbp_m`, `reported_variance_pct`, `whole_life_cost_gbp_m`: source values; reported variance convention may differ by direction, do not equate with realised overruns. Blank cost means withheld. Forecasts only.
- `evaluation_plan_reported`: published / not_published / no; self-reported, not evidence of strategic rehearsal.
- `rehearsal_evidence_status`: preliminary textual tags, not treatment assignments. Pilot planned vs undertaken (and timing) must be established independently. `not_assessed` is not absence.
- `evidence_summary`, `source_url`, `source_locator`: paraphrases and audit trail; full primary documentation required.

## Next collection: event-level coding
Each dated evidence record should carry project ID, document ID, source date, event date/range, event type (scenario comparison, pre-mortem, trial/prototype, staged commitment, independent challenge), alternatives actually considered, decision gate, action following test, commitment date/evidence, two coder IDs, evidence location, inclusion/exclusion, discrepancy and adjudication. Record unknowns distinctly from negative evidence. Two independent coders blind to subsequent outcomes; pilot code 20 cases, report agreement and adjudicate; freeze schema thereafter. No label "rehearsal" solely from gateway review or pilot mention.

Primary outcome candidate: subsequent year independent delivery confidence change or verified delivery milestone/variance versus frozen baseline; distinguish ordinal forecasts and realised outcomes. Pre-specify project size, sector, lifecycle, baseline risk, complexity and year/department controls; evaluate missingness, reverse causality (riskier projects receive more rehearsal), timing, and selection. Do not claim identification unless credible exogenous variation is established. Pair panel analysis with transparent process tracing and negative cases; test uncertainty and sensitivity. Practical deliverable: stage-gate rehearsal protocol, illustrated by evidence-supported cases. No empirical effect is claimed at v0.1.
