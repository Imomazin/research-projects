# Project Intelligence: revision R1 materials

Replication materials for the first revision (R1) of *Project Intelligence as a Strategic Organisational Capability*, prepared in December 2026 in response to peer review. Everything in this folder was added after the frozen protocol. The protocol, data snapshots, analysis code and original results elsewhere in `Project Intelligence/` are unchanged; the frozen protocol state is commit `420865cd63b64d7f152acc27258de74a3dd88c85`.

## Contents

| Folder or file | What it holds |
|---|---|
| `results/` | Every R1 result file cited in the revised manuscript and its supplementary materials (country-cluster bootstrap, equivalence and non-inferiority bounds, review-capacity lift, narrative models, risk-rating analyses, cohort selection, capability proxies, restructuring classification and misclassification sensitivity, UK embargo and rolling-origin designs, validation sampling designs). `R1 File Descriptions.csv` describes each file. |
| `results/figures/` | Figures 1 to 3 of the revised manuscript. |
| `code/classify_restructuring.py` | Improved restructuring classifier: change tables, checkboxes and data-sheet fields first, then sentence rules with negation, history, deferral and indicator filters. |
| `code/R1 Analysis Notebook.ipynb` | Every R1 analysis cell in the order run (outputs removed). `R1 Analysis Cells.py` holds the same code as plain Python. |
| `code/figures/` | Scripts that draw Figures 1 to 3 (`figstyle.py` holds shared styling). |
| `validation/` | Public versions of the two validation instruments for the restructuring classification: the 355-document register and the 105-document streamlined sample. Source extracts are withheld; each row links to the public World Bank document. |
| `R1 Data Dictionary.csv` | Every column of every result file. |
| `R1 Manifest.json` | SHA-256 hashes of the frozen inputs read by the R1 analyses and of every file in this folder. |
| `requirements.txt` | Python environment used for R1. |

## Reproducing the R1 results

1. Check out this commit and install the environment: `python -m pip install -r "Project Intelligence/revision R1/requirements.txt"` (Python 3.13, Linux x86-64).
2. From the repository root, create `cache/` and `results/revision/`, then run the cells of `code/R1 Analysis Notebook.ipynb` in order. Paths in the cells are relative to the repository root; the protocol modules are loaded from `Project Intelligence/code/analysis`.
3. Seeds are fixed: 20261129 for bootstrap resamples, the misclassification simulation and the 355-document register; 20261210 for the streamlined validation sample. Seeded results should reproduce on the same library versions.
4. Compare outputs with `R1 Manifest.json`.

The notebook is an execution record: some early cells were superseded by later cells, and cells were re-run after kernel restarts. Each result file comes from the last run of the cell that writes it.

## What is not included

- Free-text evidence sentences from restructuring documents and the source extracts in the validation instruments are withheld from this public folder. They can be regenerated from the excerpt shards in `datasets/raw/World Bank Document Text/Full` with `classify_restructuring.py`.
- No human coding of the validation instruments has been completed. The classifier has been checked only against structured fields in Implementation Status and Results Reports, which measures agreement between sources, not accuracy.
- Manuscripts, peer-review correspondence and author working files are not part of the repository.

## Licences

World Bank FinancesOne datasets are licensed CC BY 4.0, other World Bank datasets fall under the World Bank Terms of Use for Datasets and UK Government Major Projects Portfolio data are published under the Open Government Licence v3.0. Code in this folder is released with the rest of the repository.
