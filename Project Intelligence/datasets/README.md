# Data acquisition and governance

The source register contains official publisher landing pages checked 29 November 2026, now updated with actual acquisition status and record counts. Downloads were completed on 29 November 2026 by `.github/workflows/project-intelligence-acquire.yml`; see `metadata/Download Manifest.csv`. World Bank Projects & Operations is publicly catalogued under CC BY 4.0; check each other dataset and each document's terms independently before redistribution. Do not assume all public documents are open licensed.

Use https://search.worldbank.org/api/v3/projects for project metadata and https://search.worldbank.org/api/v3/wds for document metadata (documented rows/os pagination). Use the current publisher export for IEG, finance and procurement, recording actual download endpoints. Capture API responses unchanged and retain retrieval dates, SHA-256 hashes, file sizes, terms, schema and row counts. Respect rate limits and access controls. No paid subscriptions.

## Directories

raw/: immutable licensed source snapshots or pointers and hashes.
interim/: harmonised tables and extraction outputs.
processed/: frozen analysis-ready datasets and split definitions.
metadata/: source manifest, field mapping, exclusion logs and provenance.

Exclude post-cutoff and planned/future projects, duplicate source records and invalid IDs. Keep unknown values missing. Build an explicit crosswalk for country ISO3 and multi-country projects; never join by project name alone. Aggregate financial and procurement rows before joining at project-period grain. Record unmatched keys, duplicates, temporal coverage, missingness, and changes in sample composition. Check the difference between reporting date, publication date and retrieval date. Never represent a later amended value as known earlier.
