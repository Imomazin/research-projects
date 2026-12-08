# SSI SEC filing corpus (2021–2025)

This archive collection belongs only to the Strategic Organization SSI project. It contains primary DEFM14A filing texts extracted from SEC submissions. The canonical filing universe is 1,264 unique accessions (not unique transactions). It is not a measure of AI adoption.

| Year | Accessions |
|---|---:|
| 2021 | 311 |
| 2022 | 246 |
| 2023 | 215 |
| 2024 | 257 |
| 2025 | 235 |
| Total | 1,264 |

## Offline access and validation

Download all 21 ZIP files, the nine original manifests, archive_inventory.csv, SHA256SUMS.txt and verify_corpus.py in this directory. The three supplementary archives (pilot, stratified and repeat pairs) are required: the 18 numbered corpus ZIPs alone are insufficient. Some accessions occur in more than one archive. Never count archive members as unique filings.

With Git installed and normal GitHub access:
```sh
git clone --depth=1 --filter=blob:none --sparse https://github.com/Imomazin/research-projects.git
cd research-projects
git sparse-checkout set "Strategic Organization/SSI"
cd "Strategic Organization/SSI/corpus"
python3 verify_corpus.py --extract ../verified_text
```

If Git is unavailable, use GitHub's raw download links for every file in this folder. The verifier uses only Python's standard library and requires no SEC connection. Do not proceed if verification fails. The archive inventory and SHA256SUMS.txt give expected file sizes and hashes; the master manifest gives the SHA-256 and length of every extracted filing. The verifier extracts the preferred archive's version to a single accession-named text file for each accession. Original raw SEC submissions are not included; raw_sha256 records the source hash from the recovery process, and is distinct from text_sha256.

## Methodology guardrails

- Reconcile the manifest against the five filing indexes in ../datasets.
- Treat accessions as filing records, not unique deals; resolve counterparties and agreement dates, including joint filings and the short-gap pairs.
- Locate merger-background and alternative-process sections using multiple heading variants, excluding tables of contents.
- Preserve accession, source URL, section and precise evidence locator for every code. No automated keyword counts alone establish AI use, authority or viability.
- Record explicitly reported screening, admission, challenge and reopening events. AI use is unknown unless directly evidenced. Retain coder disagreements and double-code at least 20% independently.
- The historical corpus is suitable for archival evidence about reported choice formation. Do not claim treatment effects of AI, treat filing date as adoption, or invent experiments, participants or findings.
- Keep the separate Strategic Change paper's files and results outside this study. Keep unpublished manuscripts, confidential materials and experimental stimuli in private storage.

The verification.json file records a successful check of the recovered source archives before deposit. It does not certify that the remote deposit is complete. Run the verifier against a fresh download from GitHub before using the data. If any ZIP or manifest is missing, stop and report its filename.

If a full repository clone is impractical, retrieve SHA256SUMS.txt, download_corpus.py and verify_corpus.py from this directory into a fresh local folder and run:
```sh
python3 download_corpus.py
python3 verify_corpus.py --extract verified_text
```
Pin both download and Git access to the verified commit SHA for long-term reproducibility.
