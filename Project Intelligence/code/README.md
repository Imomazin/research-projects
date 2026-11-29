# Code and run order

Acquisition runs on GitHub-hosted runners through `.github/workflows/project-intelligence-acquire.yml`. Each line of `acquisition/job.txt` becomes one matrix job; pushing a change to that file starts a run, and outputs are committed to `datasets/raw` with per-source manifests.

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

Environment: `code/Requirements Lock.txt`. Seeds are fixed (20261129). The earlier `acquire_projects.py` is retained unchanged.
