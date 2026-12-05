# Revision materials for industries-4695956

This folder holds the revision-stage scripts, raw outputs, cached model scores and analysis workbook behind the
analyses added during review of "Privacy, Trust & Intelligent Systems in Industry 6.0: Private Aggregate Risk
Control for Federated Industrial Decisions" (MDPI Industries, manuscript industries-4695956). The frozen
confirmatory study in `Experiments/Private Risk Control` is unchanged; every script here imports the frozen library
and runner without modifying them.

## Contents

- `Scripts/`: executable Python scripts. `common.py` loads the frozen library and sets the folders; `core.py`
  holds the certification, decision-rule and noise helpers shared by the analyses.
- `Scores/`: calibration and test scores of the frozen FedAvg model (`<task> <design> <seed>.npz`) and of DP-FedAvg
  at ε = 1, 2, 4 and 8 (`... dp<ε>.npz`) for the 65 binary runs, as retrained from the frozen library and seeds.
- `Outputs/`: raw per-run and per-repetition results, summaries, logs and `Tables/` with the regenerated cell values
  of Tables A3 to A6.
- `Revision Analysis Workbook.xlsx`: Tables A3 to A6, the HAI calibration units, the table verification and the
  seed and parameter register.
- `Table Map.csv`: which script and output produce each manuscript table or reported figure.
- `Manifest.csv`: SHA-256 checksum of every file in this folder.

## Data

All datasets are already committed under `Datasets/` with acquisition audits and checksums (see `Datasets/README.md`
and `Data Collection/`). The HAI window table is derived from github.com/icsdataset/hai at commit 2a814ce
(CC BY-SA 4.0) and the Bosch CNC table from github.com/boschresearch/CNC_Machining at commit d60581d (CC BY 4.0).

## Environment

Python 3.13 with the packages in `Requirements.txt` (the frozen study's own requirements are in
`Experiments/Private Risk Control/Requirements.txt`). Runs use the CPU only. The reproduction test below used
Python 3.13.18 with numpy 2.5.3, pandas 3.0.5, scipy 1.18.1, scikit-learn 1.9.1, dp-accounting 0.6.0 and openpyxl 3.1.5.

## Reproducing the tables

From `Revision Materials/Scripts`:

    python "Rebuild Scores.py" --dp           # optional: retrain and overwrite Scores/ (about 15 minutes)
    python "Audit Frozen Policies.py"         # frozen ε_C = 4 FedAvg policies, per-site counts, bin-one diagnostics
    python "Audit All Models.py"              # all 325 run-model combinations, overlaps, H2 under both rules
    python "Per Site and Small Analyses.py"   # per-site summary, steel joint and conditional risk, RT-IoT metrics
    python "Decision Rule Tests.py"           # boundary tests and the alarm-priority comparison
    python "Calibration Budget Sweep.py" 200  # Table A3 raw repetitions (about 15 minutes)
    python "Summarise Calibration Budget.py"
    python "Deflation Attack.py"              # Table A6 raw repetitions (about 15 minutes)
    python "HAI Calibration Units.py"
    python "Assignment Stability Check.py"    # Section 5.6: seeded assignments under removal of one record (a few minutes)
    python "Make Revision Tables.py"          # writes Outputs/Tables/Table A3.csv to Table A6.csv

`Make Revision Tables.py` alone regenerates the table cells from the committed raw outputs in a few seconds.

## Seeds and parameters

Confirmatory seeds are 1 to 10 (1 to 5 for RT-IoT2022), with partitions, roles and models exactly as in the frozen
runs. Noise repetitions use NumPy generators seeded by `[2026, crc32(task|design), seed, 100·ε_C, repetition]` for
Table A3 and `[77, crc32(task|design), seed, 10·ε_C, repetition]` for Table A6, so every repetition is reproducible.
Skellam parameters are calibrated with `calibrate_skellam_mu(ε_C, 1e-5)` from the frozen library; the policy uses
α_miss = 0.10, α_false alarm = 0.05, δ_test = 0.04 and δ_count = 0.01 on the frozen 26-bin grid. Repetitions are noise
draws within a run and are not independent observations of the federation.

## Verification

The cell values in `Outputs/Tables` were compared with the manuscript by `Verify Manuscript Tables.py`
(`Outputs/Table Verification first revision.csv` and `... second revision.csv`; sheet Verification of the workbook).
Against the first revision 218 of 222 printed cells agreed. Table A4 agreed exactly. In Table A3 three values had
been rounded from already rounded figures (19.9% for the ε_C = 2 plug-in exceedance, which is 2,593 of 13,000
run-repetition pairs or 19.946%; 20.9% for the ε_C = 4 uncorrected automation, a mean of 20.947% over the same
13,000 pairs; and −0.3 for the ε_C = 4 paired automation difference, −0.347 percentage points) and in Table A6 the AI4I ε_C = 1 share
(32.9%) had been rounded inconsistently with the rest of the table; all four were corrected in the second revision.
Table A5 omitted the RT-IoT2022 overlaps of the uncorrected and plug-in rules, which were added. Against the second
revision all 226 compared cells agree.

## Reproduction test

On 5 December 2026 the sequence above was run from a clean copy holding only `Experiments/`, `Datasets/` and
`Revision Materials/Scripts/`, with no cached scores or outputs, on a two-core cloud machine. All 325 score files
and every regenerated output file, including the four tables, were identical to the committed versions. The run
took about 52 minutes. It exposed one defect in `Summarise Calibration Budget.py` (the frontier summary failed under
pandas 3.0), which was fixed; the fixed script now also writes `Calibration Budget Frontier by Dataset.csv`, which
had been produced by an interactive step, and both frontier files match the committed versions exactly.

## Assignment stability (round two)

Proposition 2 couples neighbouring datasets so that every record other than the added or removed one keeps its client
and role. `Assignment Stability Check.py` tests whether the frozen seeded code does this: for each of the 95
confirmatory runs it applies `prepare` to the full data and to the data without the first federation record, with the
same seed, and counts the other federation records whose client or role differs (`Outputs/Assignment Stability
Check.csv`). In every run between 274 and 114,427 other records changed (14.1% to 98.2% of the federation): the code
draws Dirichlet shares, clients and roles in sequence from one generator, so the number of records, classes and
observed HAI blocks shifts every later draw. Clients changed only in the simulated designs; in the Bosch and HAI designs, whose clients are natural,
roles changed in every run. The reported budgets therefore describe the mechanism with stable, data-independent assignments, conditional
on the realised partition and client sizes; they do not describe each seeded run. No model was trained for this check.
