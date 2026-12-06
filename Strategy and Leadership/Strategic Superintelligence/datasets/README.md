# SSI evidence datasets

The files in this directory are directly accessible from the main branch.

- economic indicators/: nonmissing World Bank WDI observations in numbered CSV partitions; join entity codes using entities.csv and consult indicators.csv for units and URLs.
- bibliometric/: OpenAlex metadata (broad candidate searches, not a screened review), originality search notes from the earlier research package, and Crossref metadata where available. Deduplicate across databases by DOI.
- corporate/: public corporate indicators and SEC financial facts and annual filing indexes where available. Filing indexes are not downloaded reports. R&D and capex are not direct AI investments.
- strategic decisions/: six illustrative case observations from the earlier research package, subject to independent source verification.
- AI capability/: manually compiled indicators and Epoch AI model records where available.
- ACQUISITION-2026-12-06.md and acquisition-log.json: provenance and initial actual counts.

World Bank observations include geographic aggregates; do not double-count them as countries. No macroeconomic indicator measures firm-level SSI. Do not treat search results as proof of originality. Crossref metadata excludes abstracts; Epoch AI data is attributed to Epoch AI under its Creative Commons Attribution terms (https://epoch.ai/data/ai-models). SEC facts derive from public issuer filings; no filing narratives are republished. Report source-specific limitations and actual record counts.
