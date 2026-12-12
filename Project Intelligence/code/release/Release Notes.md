# Project Intelligence reproducibility release

Code, data snapshots and results for "Beyond Project Management: Project Intelligence as a Strategic Organisational Capability" (Imo J. Enang and Ambisisi Ambituuni, submitted to Strategy & Leadership).

## Contents

The release asset is a redacted copy of the `Project Intelligence` folder at the tagged commit. It holds the acquisition, pipeline and analysis code, source snapshots, extracted document excerpts, aggregated loan records, derived tables and every result file. `release/Package Manifest.json` lists the SHA-256 of each file and `release/Redaction Log.json` records what was removed. Complete original publisher documents and files are not redistributed and are re-downloaded by the acquisition scripts.

## What changed since the frozen protocol

The frozen protocol and its results are unchanged. A post-protocol point-in-time audit removed predictors not available as of each decision date (evaluation-time region, practice group, lending group and FCS labels, current commitment and the 2026 WGI vintage) and added a rolling-origin design that trains only on outcomes evaluated before each test year. H1 to H4 remain unsupported. The integration gain 12 months before closing falls from +0.034 to +0.022 and is not robust to rolling-origin training. The government effectiveness main effect is not robust. The UK adverse result holds. See `research-design/Post Protocol Sensitivity And Deviation Reconciliation.md` and the audit columns of `results/Evidence Dossier.csv`.

## Personal information

Projects API person fields and WDS author fields are removed, staff names after role labels in document excerpts are replaced with `[redacted]` and the UK GMPP attachment files, which name Senior Responsible Owners, are omitted. The UK analysis runs from `datasets/processed/UK Harmonised Panel.csv`.

## Licences

World Bank FinancesOne datasets (DS00053, DS00975, DS00976, DS00005) are CC BY 4.0. Other World Bank datasets fall under the World Bank Terms of Use for Datasets (CC BY 4.0 unless labelled otherwise). World Bank documents carry their own licences; only excerpts are included. UK GMPP data are under the Open Government Licence v3.0. Details and verification status: `datasets/Data Inventory And Licences.md`.

## Reconstruction

Follow `code/README.md`, section "Reconstructing from the release package".
