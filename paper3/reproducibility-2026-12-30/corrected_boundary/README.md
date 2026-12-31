# Corrected client boundary rule in the controlled C2 analysis

The controlled candidate-selection analysis placed a credit limit equal to a quintile boundary in the higher-limit client. The main experiment places it in the lower-limit client. This folder holds the controlled analysis rerun with the main experiment's rule and no other change. It covers 100 seeds (17286 to 17385) and treatments D0, D0C and D2.

Signed attack advantage for D2 under C2, mean and 95 per cent Student-t interval across seeds:

| Candidate selection | Earlier rule | Corrected rule | Candidates per side, corrected |
|---|---|---|---|
| Unmatched | 0.0311 [0.0284, 0.0337] | 0.0416 [0.0393, 0.0440] | 3,000 |
| Matched on outcome | 0.0217 [0.0197, 0.0237] | 0.0063 [0.0043, 0.0084] | 2,999.5 |
| Matched on outcome and segment | -0.0003 [-0.0021, 0.0015] | -0.0001 [-0.0018, 0.0017] | 2,163.5 |
| Unmatched minus outcome-matched | 0.0094 [0.0067, 0.0120] | 0.0353 [0.0329, 0.0377] | |
| Unmatched minus jointly matched | 0.0314 [0.0284, 0.0343] | 0.0417 [0.0391, 0.0443] | |
| Reference gap, unmatched candidates | 0.0174 [0.0142, 0.0206] | 0.0302 [0.0271, 0.0334] | 3,000 |

Candidate counts are means over seeds. Earlier-rule values are those of the archived run, for which the reconstructed counts are in `supplementary_checks/counts`. The two sets of results must not be combined.

## Files

- `run_corrected_boundary.py`: the analysis. It uses the training code in `revision/legacy_controlled.py`.
- `results/summary.csv`: means and intervals for all three treatments.
- `results/seed_results.csv`: one row per seed, treatment and candidate selection.
- `results/group_counts_by_seed.csv` and `results/group_counts_mean.csv`: counts in each group before and after matching.
- `SHA256SUMS`: checksums of these files.

## Run

Obtain the dataset as described in `inputs/DATA.md`, then from the parent folder:

    python corrected_boundary/run_corrected_boundary.py inputs/taiwan.xls --boundary left --out OUTPUT_FOLDER

`--boundary right` applies the earlier rule. It reproduced all 1,200 archived seed-level advantages exactly.

These files were added on 31 December 2026 and are not part of the Zenodo version 1.0 archive.
