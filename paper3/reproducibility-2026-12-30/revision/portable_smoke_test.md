# Portability regression check

Date: 30 December 2026.

A clean working copy of this evidence directory was prepared with the public UCI benchmark workbook (see inputs/DATA.md) and the included publication-facing controlled implementation. No historical private archive CSV files were present. The command:

```sh
python revision/run.py fresh --workers 2 --seeds 2
```

completed successfully for seeds 200001 and 200002, conditions C1 and C2, both original-like and fixed-public designs, and all four modes. The resulting tables were compared against the corresponding rows of the preserved public full-run CSVs.

| Table | Rows compared | Result |
|---|---:|---|
| Utility | 32 | All fields match (numeric tolerance 1e-11 relative and absolute) |
| Attacks | 496 | All fields match (same tolerance) |
| Matching counts | 240 | All fields match (same tolerance) |

Non-numeric fields matched exactly, and output schemas and row counts agreed. This smoke test establishes parity for these two seeds, not a complete independent rerun of every published extension. The test was performed on a separate working copy; the released aggregate outputs were not overwritten. No historical archives or newly generated per-record score caches are distributed.
