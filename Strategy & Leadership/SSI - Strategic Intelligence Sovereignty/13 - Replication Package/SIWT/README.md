# SIWT final replication package

Materials for "Can the strategy survive the model? Withdrawal testing for AI-assisted strategic decisions"
(Strategy & Leadership submission, final revision of 11 December 2026).

## What is here

| Folder | Contents |
|---|---|
| `scripts/` | Analysis, robustness, predictive, exhibit, register and workbook scripts; `run_all_final.py` runs everything |
| `data/` | Official lifecycle transcriptions (provider pages retrieved 11 December 2026); the pre-June 2024 OpenAI rows found on re-verification |
| `outputs/study1`, `outputs/study2`, `outputs/study3` | Derived analytical outputs (aggregate tables only) |
| `outputs/exhibits` | Exhibits 1 to 4 as PNG (400 dpi) and editable SVG |
| `outputs/siwt` | SIWT specification, domains and anchors, worked-case inputs (constructed values) |
| `outputs/registers` | Publisher policy record, novelty and overlap registers, claim register, author revision register, audit |
| `outputs/references` | Crossref verification of the reference list |
| `checks/` | Assertions, output comparison and sha256 hashes from the clean re-run |
| `environment.txt` | Python and package versions used |
| `repository-manifest.csv` | Where each item belongs in the public project repository and whether it was deposited |

## Acquiring the source data

1. Study I. Clone `https://github.com/obastani/GenAICanHarmLearning` and check out commit
   `2f63dae1a01d51453826fe07ef5cf6678e339588`. Set `BASTANI_DIR` to the clone. The repository carries no licence
   file, so its participant-level data are not redistributed here.
2. Study II. Clone `https://github.com/kailas-v/human-ai-interactions` at commit
   `24881cc7586180a9c9742a7dd838aea97d008235` and set `ORIGINAL` to its `haiid_dataset.csv` (MIT licence; cite
   Vodrahalli et al., 2022). The project repository also holds the file in parts under
   `Strategy & Leadership/SSI - Strategic Intelligence Sovereignty/02 - Raw Datasets/HAIID`; run its `assemble.py`
   and set `ASSEMBLED` to the result.
3. Study III. The transcriptions in `data/` are the source. To re-verify, open the provider pages listed in the
   `source_url` column.
4. Catalogue comparison. Set `RAW` to the project repository folder `02 - Raw Datasets` (ai-model-watch and
   modelradar catalogues).

## Running

```
python -m pip install -r environment.txt
cd <package root>
python scripts/run_all_final.py outputs-rerun
OUT=outputs python scripts/build_workbook_final.py "<workbook path>"
```

`run_all_final.py` writes every output into a clean folder, checks eleven headline values, records sha256 hashes
of inputs and outputs and compares each CSV with the reference outputs. Seeds are fixed (20261211).

## Restrictions

Bastani et al. participant-level data are not included. No reidentification was attempted. Worked-case values are
constructed for illustration and are not observed data.
