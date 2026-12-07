# Strategic Superintelligence: table update (presentation materials)

Prepared 7 December 2026. This folder updates only the presentation of the tables. It does not change any data, analysis script or statistical output.

## Relation to the existing archive

The analytical archive deposited at commit `c26ae3bca0db45dcde5c20f8b949bf12b4597340` (`replication/2026-12-07`) is unchanged and should not be overwritten. Its table script produces an earlier wording of Tables 1, 3, 4, 6, 7, 9 and 10. The files here reproduce the tables exactly as they appear in the final manuscript. Suggested location for deposit: `replication/2026-12-07-table-update/`.

## Files

| File | Content |
|---|---|
| `ssi-final-tables.py` | Updated table-generation script (replaces step 5 of `run_all.sh` for the final manuscript) |
| `tables.json` | Output of the script: Tables 1-10 as used in the final manuscript |
| `Tables 1-10.xlsx` | The same tables as a workbook, one sheet per table |
| `CHECKSUMS.txt` | SHA-256 of the files above |

## What changed

| Table | Change | Statistical values |
|---|---|---|
| 1 | Rebuilt as a comparison with eleven neighbouring constructs; new panel on what SSI does not denote | None in table |
| 2 | Unchanged | Unchanged |
| 3 | Rows added for actors and level, timing, competing predictions; Klingebiel and Adner (2015) described accurately | Unchanged |
| 4 | Rows for the exploratory disclosure excerpts and company announcements removed | Remaining values unchanged |
| 5 | Unchanged | Unchanged |
| 6 | Label "Excluding five hyperscale cloud providers" renamed "Excluding the five cloud and platform firms"; panel heading "Sensitivity" | Unchanged |
| 7 | Same label renamed in Panel C | Unchanged |
| 8 | Unchanged | Unchanged |
| 9 | Nokia row cites Microsoft (2014) for the completed acquisition; Microsoft (2015) cited only for the 2015 restructuring and impairment; Kodak row no longer states an unsourced bankruptcy date | Values from SEC data unchanged |
| 10 | Kellogg et al. (2020) removed from the note | None in table |

## How to reproduce

Run the analysis pipeline as described in the existing archive, then:

```bash
python ssi-final-tables.py "<path to 05 Statistical Outputs or the outputs folder>" tables.json
```

Running the script on the deposited `05 Statistical Outputs` folder of commit c26ae3b reproduces `tables.json` in this folder byte for byte (checked 7 December 2026).
