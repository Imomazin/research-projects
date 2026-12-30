# Data and archived runs

Yeh, I-Cheng (2009). *Default of Credit Card Clients* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C55S3H. License: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Download the original Excel file (`default of credit card clients.xls`) from the [UCI dataset page](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients), save it here as `taiwan.xls`. No modification to the input file was made. Check SHA-256:

`30c6be3abd8dcfd3e6096c828bad8c2f011238620f5369220bd60cfc82700933`

The workbook comprises 30,000 observations, 23 features and 6,636 positive outcomes. Code checks the exact workbook hash and dimensions before running. The public source is the authoritative distribution for the workbook. Original historical archived inputs remain with the authors; they are not distributed here. Their checksums are recorded to identify exact provenance for the optional historical cross-over and accounting reruns:
- main_archive.csv: SHA-256 77e4b2729d6331ee3d21e6732def6586a9267627967272737c89fb799a03e126
- matched_archive.csv: SHA-256 30d50ef795be5809049d9985b04048a6712b1960dd7ae9da20e0be9c42c8bc85
- fixed_archive.csv: SHA-256 0e76ad5442fd99e1ab989a1f3fc4c4252c54708f1ce4b4ed84f198ca958d2d16

All newly computed aggregate tables, accountant cross-checks, and historical reconciliation outputs are distributed; the fresh and extended experiments require only the public UCI workbook and source code. Decompress the distributed CSV files using unpack_results.py. No individual-record predictions, target membership lists, model weights, reviewer correspondence or private manuscript drafts are distributed.
