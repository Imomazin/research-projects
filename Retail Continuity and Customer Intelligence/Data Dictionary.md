# Aggregate data dictionary

Each CSV is an analysis table. The portable SQL archive uses the same column names. Blank cells indicate unavailable or inapplicable values; they are not zeros. One customer-window is one eligible customer at one landmark. Counts referring to repeat customers in different windows may be repeated opportunities, not distinct customers.

| Field(s) | Interpretation |
|---|---|
| dataset, train_site, test_site | Source archive or transfer direction |
| setup, block, split | Primary 56+21 or six-week 42+21 days; chronological window; training or test designation |
| start, cutoff, end_exclusive | Inclusive start, exclusive baseline boundary and exclusive outcome end |
| customers, n, n_train, n_test | Customer-window counts unless labelled source-level or unique customers in a contrast |
| raw_rows, raw_customers, valid_positive_line_rows, clean_rows, clean_customers | Raw archive audit; UCI positive identified non-cancel lines; customer-day-item distinct records |
| sku, categories, price_buckets, unmatched_sku | Distinct item, purchased category and catalogue price-bucket counts; unmatched items |
| missing_customer_rows, excluded_rows, distinct_raw_event_duplicates | Counts of missing customer ID, excluded lines and exact repeat event keys |
| prevalence, return_share, one_day_share, repeat_share, three_share | Fractions, not percentages; later purchase, one-day, repeat-day and three-day eligibility rates |
| avg_freq, mean_future_days, future_days, avg_skus, mean_future_skus, future_skus | Mean active purchase days, later purchase days, and distinct items |
| sii_band, sii_mean, sii_median, sii_upper_quartile, sii_above_03 | Descriptive reconstructed index distribution |
| sii_return_spearman, sii_future_sku_spearman | Rank correlations with later return and distinct item count |
| algorithm, model, from_model, to_model, population | Estimator, feature set, paired comparison and eligible subgroup |
| auc, ap, brier, logloss, mean_probability | ROC AUC; average precision; mean squared probability error; logarithmic loss; mean probability. See CSV headers for exact metric column names. |
| auc_gain, brier_reduction, logloss_reduction | Expanded minus base AUC; base minus expanded loss. Positive favours expanded model |
| low, high | Approximate paired customer-clustered 95% interval for Brier reduction |
| coverage, selected | Target fraction, actual selected count (rounded up at each landmark) |
| base_returns, cadence_returns, base_precision, cadence_precision, base_recall, cadence_recall | Observed purchasers and predictive selection measures, not treatment responses |
| common_selected, changed_selected, changed_share | Overlap; displaced seats; share of seats displaced |
| base_future_gross, cadence_future_gross, gross, future_gross | GBP gross positive purchase amounts, UCI only; totals for selections or means in frequency segments |
| freq_band, recency_band, cadence_band | Baseline purchase frequency, recency and regularity groups |
| returns, n, future_days | Observed purchasers, eligible count and mean later active days in matched descriptive cells |
| strata, weighted_overlap_n, weighted_return_difference, positive_strata, negative_strata | Strata with at least 30 per regularity group, sum of within-stratum minimum counts, weighted higher-minus-lower observed return fractions, sign counts |
