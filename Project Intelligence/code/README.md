# Code and run order

Acquisition runs on GitHub-hosted runners through `.github/workflows/project-intelligence-acquire.yml`. Each line of `acquisition/job.txt` becomes one matrix job; pushing a change to that file starts a run and outputs are committed to `datasets/raw` with per-source manifests.

| Order | Command (run from the Project Intelligence folder) | Produces |
|---|---|---|
| Acquisition | `acquisition/Acquire *.py`, `Verify Literature*.py` via the workflow | `datasets/raw/**` |
| 1 | `python "code/pipeline/Select Pilot.py"` | `datasets/interim/Pilot *.csv` |
| 2 | `python "code/analysis/Run Pilot Audit.py"` | `results/feasibility` |
| 3 | `python "code/pipeline/Select Full Extraction.py"` | full and validation document lists |
| 4 | `python "code/pipeline/Build Analysis Tables.py"` | `datasets/interim`, `datasets/processed`, Build Manifest |
| 5 | `python -m pytest -q code/tests` | integrity, timing and leakage tests |
| 6 | `python "code/analysis/Run Descriptives And Validation.py"` | `results/descriptives`, `results/validation` |
| 7 | `python "code/analysis/Run Prediction Models.py" --decision D1 --variant primary` (also D2 primary; D1 y3, closing_split, no_covid, complete_case, shuffled with `--boot 1000`) | `results/<variant> <decision>` |
| 8 | `python "code/analysis/Run Response Timing.py"` | `results/response timing` |
| 9 | `python "code/analysis/Run Additional Robustness.py"` | `results/robustness` |
| 10 | `python "code/analysis/Run UK Validation.py"` | `results/uk validation` |
| 11 | `python "code/analysis/Make Figures.py"` | `results/figures` (SVG and 300 dpi PNG) |
| 12 | `python "code/literature/Build Literature Matrix.py"`; `python "code/pipeline/Build Source Register.py"` | literature matrix; source register and download manifest |

## Post-protocol sensitivity analyses (29 November 2026)

These scripts reuse the outputs of steps 1 to 4 and leave the protocol results untouched. See `research-design/Post Protocol Sensitivity And Deviation Reconciliation.md`.

| Order | Command | Produces |
|---|---|---|
| 13 | `python "code/pipeline/Build As Of Features.py"` | `datasets/processed/Features Strict D1.csv` and `D2`; `results/strict/Availability Audit.csv`, `Audit Evidence.json`, `Strict Sample Sizes.csv` |
| 14 | `python "code/analysis/Run Strict Analyses.py"` | protocol and strict specifications under chronological and rolling-origin designs: `Model Performance All Metrics.csv`, `Paired AUROC Differences.csv`, `Capacity Simulation.csv`, `Capacity Differences.csv`, `D1 Versus D2 Common Cohort.csv`, `Rolling Origin Folds.json`, `Strict Robustness.csv` (about 40 minutes on four cores) |
| 15 | `python "code/analysis/Run Strict Response Timing.py"` | `Strict Landmark Associations.csv`, `Severe Warning Diagnostics.json` |
| 16 | `python "code/analysis/Run Strict UK Validation.py"` | `UK Sensitivity.csv`, `UK Panel Structure.json`, `datasets/processed/UK Harmonised Panel.csv` (reads the saved panel when the raw UK files are absent) |
| 17 | `python "code/release/Update Evidence Dossier.py"` | audit columns and claims C19 to C24 in `results/Evidence Dossier.csv` |
| 18 | `python "code/figures/Draw Theoretical Framework.py"`, `Draw Integrated Framework.py`, `Draw Supplementary Evidence.py` | framework figures and the supplementary evidence figure in `results/figures` |
| 19 | `python "code/release/Build Release Package.py" <tag>` | redacted reproducibility package with SHA-256 manifest |

## Reconstructing from the release package

1. Unzip the package and install the locked environment: `python -m pip install -r "code/Requirements Lock.txt"` (analysis used Python 3.13 on Linux x86-64).
2. From the package root run steps 4 to 19. Steps 1 to 3 and acquisition are only needed to re-download sources; the package already holds the snapshots and extracted excerpts they produce.
3. `Run UK Validation.py` (step 10) needs the raw GMPP attachments, which the package omits because they name individuals. Re-download them with `code/acquisition/Acquire UK Major Projects.py` or rely on step 16, which runs from the harmonised panel.
4. Compare outputs with `release/Package Manifest.json`. Bootstrap results are seeded and should match to the last digit on the same library versions.

Environment: `code/Requirements Lock.txt`. Seeds are fixed (20261129). The earlier `acquire_projects.py` is retained unchanged.
