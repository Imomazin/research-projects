# Strategic Superintelligence: replication package

Prepared 7 December 2026 for the manuscript "Strategic Superintelligence: The Conversion of Intelligence into Strategic Commitment and Recalibration" (intended for *Strategic Change*). This directory contains the public replication materials; the full working package, including the blind worksheet, comparison key and literature verification register, is retained by the author.

## Contents

| Folder | Contents |
|---|---|
| 01 Data Sources and Provenance | Pinned source location, SHA-256 hashes and git blob identifiers for every input file, firm identifiers, filing dates, fiscal-year mapping, dataset READMEs and acquisition logs, reuse terms as stated in the repository |
| 02 Data Preparation | Cleaning and transformation record, SEC panel audit, sample reconciliation, XBRL tag usage |
| 03 Analytical Scripts | The six scripts that produced every number, table and empirical figure, `run_all.sh`, `requirements.txt` |
| 04 Disclosure Coding | Original excerpts and original codes (unchanged), context recovery log, deterministic indicators, codebook (version 2), validation script (the blind worksheet and comparison key are retained by the author) |
| 05 Statistical Outputs | All 45 output files at full precision, data dictionary, key variable definitions, evidence-to-claim register |
| 06 Figures and Tables | Figures 1-4 (PNG at 400 dpi and SVG), Tables 1-10 (XLSX and JSON) |
| 07 Literature Verification | Retained by the author; not part of this public replication directory |
| 08 Reproduction Instructions | This README, the reproduction check and the log of the final run |

## Inputs

The scripts read the archived extracts in `https://github.com/Imomazin/research-projects`, folder `Strategy and Leadership/Strategic Superintelligence/datasets`, at commit `08a16c6ffaa2405098d128fe8fc9f04f3833747c`. They are not duplicated here. To obtain them:

```bash
git clone --filter=blob:none --sparse https://github.com/Imomazin/research-projects ssi-data
cd ssi-data
git sparse-checkout set "Strategy and Leadership/Strategic Superintelligence/datasets"
git checkout 08a16c6ffaa2405098d128fe8fc9f04f3833747c
```

Check the files against `01 Data Sources and Provenance/input-file-checksums.csv`. If the repository becomes unavailable, the original providers are listed in `SOURCE DATA AND PROVENANCE.md`; re-downloaded data may differ from the archived extracts and will not reproduce the outputs exactly.

## Environment

Python 3.13.18 with the package versions in `03 Analytical Scripts/requirements.txt`, which were read from the environment that produced the outputs. `pip install -r requirements.txt` installs them. All random procedures use seed 20261207.

## Execution order

```bash
cd "03 Analytical Scripts"
bash run_all.sh "<path>/Strategy and Leadership/Strategic Superintelligence/datasets" ../outputs ../figures
```

| Step | Script | Main outputs |
|---|---|---|
| 1 | ssi-final-analysis.py | SEC panel, disclosure merge, matched-firm comparison, fixed-effects estimates, robustness, Scoreboard quintiles, `headline-results.csv` |
| 2 | ssi-mechanisms.py | CV3 jackknife, dispersion of capital intensity, R&D concentration, frontier series |
| 3 | ssi-revision-analysis.py | Sample reconciliation, filing timing, verified wild-cluster bootstrap, Mundlak decomposition, Scoreboard tests with 1,999 draws |
| 4 | ssi-validation-analysis.py | Dispersion robustness, coefficient scale, minimum detectable effects, publication-aligned timing, further Scoreboard checks |
| 5 | ssi-final-tables.py | `tables.json` (Tables 1-10) |
| 6 | ssi-final-figures.py | Figures 1-4 |

## Reproduction check

All 261 input files in a fresh clone of the pinned commit match the SHA-256 hashes in `input-file-checksums.csv`. The complete pipeline was then run twice from separate copies of the scripts on 7 December 2026. All 45 output files (including `tables.json`) and the four PNG figures were byte-identical between the two runs. The SVG figures differ only in the random identifiers that matplotlib assigns to clipping paths; they are identical once those identifiers are normalised. Details are in `reproduction check.md` and the log of the second run is `final run log.txt`.

## Disclosure coding status

The original four-category codes were assigned by a generative AI system and have not been validated by a human coder. Context recovered from the filings for the excerpts coded as commitments showed that most were risk statements, forward-looking statements or business descriptions. The manuscript therefore reports the coding only as exploratory material in Appendix C. To validate or replace it:

1. Obtain the author-held `05 Human coding worksheet (blind).xlsx` and give it and `04 Codebook (version 2).md` to one or, preferably, two independent coders. Do not give them file 06.
2. Each coder completes a separate copy.
3. Run `python "07 validate_human_coding.py" coder1.xlsx coder2.xlsx --key "06 CONCEALED AI classifications for comparison.xlsx"`.
4. Report human-human agreement separately from human-AI agreement, and category-level precision, recall and F1, especially for commitments.

## Actions that require the author

| Gate | Status | Action required |
|---|---|---|
| Repository deposit | Public replication materials in this directory | Cite this directory at its pinned commit in the data availability statements |
| Human validation of coding | Not done | Complete the worksheet with independent coders and run the validation script |
| Full-text verification | 14 sources Green; 52 Yellow | Obtain full texts for Yellow items through institutional access and confirm or narrow the claims (register lists each) |
| Declarations | Funding and conflicts of interest not stated | Confirm whether any funding or competing interests exist |
| Author verification | Not yet done | Personally check the analyses, theoretical arguments and citations before submission |
