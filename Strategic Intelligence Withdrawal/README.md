# When Assisted Performance Misleads
Replication package for Imo Enang, Lancaster University Management School. Research snapshot 31 December 2026.

This project reconstructs four evidence streams without pooling incomparable observations. The repository contains aggregate outputs, a dated model-notice registry, published strategic configuration summaries and analysis code. Source participant-level records remain upstream; do not copy identifiers, demographic data or student records to this public repository.

## Reproduce

Use Python 3. Install the pinned versions listed in Requirements.txt. Obtain the two exact upstream files in Sources.csv. Verify their Git blob SHA values using git hash-object. Run:

```
python Analyse.py /path/to/final_data.csv /path/to/haiid_dataset.csv
```

The education source is the complete released file with 3,255 paired observations, unlike the manuscript's older 2,848-row restricted regression sample. The advice source is all 35,670 rows; retrieval was by inclusive line ranges with the same source blob ID for each range. For the executed analysis only the eight columns specified in Analyse.py were retained locally, with the same count and outcome fields. The full file or that reduced local input yields the same aggregates. The upstream data licence and usage terms govern any reuse. No original microdata are included.

The numerical provider registry has one row per explicit model identifier with announcement or notice date in the stated period (1 June 2024 through 31 December 2026); includes scheduled future dates; features, endpoints, announcements without fixed retirement dates and ambiguous historic estimates are excluded. OpenAI aliases explicitly listed in the table count separately. Anthropic history lists named versions, not all implied aliases. This is a documentation snapshot, not a historical availability or outage registry. Provider-date groups are proxies for common notices, not verified unique announcement IDs.

The strategic data are numerical facts transcribed from Tables 3 and 4 in Doshi et al. (2025), DOI 10.1002/smj.3677. The 300-evaluation comparisons are descriptive configuration contrasts and not observed provider outages or model-level withdrawal. The publisher's microdata replication ZIP is listed but was not accessible for independent row-level analysis. The analyses do not recreate participant or business-model records.

## Output interpretation

- Education: full paired-score sample, class-grouped bootstrap percentile intervals and leave-one-class/teacher-out predictions in complete-GPA sample. Thresholds are illustrative, not official marks. Conditional mismatch is descriptive and not a causal effect.
- Advice: unconditional outcomes by randomised label in crowdworkers; participant resampling and task/advertised-accuracy standardisation; conditional outcomes descriptive.
- Notice: documented calendar days and scenario shortfalls, no population probability or outage loss inference.
- Strategic: fixed-budget contrasts, factorial marginal contrasts and full-scale descriptive contrasts. No p-values from rounded cell means or invented data.

See Run Summary.json for counts. Seed 20261231; 4,000 percentile-bootstrap draws. No evidence stream validates actual strategy-team capability after an outage. Reproduce each independently.
