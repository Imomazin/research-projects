# Retail continuity and customer intelligence

Reproduction archive for *When Recurrence Is Not Servitisation: Customer Continuity, Cadence and Decision Quality in Digital Retail*.

## Sources and scope

The archive contains original analysis code and aggregate results, not customer-level records. The Synerise dataset is available under CC BY-NC 4.0 from https://recsys.synerise.com/data-set; its price field is a bucket identifier, not an amount. Online Retail II is Daqing Chen (2012), UCI Machine Learning Repository, https://doi.org/10.24432/C5CG6D (CC BY 4.0). We use both sheets, restricting monetary observations to identified positive-quantity and positive-price non-cancellation lines. Quantity times price is gross positive purchasing, not net revenue, profit or incremental marketing value. The source hash and exact input filenames are in outputs/Run Summary.json. No source microdata are redistributed; obtain them directly under their respective terms. No customer IDs appear in the released aggregate results. Do not use the Synerise files or results outside the source licence terms without permission.

## Reproduction

From this directory with Python 3.11+ (the analysis was run using Python 3.12):

```bash
python -m pip install -r Requirements.txt
python "Retrieve Sources.py"
OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 python Analyse.py
python "Build Database.py"
python "Draw Figures.py"
```

The Synerise archive download streams approximately 1.9 GB of compressed data and extracts only the two required parquet files. The UCI workbook is cached locally after reading the original ZIP. The source data should never be committed. Install dependencies before running. The fixed seed, input hashes, windows and observed dependency versions are reported in Run Summary.json. The original split is a descriptive reconstruction, not a pre-registered exact reproduction of every undocumented original processing choice. Primary evaluation uses non-overlapping 56-day baselines and 21-day outcomes with earlier windows for training. The shorter-window check uses 42-day baselines. The models are predictive; screening outcomes are observational.

## Results

- Source Audit, Window Register: source counts, cleaning, chronology and cohort composition.
- Original Split Audit, Original Index Bands: reconstruction of the descriptive continuity index.
- Model Performance, Model Contrasts, Block Performance: predictive discrimination, probability loss, paired customer-clustered Brier intervals, subgroups and temporal subsets.
- Cross Retailer Transfer: bidirectional application without refitting or calibration.
- Screening Policies: supplementary pooled screening (not the primary operational result); Window Screening: separately capacity-constrained future windows; Capacity Summary: pooled counts of the separately screened windows.
- Matched Descriptives, Matched Summary: descriptive overlap-weighted contrasts, not matching on all possible confounders or causal estimates.
- Frequency Segments: baseline purchase frequency and later outcomes; GBP measures only in UCI.
- Research Database.sql: portable SQLite text dump of all empirical CSV tables and the source registry. Run `sqlite3 "Research Database.sqlite" < "Research Database.sql"` or use Build Database.py.

The endpoint is observed purchase within 21 days; absence is not proof of churn. Equal-capacity screening compares observed return among selected customers, not incremental response to any contact or offer. Source-level licence terms remain in effect.
