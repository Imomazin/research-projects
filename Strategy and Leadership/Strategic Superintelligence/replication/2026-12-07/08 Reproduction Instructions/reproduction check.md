# Reproduction check

Date: 7 December 2026. Inputs: fresh clone of commit 08a16c6ffaa2405098d128fe8fc9f04f3833747c; all 261 input files matched `input-file-checksums.csv`.

The pipeline in `run_all.sh` was run twice from separate copies of the scripts in `03 Analytical Scripts`. The table compares each output of run 2 with run 1.

| File | SHA-256 (run 2) | Result |
|---|---|---|
| aggregate-corporate-ai-deals.csv | `f22bbb9b9278cf26…` | byte-identical |
| announcement-classification.csv | `d24f5573de62900a…` | byte-identical |
| audit-sec-panel.csv | `c99e3606465a46d6…` | byte-identical |
| capex-intensity-dispersion.csv | `637d4c3c58fc7222…` | byte-identical |
| case-series-sec-corrected.csv | `7d12f73d6c82001e…` | byte-identical |
| correlations.csv | `8871e2d2f85b3b73…` | byte-identical |
| descriptives.csv | `1590adf5c3371396…` | byte-identical |
| disclosure-coverage-by-fy.csv | `ca702a0566072d93…` | byte-identical |
| disclosure-financial-merged-corrected.csv | `a6c1eeb526497a26…` | byte-identical |
| dispersion-contributions.csv | `065e6d6c55c8426a…` | byte-identical |
| dispersion-leave-one-out.csv | `37b76da8826ffa56…` | byte-identical |
| dispersion-robustness.csv | `9cdef0b172b3cda9…` | byte-identical |
| epoch-threshold-series.csv | `d704ba9f1ec098e9…` | byte-identical |
| fe-coefficient-scale.csv | `162867e071c73667…` | byte-identical |
| fe-cv3-jackknife.csv | `464d99520b6ef6dc…` | byte-identical |
| fe-minimum-detectable-effects.csv | `27819b52fadf3a93…` | byte-identical |
| fe-principal-estimates.csv | `717e3d02f6c0b462…` | byte-identical |
| fe-publication-aligned.csv | `c8e8d34f779f9fbf…` | byte-identical |
| fe-robustness.csv | `5fc5453e0fb7bed2…` | byte-identical |
| fe-wild-bootstrap-verified.csv | `57583460c9cad82d…` | byte-identical |
| fe-wild-pvalue-curves.csv | `cd3179cd1f2bf2ea…` | byte-identical |
| fe-within-between.csv | `4b8d8176c9b9583e…` | byte-identical |
| headline-results.csv | `a458121d01ab7495…` | byte-identical |
| jrc-adjusted-regressions.csv | `30ad0db356009bdc…` | byte-identical |
| jrc-q5-minus-q1-1999.csv | `5c6ed8a83c8afa2c…` | byte-identical |
| jrc-q5-minus-q1.csv | `d2127325f25be6a3…` | byte-identical |
| jrc-quintile-stability.csv | `f94c7a1b1801ec81…` | byte-identical |
| jrc-rd-concentration.csv | `eac7d2875616cccc…` | byte-identical |
| jrc-validation-checks.csv | `f251f54c870196f8…` | byte-identical |
| jrc-window-completion.csv | `dc6c9e3e3d35c441…` | byte-identical |
| locator-context-coding.csv | `86b0813cfd1dcee6…` | byte-identical |
| locator-context-summary.csv | `213d3dc857382950…` | byte-identical |
| loo-capex_int_chg_next.csv | `b50faf21549f427d…` | byte-identical |
| loo-op_margin_next.csv | `1ea0815a080181a5…` | byte-identical |
| loo-rev_growth_next.csv | `8b2491bdce520542…` | byte-identical |
| matched-firms-fy2022-fy2025.csv | `93f785335d3be905…` | byte-identical |
| matched-firms-rank-correlations.csv | `7b3f26f2ad3d5e98…` | byte-identical |
| matched-firms-threshold-sensitivity.csv | `f8e8f1fb5846a10d…` | byte-identical |
| pooled-rank-correlations-descriptive.csv | `b9e4a9280c608899…` | byte-identical |
| revision-results.json | `239803b5eb1d06c3…` | byte-identical |
| sample-reconciliation.csv | `7bab4093970095aa…` | byte-identical |
| sec-firm-year-panel-corrected.csv | `5110b8b3765e80e8…` | byte-identical |
| tables.json | `49f4bc254d2cb647…` | byte-identical |
| validation-results.json | `f7b907112af3253f…` | byte-identical |
| xbrl-tag-usage.csv | `79b66f4960df1e05…` | byte-identical |
| Figure 1.png | `1b1f5e88c5fbffdc…` | byte-identical |
| Figure 1.svg | `7aa189a246609514…` | identical after normalising matplotlib clip-path identifiers |
| Figure 2.png | `864e9d25d7d302d9…` | byte-identical |
| Figure 2.svg | `06801c7094e78b08…` | identical after normalising matplotlib clip-path identifiers |
| Figure 3.png | `950d90e3cae8d3ad…` | byte-identical |
| Figure 3.svg | `11d9380d1e194e7d…` | identical after normalising matplotlib clip-path identifiers |
| Figure 4.png | `53273754a775cf96…` | byte-identical |
| Figure 4.svg | `9900d6b414496cec…` | identical after normalising matplotlib clip-path identifiers |

Summary: 49 of 53 files byte-identical; the remaining 4 are SVG figures that match once random identifiers are normalised. No numerical output differed.

After this check the wording of three cells in Table 1 and one table note (Table 7) was edited in `ssi-final-tables.py` and `tables.json` was regenerated from the same outputs. A line-by-line comparison showed that only those four text strings changed; no number changed. The hash shown above for `tables.json` is the run-2 hash before that edit.
