# Non-AI strategy and leadership research: evidence build v0.1

**Status: preliminary data build, 26 December 2026.** Three independent studies; no empirical findings or claims of publication readiness. Public-source statistical data only. The repository is public; no identifiable respondents, unpublished interviews, or restricted microdata may be added. Follow the repository evidence rule: frozen data + analysis protocol + reproducible output before manuscript claims.

| Study | Seed data | Unit | Primary evidence expansion |
|---|---:|---|---|
| 01 Strategic Rehearsal | 8 | project snapshot | Full GMPP annual releases, matched decision chronology, audit evidence |
| 02 Transformation Trust Paradox | 19 | main organisation in 2025 | Civil Service People Survey organisation-level harmonised 2024–25 benchmark and subsequent waves |
| 03 Strategic Experimentation Advantage | 10 + 8 | business-size-period and country-period aggregates | UKIS statistical annex, panel aggregate tables and an approved firm-level longitudinal design |

The 45 rows across four files are published-data seed records, not one combined sample; no invented firm, worker or project observations. Survey counts in reports are source survey counts, not row counts here. Manual transcription from named tables; requires independent check. Ordinal assessments are not realised outcomes, and public aggregates cannot identify causal individual/firm relationships.

## Files and workflow
- Each study has its own README (research question, variables, limitations and expansion gates) and data directory.
- `sources.json`: verified public landing/direct asset URLs, format and source section.
- `code/validate_seeds.py`: structural and range checks for the seed CSVs. Validation is not independent source verification.
- `code/acquire_sources.py`: optional full-source acquisition; writes immutable files and SHA-256 provenance into a specified local directory, never overwriting a changed file. Run on an internet-enabled workstation. Raw files are not yet fetched by this bootstrap. Source 1 includes public SRO names; do not redistribute raw personnel fields.
- Run `python "Strategy and Leadership/Non-AI Research Programme/code/validate_seeds.py"`.
- Run `python "Strategy and Leadership/Non-AI Research Programme/code/acquire_sources.py" --output /path/to/local/raw` to retrieve the three full source releases; inspect accompanying workbook sheet definitions and the original data terms before analysis or redistribution.

Source attribution: UK Government (NISTA, Cabinet Office, Department for Business and Trade). Published government material is generally made available under the Open Government Licence v3.0 unless otherwise stated; check each release and any exceptions. Data and research protocols retain source attribution. No implied endorsement.

## Decision gates
1. Independently reproduce the seed tables and record any corrections.
2. Acquire full sources, hash and inventory, harmonise identifiers/units/measurement across waves.
3. Freeze eligible cohort and coding scheme, calculate effective sample size and missingness. For pilot decisions require dated pre-commitment evidence; for trust and experimentation require construct-valid measurements or redesign.
4. Register research questions, model, sensitivity analyses and power/precision targets before outcome modelling. Obtain ethics/data permissions for any primary or restricted data.
5. Only draft empirical conclusions from recorded analyses with uncertainty. Three distinct contributions; cite prior work only for substantive relevance.
