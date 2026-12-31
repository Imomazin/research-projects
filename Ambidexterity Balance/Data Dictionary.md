# Data dictionary

Each output table is aggregate. The unit of analysis is a respondent, not an independently identified organisation. Scores range from 0 to 1 after original scale conversion. The manager survey original item responses use seven categories; the external responses use five categories.

## Manager survey

- Exploration: mean Q9_1 through Q9_5 (strategic search and novel products, markets or technologies).
- Exploitation: mean Q10_1 through Q10_4 (quality, flexibility, cost and yield).
- Radical: mean Q14_1 and Q14_2; Incremental: mean Q15_1 and Q15_2. Joint innovation is their equal mean; these are descriptive indices, not validated latent factors.
- Speed: mean Q16_1 to Q16_4.
- Competence exploration and exploitation: Q17_1 to Q17_5 and Q18_1 to Q18_5 respectively; alternate operationalisation.
- Capability: arithmetic mean of four domain averages: sensing (Q19_1 to Q19_3), learning (Q20_1 to Q20_5), integrating (Q21_1 to Q21_5), coordinating (Q22_1, Q22_2, Q22_3, Q22_4, Q22_6). Identically worded new-product implementation items Q19_4 and Q22_5 excluded; sensitivity restores Q19_4 once. This is a routines index, not a measured analytics capability.
- Screening: include completed Status=0 non-preview records. Location sensitivity excludes largest coded category without inferring identities or countries.

## External dataset

- Exploratory innovation: Y1.1 through Y1.4. Exploitative innovation: Y1.6 through Y1.9. Generic innovation item Y1.5 excluded from primary specification.
- Capability: mean X1 through X19 (absorptive capacity).
- Competitive advantage: mean Y2.18, Y2.20, Y2.21, Y2.24, Y2.25, Y2.26 and Y2.28, selected from reported loadings; broad sensitivity uses all 32 Y2 items. Outcomes are self-rated, not objective financial performance.
- All 530 respondents retained; sensitivity removes one exact response pattern. The original study reports 64 institutions but the public CSV has no institution keys.

## Output tables

Data Audit: counts and input SHA-256. Measurement and Item Summary: alpha and descriptive moments. Correlations: construct pairwise Pearson correlations. HTMT: absolute correlation-ratio estimate and percentile respondent bootstrap interval. Scale Alternatives: HTMT and index correlations for three operationalisations. Measurement Models: approximate continuous covariance CFA of exploration and exploitation, one and correlated two factors, with convergence, fit and factor correlation; AIC relative to saturated covariance model.

Model Coefficients and Model Fit: OLS, HC3 standard errors and pointwise t intervals, fits and design condition number. Intercept is centred; L=(E+X)/2-0.5, D=(E-X)/2, L2=L squared, LD=L times D, D2=D squared, C=capability-0.5. Model Fit reports in-sample R-squared, adjusted R-squared and RMSE. Surface Contrasts: at each sample median L, difference for +0.10 level at D=0, balanced relative to D=+0.10 or -0.10, balanced relative to their mean and exploration relative to exploitation tilt; capability held fixed. CI is pointwise HC3. Predictive Validation: ten repetitions of shuffled five-fold cross-validation, seeds 100 to 109, mean out-of-fold RMSE, its repetition SD, MAE and R-squared. Support: local counts within L +/-0.10 and D +/-0.05. Surface Grid: fitted predictions at median capability, supported cells only (local count at least ten). Sensitivity: same five contrasts under alternative measures and sample selections, each at its own median level.
