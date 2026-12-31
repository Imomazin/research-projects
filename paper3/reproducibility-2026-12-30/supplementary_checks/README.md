# Supplementary checks

These files support the privacy accounting, the candidate matching and two figures. No model is retrained.

| Folder | Content | Validation |
|---|---|---|
| [accountant](accountant) | Recorded and recomputed epsilon for the 1,800 archived D1 to D3 runs | [Output](accountant/validation_output.txt): largest absolute difference 3.02e-11 |
| [counts](counts) | Candidate counts for the controlled C2 analysis, by seed, outcome and credit-limit segment | [Output](counts/validation_output.txt): all 1,200 rows rebuilt from code and seeds |
| [Detailed results](DETAILED_RESULTS.md) | Full tables for the reconciliation, candidate counts, reference-gap, clipping, factorial and retention analyses | Generated from the released result files |
| [figures](figures) | Summary data, plotting code and images for Figure 3 and the graphical abstract | The script redraws both images from the two tables |

Run from the parent directory after placing the UCI workbook at `inputs/taiwan.xls` as described in [DATA.md](../inputs/DATA.md):

```sh
python supplementary_checks/accountant/validate_accountant.py
python supplementary_checks/counts/reconstruct_counts.py inputs/taiwan.xls
python supplementary_checks/figures/plot_figures.py output_folder
```

The figure script also needs matplotlib (3.11.2 was used), Pillow and an existing output folder. It writes the graphical abstract as a PNG and as `GA.jpg`, the copy for the journal.

The original controlled run did not save its candidate counts. These counts are a reconstruction from its code and seeds. The accountant check verifies arithmetic at the recorded Renyi order. It does not verify the assumptions of a differential privacy guarantee. All tables hold aggregate values by seed or condition. No borrower record, individual membership score or model weight is included.

## Relation to the Zenodo archive

Version 1.0 of this study's materials is archived at https://doi.org/10.5281/zenodo.25813336. The detailed results page, `GA.jpg` and the revised epsilon note on the graphical abstract were added to this repository on 31 December 2026, after that deposit. They are not part of version 1.0. No experimental result changed.
