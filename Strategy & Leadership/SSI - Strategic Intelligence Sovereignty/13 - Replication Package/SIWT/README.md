# SIWT final replication package

Materials for "Can the strategy survive the model? Withdrawal testing for AI-assisted strategic decisions"
(Strategy & Leadership submission, final revision of 11 December 2026).

## Repository deposit

The SIWT materials are distributed across the project’s numbered reference, processed-data, instrument, results, exhibit, replication and verification folders. This directory holds the shareable analysis scripts, environment specification and verification logs. The manuscript, workbook builder and author revision registers are excluded from this deposit. The all-in-one runner expects the directory layout and inputs of the separately supplied replication package. Its commands cannot be run directly from this directory.

## Acquiring the source data

1. Study I. Clone `https://github.com/obastani/GenAICanHarmLearning` and check out commit
   `2f63dae1a01d51453826fe07ef5cf6678e339588`. Set `BASTANI_DIR` to the clone. The repository carries no licence
   file, so its participant-level data are not redistributed here.
2. Study II. Clone `https://github.com/kailas-v/human-ai-interactions` at commit
   `24881cc7586180a9c9742a7dd838aea97d008235` and set `ORIGINAL` to its `haiid_dataset.csv` (MIT licence; cite
   Vodrahalli et al., 2022). The project repository also holds the file in parts under
   `Strategy & Leadership/SSI - Strategic Intelligence Sovereignty/02 - Raw Datasets/HAIID`; run its `assemble.py`
   and set `ASSEMBLED` to the result.
3. Study III. The transcriptions in the project’s processed-data folder are the source. To re-verify, open the provider pages listed in the
   `source_url` column.
4. Catalogue comparison. Set `RAW` to the project repository folder `02 - Raw Datasets` (ai-model-watch and
   modelradar catalogues).

## Restrictions

Bastani et al. participant-level data are not included. No reidentification was attempted. Worked-case values are
constructed for illustration and are not observed data.
