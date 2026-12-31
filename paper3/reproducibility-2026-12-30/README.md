# Federated credit-risk forecasting: reproducibility and extended experiments
**Evidence release — 30 December 2026**

A versioned, executable research supplement for privacy-resilient federated credit-risk forecasting under operational stress. It contains the aggregate reconciliation outputs, two initial rounds of experiments and two further sensitivity/validation rounds. All planned experimental cells, including null, contrary and positive signals, are retained; no filtering on significance. The primary benchmark is the UCI Default of Credit Card Clients dataset (30,000 records).

## Start here

- [Scientific findings and limitations](FINDINGS.md)
- [Initial experiment protocol](revision/protocol.md) | [Extended protocol](revision/deep_protocol.md)
- [Data provenance and source](inputs/DATA.md) | [Environment](requirements.txt) | [File integrity manifest](SHA256SUMS)
- [Initial results validation](revision/results/validation.log) | [Extended results validation](revision/deep_results/validation.log)

## Evidence index

| Component | Results and code |
|---|---|
| Historical numerical reconciliation | [Archive cross-check](revision/results/historical_audit.json), [boundary experiment](revision/results/partition_bridge.csv), [boundary contrasts](revision/results/paired_boundary.csv), [cross-over raw data](revision/results/bridge.csv) |
| Initial privacy accounting | [600 accountant calculations](revision/results/historical_accountant_crosscheck.csv), [schedule calculation](revision/results/schedule_crosscheck.csv) |
| Initial utility and clipping controls | [Utility by seed](revision/results/utility.csv.gz), [Utility summary](revision/results/utility_summary.csv), [paired norm-matched contrasts](revision/results/paired_D0C_minus_normmatched.csv) |
| Initial membership-inference evaluation | [Attack metric records](revision/results/attacks.csv.gz), [Attack summary](revision/results/attack_summary.csv), [matching counts](revision/results/matching_counts.csv.gz), [LiRA](revision/results/lira.csv.gz), [Shadow audit](revision/results/lira_shadow_audit.csv) |
| Round 3A: factorial configuration | [Complete 768-fit table](revision/deep_results/factor_raw.csv), [16-cell means and uncertainty](revision/deep_results/factor_cell_summary.csv), [factorial contrasts with Holm correction](revision/deep_results/factor_effects.csv) |
| Round 3B: stress × privacy budget | [480-fit table](revision/deep_results/stress_raw.csv), [Utility summary](revision/deep_results/stress_utility_summary.csv), [Paired contrasts](revision/deep_results/stress_paired_auc.csv), [Accountant](revision/deep_results/stress_accountant.csv), [Attacks](revision/deep_results/stress_attacks/README.md), [Attack summary](revision/deep_results/stress_attack_summary.csv), [Client summary](revision/deep_results/stress_client_summary.csv) |
| Round 4: Independent stronger attacks | [All bank A metrics](revision/deep_results/independent_attacks_bank_A.csv.gz), [Bank B](revision/deep_results/bank_B/README.md), [Pooled 128-shadow bank AB](revision/deep_results/independent_attacks_bank_AB.csv.gz), [Attack summary](revision/deep_results/independent_attack_summary.csv), [Coverage](revision/deep_results/shadow_banks.csv), [Bank stability](revision/deep_results/shadow_bank_stability.csv) |
| Calibration and population composition | [Independent threshold calibration](revision/deep_results/calibrated_attacks.csv), [Calibration summary](revision/deep_results/calibrated_summary.csv), [Composition null](revision/deep_results/composition_null.csv), [Composition summary](revision/deep_results/composition_summary.csv), [Stratum-specific inference](revision/deep_results/within_stratum.csv.gz), [Stratum-level summary](revision/deep_results/within_stratum_summary.csv), [Negative control](revision/deep_results/permutation_negative_control.csv) |
| Supplementary checks | [Guide](supplementary_checks/README.md), [Detailed results tables](supplementary_checks/DETAILED_RESULTS.md), [1,800 accountant recalculations](supplementary_checks/accountant/accountant_validation.csv), [Reconstructed matching counts](supplementary_checks/counts/controlled_matching_counts_reconstructed.csv), [Figure 3 and graphical abstract data](supplementary_checks/figures) |
| Executable code | [Initial runner](revision/run.py), [Initial summary/validation](revision/summarize.py), [Boundary diagnostic](revision/partition_bridge.py), [Extended runner](revision/deep.py), [Extended summary/validation](revision/deep_summarize.py) |

All tables are either plain CSV or standard gzip-compressed CSV. Individual records, per-record membership, scores, model weights, original historical archive inputs and private editorial materials are not included. Aggregate seed-level tables include all planned runs. The independent-attack table is sharded by shadow bank in original order to simplify retrieval. The unpack script restores the full table.

## Reproduce from this directory

Python 3.12.16 was used; exact package versions are in requirements.txt. Retrieve the original UCI workbook following inputs/DATA.md. The publication-facing historical controlled implementation is now included. Fresh and extended modes require only the public benchmark and the included code; historical archive inputs are required only for optional archival diagnostics.

```sh
# After cloning the repository, cd to paper3/reproducibility-2026-12-30
python -m pip install -r requirements.txt
python unpack_results.py
python revision/run.py fresh --workers 6
python revision/run.py lira --workers 3
python revision/deep.py factor --workers 5
python revision/deep.py stress --workers 2
python revision/deep.py attack --workers 2
python revision/deep_summarize.py
```

For the archival diagnostic only, obtain the historical result inputs from the authors and verify their hashes in inputs/DATA.md before additionally running `python revision/run.py account`, `python revision/run.py bridge --workers 3`, `python revision/partition_bridge.py`, and `python revision/summarize.py`. These original archives are not distributed in this public release; all computed aggregate reconciliation and accounting outputs are supplied.

The [publication-facing controlled implementation](revision/legacy_controlled.py) preserves the executable body of historical source blob a076001ccda011e833ee1bcb4064c2a2fa9230d3 (base commit 6eb4e4e82323aafd85eab36f299e768a167829f1); only its documentation header has been revised to describe the experiment. The runner defers the historical main-archive import to the bridge diagnostic, allowing fresh and extended modes to run from a clean evidence copy without unpublished archives. The initial fresh run regenerates ephemeral target score caches needed by the two subsequent attack stages. They are not part of the publication. Copy this directory before rerunning to maintain the released benchmark and summaries. Repeated runs use deterministic simulation seeds; real deployments must use secret, appropriate randomness rather than disclosed research seeds.

## Interpretation

All intervals reflect repeated seed variability on one fixed dataset; they do not measure uncertainty across financial institutions. Signed attack advantage is 2 × attack ROC AUC − 1; it is not a universal DP guarantee or threshold-test advantage. The original-like data-dependent pipeline has only conditional accounting, not an end-to-end raw-record guarantee. The separate fixed-public mechanism's formal budget applies to the specified protected training partition under stated assumptions and to the final model only. No attack is a certificate of absence of leakage. See FINDINGS.md for results that qualify those conclusions.
