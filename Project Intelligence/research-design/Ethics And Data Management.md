# Ethics and data management

## Data and people

The study uses public, aggregate administrative records about projects and countries: World Bank project metadata, ISR and Project Paper documents, IEG ratings, loan statements, Worldwide Governance Indicators and UK Government Major Projects Portfolio releases. No surveys, interviews or paid data were used. The records name some officials (for example ISR authors, task team leaders and UK Senior Responsible Owners). These names are not used as variables, and the processed tables drop them. The raw metadata snapshots retain the publisher's fields unchanged for provenance.

Both authors' institutions may still require a low-risk secondary-data ethics declaration. Authors should check the University of Greenwich and the second author's institutional procedures and record the outcome here before submission.

## Licences and redistribution

| Source | Licence | What this repository holds |
|---|---|---|
| World Bank Projects & Operations, WDS metadata, IEG ratings, loan statements, contract awards, WGI, country codes | CC BY 4.0 | Raw snapshots or aggregates with hashes |
| World Bank document text (ISRs, Project Papers) | Documents are generally CC BY 3.0 IGO unless a document states otherwise; check before reuse | Rating-relevant excerpts and SHA-256 hashes of each full text, not full documents |
| UK GMPP releases | Open Government Licence v3.0 | Original attachments |
| IBRD and IDA historical statements (about 600 MB each) | CC BY 4.0 | Project x statement-date aggregates and the raw file hash; raw files are re-downloadable from FinancesOne |

Attribution: World Bank and IEG data, CC BY 4.0; contains public sector information licensed under the Open Government Licence v3.0.

## Reproducibility and storage

Acquisition runs on GitHub-hosted runners through `.github/workflows/project-intelligence-acquire.yml` because the analysis workspace could not reach publisher hosts. Every source folder holds a manifest with retrieval time, URL, byte count, SHA-256 and record count; `datasets/metadata/Download Manifest.csv` compiles them. Analysis runs locally from the committed snapshots with `code/Requirements Lock.txt`. No confidential correspondence or unpublished manuscript drafts are stored here.

## Use of AI in this work

An AI assistant wrote the acquisition, extraction and analysis code, ran it and compiled the evidence files under the authors' brief. Authors must review the code and outputs, write the manuscript themselves and disclose AI assistance in line with Emerald's policy.
