# Scientific findings and limitations — evidence release 30 December 2026

## Experimental design and reproducibility
The initial extension ran 2,592 planned model fits (1,600 targets, 200 separate reference models, 192 shadows, 400 cross-over fits, 200 partition diagnostic fits). The additional extension ran 1,416 new fits: 768 factorial, 480 stress–noise grid, 128 independent attack shadows and 40 independent target models. Total planned experimental fits: 4,008, excluding selected repeat checks. A separate selected reproduction of C2 seed 200001 yielded numerical parity within 1e-12. Extended validation checks confirm complete cells, paired sampling, no duplicate seed/cell observations, matching counts, shadow coverage, threshold calibration and maximum norm residual 4.2633e-14. See validation logs; all newly generated aggregate tables, code, seeds, environment and checksums are provided. Original historical archive input files remain with the authors. Runs share the same public benchmark, not independent institutions.

## 1. Historical numerical reconciliation
The archived unmatched C2/D2 advantage is 0.043267; controlled archive 0.031064 is exactly reproducible over 100 seeds. The surviving historical main implementation replay is 0.044254 in mean but individual seed mean absolute deviation is 0.010589; exact original per-seed provenance has not been verified. The same-100-seed cross-over holds training and sampling streams fixed, varying credit-limit boundary ties: left convention 0.041621 and right convention 0.031064 on the reference-disjoint 3,000 pool (difference 0.010557, around 87% of the archived difference in magnitude). Left-sided full 4,000 pool 0.042661; residual 0.000606 vs archival main mean remains unassigned. Tie allocation affects client membership, retained prevalence and stress intervention. This is a specific diagnostic, not an exact causal decomposition of undocumented historical runs.

## 2. Initial attack and accounting results
Fresh original-like severe-stress D2, 100 seeds: unmatched 4,000 loss advantage 0.041178 [0.038968,0.043388]; outcome matched 0.006898 [0.005005,0.008791]; segment×outcome matched 0.000136 [-0.001271,0.001543]. The separate five-client reference-gap matched advantage 0.002816 [0.000868,0.004764] is positive; gap uses true-class logits, not the historical log-probability gap. Initial LiRA 64 shadows per arm (192 total) yields D2 full unmatched 0.004104 [0.001840,0.006367], matched 0.001352 [-0.001150,0.003853]. Matching changes the estimand and cannot establish absence of leakage.

600 archived D2 privacy accountant entries independently cross-checked (max numerical error 3.6415e-14 with tighter conversion). Historical C1 max epsilon 2.407162, C2 max 4.041846. Exact integer RDP grid 2–128 documented; original fractional orders and full original mechanism assumptions not recovered. For balanced neighboring output hypothesis distributions satisfying both DP directions, threshold advantage TPR−FPR <= (exp(epsilon)−1+2delta)/(exp(epsilon)+1). At epsilon=2.41 and delta=1e-5, bound 0.835175012. DP ROC envelope area <=0.917588330, hence signed 2AUC−1 <=0.835176660, under that adjacent-output setting. Neither bound is universal for pooled empirical candidate populations. Data-derived preprocessing, q and aggregation prevent a raw-record end-to-end guarantee for the original-like runs. The fixed-public design uses independent ideal noise, fixed q=.02, 400 local steps, stable public keys, fixed scales/edges/weights and separate public auxiliary data; basic RDP epsilon=1.642658 at sigma=1.5, delta=1e-5 under these assumptions. Final private model release only, not research diagnostics or seed-disclosed deployments.

## 3. Round 3A — factorial utility analysis
The previously observed original-like C1 difference (clipped minus norm-matched AUC −0.001942) contrasted with fixed-public C1 −0.046672. Complete 2^4 factorial crosses feature scaling, sampling rate, aggregation and learning rate on identical fixed-ID C1 splits, 24 new seed blocks, 16 configurations × two arms. Paired minibatches and per-step clipping norm matched at each arm's current parameter vector; parameter trajectories can differ. AUC delta low-all −0.047108 [−0.049466,−0.044749] vs high-all −0.001508 [−0.002425,−0.000590]. Holding all other factors low, switching only to train z-score gives −0.007372. Marginal effects (high minus low, averaged across other factor levels):

| Factor | Mean effect (AUC units) | 95% seed CI | Holm p |
|---|---:|---:|---:|
| Train z-score vs fixed public scaling | +0.031152 | [0.028864,0.033439] | 2.23e-18 |
| LR 1.0 vs .3 | +0.013674 | [0.012753,0.014596] | 3.60e-19 |
| q=128/n vs .02 | +0.001436 | [0.000877,0.001995] | 6.46e-5 |
| Size vs equal aggregation | +0.000189 | [−0.000316,0.000693] | 0.447 |

Scaling × LR interacts (difference-in-differences −0.019991; [−0.021479,−0.018502], Holm p=2.71e-18). All ten contrasts are in factor_effects.csv; p-values adjusted across four main and six two-way terms. This establishes strong configuration dependence on the controlled common base; it does not assert that historical preprocessing changes alone caused the entire older gap. The factorial designs with fitted scaling/adaptive q/size weights are utility diagnostics, not new end-to-end DP certificates. Fixed public scales are part of the formal mechanism, so simply replacing them with fitted scaling is not a valid way to retain its formal guarantee.

## 4. Round 3B — privacy utility operating envelope
480 fits = 20 fresh seed blocks × four nested stress levels × six multipliers (including clipping-only). At severe retention, utility AUC and standard basic RDP epsilon (delta=1e-5):

| sigma | epsilon | Predictive AUC | Paired delta AUC from clipped-only (95% CI) |
|---:|---:|---:|---:|
| 0 | infinity | 0.655054 | reference |
| .75 | 7.085891 | 0.654923 | −0.000131 [−0.000477,0.000214] |
| 1 | 3.409663 | 0.654870 | −0.000184 [−0.000645,0.000278] |
| 1.5 | 1.642658 | 0.654762 | −0.000292 [−0.000986,0.000402] |
| 2 | 1.118997 | 0.654633 | −0.000421 [−0.001354,0.000513] |
| 3 | 0.695628 | 0.654344 | −0.000710 [−0.002119,0.000699] |

Incremental noise cost is small on this model, with all severe-condition paired intervals spanning zero; this is not proof of exact equality or a general recommendation for all applications. Absolute AUC is lower than original-like pipeline, and calibration and average precision vary with stress; all metrics and per-client results are supplied. Retention stress modifies candidate composition. Epsilon values only for fixed-public mechanism (fixed q, independent Gaussian noise, stable public keys, final model, protected training partition). No privacy guarantee for sigma=0, public evaluation sets, research metrics, fixed public random seeds or non-private diagnostic models.

## 5. Round 4 — independent attack robustness and falsification
Two independent 64-shadow D2 banks plus pooled 128; 40 independently seeded C2 D2 targets, and separate secondary re-evaluation of prior 100. Total 168 additional fits; 33,600 attack metrics, 700 calibrated evaluations, 14,000 within-stratum metrics, 140 composition diagnostics, 700 negative-control draws. Bank A eligible 29,998/30,000, B and AB 30,000; pooled minimum IN=15, OUT=8. All attacks compared on common eligible candidate pools within each bank. Five scores predefined: raw loss/true-class confidence, fixed Gaussian LiRA, per-example variance-shrunk Gaussian LiRA (8 prior degrees), OUT-only z score, OUT-only empirical rank. The primary cohort is fresh40; 95% seed intervals:

| Attack | Unmatched advantage | Segment × outcome matched advantage | Matched 95% CI |
|---|---:|---:|---|
| Direct | 0.039497 | −0.001188 | [−0.003435,0.001060] |
| Fixed-variance LiRA | 0.005265 | 0.003426 | [−0.001206,0.008058] |
| Shrinkage LiRA | 0.009671 | 0.002092 | [−0.002331,0.006515] |
| OUT-only z | 0.008227 | 0.009063 | [0.005101,0.013025] |
| OUT-only rank | 0.008363 | 0.008900 | [0.005062,0.012738] |

The outcome is nuanced: the direct matched effect meets the prespecified illustrative equivalence margin ±0.005 signed advantage by 90% CI [−0.003060,0.000685]; the two matched LiRA scores do NOT meet that narrow margin; the OUT-only scores retain small positive effects. Thus matching does not eliminate membership inference and the study does not prove privacy. AUC advantage is a ranking measure, distinct from TPR−FPR at an operational threshold. For pooled shrink-LiRA matched TPR at FPR ≤1%=0.010509 [0.009742,0.011275]; at FPR ≤0.1%=0.001689 [0.001359,0.002020]. Independent calibration half at 1% target FPR, evaluated on a separate unmatched nonmember pool: shrink-LiRA empirical FPR=0.010275 [0.009546,0.011004]; member TPR=0.010058 [0.009311,0.010806]. No member inputs to threshold selection. A/B paired bank discrepancies are reported to show shared-shadow sensitivity. No stratum-specific direct or shrink-LiRA signed advantage passes Holm 5% threshold within ten client×outcome tests per attack on the fresh cohort; small stratum power does not establish equivalence. Negative control fresh40 mean +0.002870 [−0.000189,0.005929], prior100 −0.000822 [−0.002240,0.000596].

**Composition falsification:** twenty within-segment×outcome permutations per seed preserve candidate group membership counts but break within-stratum membership association with score. Fresh40 observed direct advantage 0.039497, null preserving composition 0.042918 [0.040295,0.045541], paired observed−null −0.003420 [−0.006520,−0.000321]; prior100 observed 0.041178, null 0.041570, residual −0.000393 [−0.002061,0.001276]. This supports a strong between-group composition explanation for raw unmatched attack score in this setting; it is not universal, is not a causal decomposition, and the negative residual and alternative attack effects are reported without filtering.

## 6. Limitations and reporting guidance
- Exact controlled archive replication does not resolve every historical main-generation seed discrepancy.
- Fixed-public design improves accounting transparency but differs from the original-like pipeline. Formal claims require stable public preprocessing, routing and auxiliary data; no deployed raw-record privacy guarantee for the original pipeline.
- One benchmark dataset, repeat-seed inference, overlapping public records and shared shadow bank. No independent financial institution, external dataset, real deployment guarantee or proof of absence of memorisation. All attacks are lower-bound evaluations. The illustrative equivalence margin is neither a policy standard nor a safety guarantee.
- All 16 factorial and 24 stress/noise configurations are reported; count checks include all raw fits. Avoid cherry-picking, overgeneralising p-values or treating finite-sample ROC points as privacy bounds. Positive residual effects matter scientifically.
- Source file integrity checks are provided for every distributed artifact; code and data source allow regeneration of transient score caches. Independent author verification and manuscript-specific review remain necessary. No manuscript edits or submission were made in this release.
