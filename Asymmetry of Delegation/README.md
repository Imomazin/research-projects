# The asymmetry of delegation to generative AI

Who can let a system act, stop it or decide a challenge to its output? The answer can change even if the system stays online.

## Evidence from public records

Start with [Findings](Findings.md). The [Study Three](Study%20Three) folder contains two US federal inventories in reduced form, a separate commercial reporting schedule, candidate links, sensitivity tests and a purposive comparison of decision rules. [Benchmarks](Benchmarks) preserves the public event timelines and contextual evidence. [Methods](Methods) contains the protocol, sources and executable analysis.

The two annual files contain 1,757 and 3,611 rows. They are repeated administrative snapshots. The 900 commercial rows record reporting categories. These counts cannot be added to estimate independent deployments. The 860 potential links require adjudication. Four are suppressed in the row-level export because of disclosure flags.

The most consequential distinction is between ending a reported use case and ending authority to perform the underlying task. Compare the Department of Homeland Security entries in the [baseline audit](Study%20Three/Baseline%20audit.csv) with rows 128 and 133 in the original commercial workbook.

## Reproduction

Use Python 3 with pandas 2.2.3 and openpyxl 3.1.5. From this directory run `python Methods/Reproduce.py`. To use local copies supply a directory containing Earlier.csv, Inventory.xlsx and Products.xlsx as the first argument. The script checks each source against its Git blob identifier before analysis. Run `python Methods/Verify.py` to check the resulting tables and source keys. The documentary coding and contextual estimates are curated separately.

## Scope

Exploratory research dated 28 December 2026. Published rules describe permitted conduct. Operating records describe reported use. Neither establishes individual trust or causal effects. All coding awaits independent replication. The public archive contains no participant transcripts, respondent data or unpublished manuscript. Public source rights remain with their respective owners.
