# Data inventory and licences

Every file under `datasets/` belongs to one of four categories. The release package follows the same categories and records a SHA-256 hash for every file in `release/Package Manifest.json`.

## Categories

| Category | What it holds | Where | Redistributed |
|---|---|---|---|
| Source snapshots | Publisher responses stored as downloaded, with retrieval time and SHA-256 per page or file | `raw/World Bank Projects`, `raw/IEG Project Ratings`, `raw/Worldwide Governance Indicators`, `raw/World Bank Documents Metadata`, `raw/World Bank Country Codes`, `raw/UK Major Projects` | Yes, except the UK attachment files and the person fields listed below |
| Extracted excerpts | Rating-relevant windows of ISR and Project Paper text with parsed ratings, the document URL and the SHA-256 of the full original text | `raw/World Bank Document Text/Full`, `Pilot`, `Validation` | Yes, with staff names redacted in the package |
| Aggregated loan and contract records | Project by statement-date totals computed during acquisition from the IBRD and IDA statement files and project-year contract totals, each with the hash of the raw download | `raw/World Bank Loan Finance`, `raw/World Bank Contract Awards` | Yes |
| Complete original publisher data | Full ISR, Project Paper and ICR Review documents; full IBRD (DS00975), IDA (DS00976) and contract award (DS00005) files; UK GMPP attachments | Not stored, except UK attachments in the repository | No. Re-downloaded by `code/acquisition/Acquire *.py`; URLs and hashes are in each manifest |

Derived tables in `interim/` and `processed/` are built by `code/pipeline/Build Analysis Tables.py`, `Build As Of Features.py` and `Run Strict UK Validation.py`. `processed/UK Harmonised Panel.csv` holds the linked UK project-release panel keyed by a normalised project name with no person fields.

## Personal information

Three sources contain names of individuals as published. The Projects API "all fields" snapshot has the task team leader name and staff identifier (`teamleadname`, `teamleaderupi`). WDS document metadata has author fields. ISR and Project Paper excerpts carry the names of task team leaders, country directors and other managers in their headers. UK GMPP files name Senior Responsible Owners. None of these fields is used in any analysis.

The repository keeps the snapshots unchanged so that hashes match the publisher responses and commit history is preserved. The release package removes the person fields from the Projects API and WDS snapshots, replaces names that follow staff role labels in the excerpts with `[redacted]` and omits the UK attachment files. `release/Redaction Log.json` in the package records the counts and a residual check.

## Licences

Statements below were read from publisher pages. Where a page could not be read during this work the entry says so and the authors should confirm it before publication.

| Source | Licence | Verification |
|---|---|---|
| World Bank Projects and Operations (WB01) | CC BY 4.0 by default under the World Bank Terms of Use for Datasets | Default licence confirmed from the Terms of Use; the dataset page label could not be read (HTTP 429). Author confirmation needed |
| IEG Project Performance Ratings, FinancesOne DS00053 (WB02) | CC BY 4.0 | Read from the FinancesOne dataset page on 29 November 2026 |
| IBRD Statement of Loans and Guarantees, DS00975 (WB05) | CC BY 4.0 | Read from the FinancesOne dataset page on 29 November 2026 |
| IDA Statement of Credits, Grants and Guarantees, DS00976 (WB09) | CC BY 4.0 | Read from the FinancesOne dataset page on 29 November 2026 |
| Contract Awards in Investment Project Financing, DS00005 (WB06) | CC BY 4.0 | Read from the FinancesOne dataset page on 29 November 2026 |
| Worldwide Governance Indicators (WB07) | CC BY 4.0 by default under the World Bank Terms of Use for Datasets | Dataset page label could not be read (HTTP 429). Author confirmation needed |
| World Bank country metadata API | CC BY 4.0 by default under the World Bank Terms of Use for Datasets | Not separately checked |
| ISR, Project Paper and ICR Review documents (WB03, WB04) | Set per document; many World Bank documents state CC BY 3.0 IGO | No site-wide statement was found. Only excerpts, parsed ratings and hashes are redistributed. Author confirmation needed |
| UK Government Major Projects Portfolio (UK01) | Open Government Licence v3.0 | Read from the GOV.UK collection page on 29 November 2026 |

Evidence: `datasets/raw/Literature Verification/Attention View And Licence Checks.json` and `Dataset Licence Statements.json`.

Attribution for World Bank datasets follows the World Bank Terms of Use for Datasets: "The World Bank: Dataset name: Data source (if known)". Martin, Leguia and Han (2026) was read for comparison only and nothing from it is stored here.
