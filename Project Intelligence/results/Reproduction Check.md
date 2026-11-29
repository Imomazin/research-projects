# Reproduction check

On 29 November 2026 the branch `research/project-intelligence` was cloned fresh into an empty directory and the following were rerun from the committed raw snapshots with the environment in `code/Requirements Lock.txt`: `Build Analysis Tables.py`, the test suite, `Run Prediction Models.py` (D1 and D2 primary), `Run Response Timing.py` and `Run UK Validation.py`.

| Output | Result |
|---|---|
| Features D1.csv, Features D2.csv, Eligibility Flow.csv | Byte-identical (SHA-256) |
| ISR Panel.csv.gz | Identical after decompression (the gzip header carries a timestamp) |
| primary D1: Model Performance, Paired AUROC Differences, Capacity Simulation | Byte-identical |
| primary D2: same three files | Byte-identical after the committed D2 run was regenerated at the protocol's 2,000 bootstrap draws (an earlier run had used 1,000; point estimates were already identical) |
| response timing: Landmark Associations, Response Timing Summary | Byte-identical |
| uk validation: UK Model Performance | Byte-identical |
| Tests | 9 passed |

The acquisition step itself was not repeated: publisher data change over time, so re-acquisition produces a new snapshot that should be compared with the manifests rather than expected to match byte for byte.
