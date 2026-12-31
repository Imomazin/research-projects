# Detailed results behind the condensed text

The manuscript reports the main finding from each analysis below. This page gives the full tables, generated from the released result files. Values are means with 95 per cent intervals across seeds. "Archived" means recorded for the original experiment and "additional" means run later.

## Reconciliation of the unmatched D2 advantage under C2

| Code and seeds | Tied limits assigned to | Candidates per side | Advantage |
|---|---|---|---|
| Main experiment, archived result | Lower client | 4,000 | 0.0433 [0.0413, 0.0452] |
| Surviving main code, main seeds | Lower client | 4,000 | 0.0443 [0.0419, 0.0466] |
| Surviving main code, controlled seeds | Lower client | 4,000 | 0.0423 [0.0399, 0.0447] |
| Controlled code, controlled seeds | Lower client | 4,000 | 0.0427 [0.0405, 0.0448] |
| Controlled code, controlled seeds | Lower client | 3,000 | 0.0416 [0.0393, 0.0440] |
| Controlled code, main seeds | Upper client | 3,000 | 0.0329 [0.0304, 0.0353] |
| Controlled code, controlled seeds (equals the archived result) | Upper client | 3,000 | 0.0311 [0.0284, 0.0337] |

Each row uses 100 seeds. Changing only the boundary rule, on the same seeds and candidate settings, moves the estimate by 0.0106 [0.0079, 0.0132]. The archived difference is 0.0122. Seed-level values from the surviving main code differ from the archived ones by 0.0106 on average and by up to 0.0352. The reconciliation is therefore not a complete causal account.

Sources: [boundary rule](../revision/results/partition_bridge_summary.csv), [paired change](../revision/results/paired_boundary.csv), [seed and code comparison](../revision/results/bridge_summary.csv), [archive check](../revision/results/historical_audit.json).

## Candidate counts per seed under C2

| Group | Controlled: members | Controlled: non-members | Controlled: matched | Additional: members | Additional: non-members | Additional: matched |
|---|---|---|---|---|---|---|
| Segment 1, no default | 2,201.9 | 277.7 | 277.4 | 4,187.8 | 523.3 | 300.0 |
| Segment 1, default | 373.5 | 154.8 | 154.8 | 585.1 | 245.3 | 245.3 |
| Segment 2, no default | 2,113.3 | 526.1 | 300.0 | 1,429.8 | 358.6 | 300.0 |
| Segment 2, default | 1,486.3 | 186.7 | 186.7 | 995.4 | 123.6 | 123.6 |
| Segment 3, no default | 3,895.7 | 483.8 | 300.0 | 3,926.5 | 491.6 | 300.0 |
| Segment 3, default | 1,050.3 | 130.6 | 130.6 | 974.6 | 121.2 | 121.2 |
| Segment 4, no default | 4,097.1 | 513.1 | 300.0 | 3,619.6 | 447.6 | 300.0 |
| Segment 4, default | 850.1 | 106.2 | 106.2 | 734.8 | 90.2 | 90.2 |
| Segment 5, no default | 4,269.6 | 535.8 | 300.0 | 4,097.0 | 515.5 | 300.0 |
| Segment 5, default | 677.2 | 85.2 | 85.2 | 653.9 | 83.1 | 83.1 |
| Total, matched on outcome and segment | 21,014.98 | 3,000.00 | 2,140.94 | 21,204.62 | 3,000.00 | 2,163.48 |
| Total, matched on outcome only | 21,014.98 | 3,000.00 | 2,999.50 | 21,204.62 | 3,000.00 | 2,999.48 |

The matched count is the same for members and non-members. Counts for the controlled analysis are reconstructed.

Sources: [controlled](counts/controlled_matching_counts_reconstructed.csv), [additional](../revision/results/matching_counts.csv.gz).

## Reference-gap attack under C2, additional runs with a D0C reference

| Target | Unmatched | Matched on outcome | Matched on outcome and segment |
|---|---|---|---|
| D0 | −0.0296 [−0.0319, −0.0274] | −0.0007 [−0.0027, 0.0013] | 0.0013 [−0.0005, 0.0031] |
| D0C | 0.0164 [0.0141, 0.0186] | 0.0092 [0.0070, 0.0113] | 0.0028 [0.0009, 0.0047] |
| D2 | 0.0167 [0.0144, 0.0190] | 0.0090 [0.0068, 0.0111] | 0.0028 [0.0009, 0.0048] |

The unmatched D0 value is negative, so the score responds to the difference between target and reference training as well as to membership.

Source: [attack summary](../revision/results/attack_summary.csv).

## AUC change from clipping

| Experiment | D0C minus D0 | D0C minus norm-matched control |
|---|---|---|
| Main experiment, C1, archived | −0.0014 [−0.0019, −0.0008] | Not evaluated |
| Fixed design, C1, archived | −0.0392 [−0.0401, −0.0382] | −0.0461 [−0.0471, −0.0450] |
| Original design, C1, additional | −0.0004 [−0.0011, 0.0003] | −0.0019 [−0.0024, −0.0015] |
| Original design, C2, additional | 0.0042 [0.0030, 0.0053] | 0.0083 [0.0075, 0.0092] |
| Fixed design, C1, additional | −0.0395 [−0.0403, −0.0386] | −0.0467 [−0.0476, −0.0457] |
| Fixed design, C2, additional | −0.0432 [−0.0444, −0.0420] | −0.0508 [−0.0520, −0.0496] |

Each row uses 100 paired seeds.

Sources: [against D0](../revision/results/paired_D0C_minus_D0.csv), [against the control](../revision/results/paired_D0C_minus_normmatched.csv).

## Factorial experiment on the D0C minus norm-matched difference

| Setting changed | Effect | Holm-adjusted p |
|---|---|---|
| Scaling: constants to training z-scores | 0.0312 [0.0289, 0.0334] | < 0.001 |
| Learning rate: 0.3 to 1.0 | 0.0137 [0.0128, 0.0146] | < 0.001 |
| Inclusion: 0.02 to 128/n | 0.0014 [0.0009, 0.0020] | < 0.001 |
| Aggregation: equal to size-weighted | 0.0002 [−0.0003, 0.0007] | 0.447 |
| Scaling × learning rate | −0.0200 [−0.0215, −0.0185] | < 0.001 |
| Scaling × aggregation | 0.0050 [0.0043, 0.0057] | < 0.001 |
| Scaling × inclusion | −0.0043 [−0.0052, −0.0034] | < 0.001 |
| Inclusion × learning rate | −0.0033 [−0.0039, −0.0027] | < 0.001 |
| Aggregation × learning rate | 0.0014 [0.0010, 0.0019] | < 0.001 |
| Inclusion × aggregation | −0.0004 [−0.0009, 0.0002] | 0.345 |

The experiment uses 24 seeds and 768 fits. It shows dependence on the configuration and does not establish which setting caused the archived difference.

Sources: [effects](../revision/deep_results/factor_effects.csv), [all 16 combinations](../revision/deep_results/factor_cell_summary.csv).

## Record retention and noise in the fixed design

| Retention | Unmatched loss-attack advantage | Jointly matched |
|---|---|---|
| 100% / 100% | 0.0007 [−0.0065, 0.0079] | 0.0011 [−0.0003, 0.0026] |
| 65% / 75% | 0.0227 [0.0153, 0.0302] | 0.0011 [−0.0005, 0.0026] |
| 30% / 50% | 0.0485 [0.0423, 0.0548] | 0.0012 [−0.0004, 0.0027] |
| 10% / 25% | 0.0705 [0.0639, 0.0771] | 0.0005 [−0.0006, 0.0017] |

The table is for a noise multiplier of 1.5, with 20 seeds and 4,000 candidates per side before matching. All 20 paired AUC intervals for noise against clipping alone include zero, which does not establish equivalence. Retention gives the share of defaults kept in the lowest-limit client and of non-defaults kept in the next client. LiRA and OUT-only scores were not evaluated.

Sources: [attacks](../revision/deep_results/stress_attack_summary.csv), [paired AUC](../revision/deep_results/stress_paired_auc.csv).
