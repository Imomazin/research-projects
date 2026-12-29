# When Procurement Rankings Reverse

Research data and reproducible public management exercises by Imo Enang. Snapshot of 29 December 2026. Reference preprint https://doi.org/10.20944/preprints202612.3246.v1 . The preprint is a starting design. The new simulations do not reconstruct the original sampling frame.

## Start here

* [Panel.zip](Panel.zip) includes all 631,990 source rows in the selected UK feeds with the fields needed for the decision experiments, the source manifest, executable Python and expected outputs. Extract and run python Reproduce.py. See [Methods](Methods.md).
* [Tables.zip](Tables.zip) is the lightweight offline analysis pack. It carries UK results, code, original tender/award/party CSVs and cross-country tables. To rerun the UK analysis use Panel.zip. To rerun the international context use the archive below.
* [Preprint](Preprint.md) is a plain text rendering of the starting manuscript with tables. [Evidence](Evidence.xlsx) is the earlier international workbook, not the UK update.
* [Screening](Screening.csv), [thresholds](Thresholds.csv), [buyer counts](Screenrecords.csv), [capacity simulation](Boards.csv), [sensitivity](Review.csv), [all budgets](Capacity.csv), [missingness](Bounds.csv) and [conditional shuffles](Shuffle.csv) can be read independently. Tables in both ZIPs have spaces in some names. See [source register](Provenance.csv).
* [Restore.py](Restore.py) reconstructs Procurement Database.zip from the 33 pieces listed in [Manifest](Manifest). Inspect the script and run it in an empty folder or concatenate the parts in manifest order and check SHA-256. The full archive has 4,345,190 process records from 94 annual files, including 18 already used in the UK analysis. Only the Welsh extension is new to those counts. See the [international guide](Guide.md).

## Scope
No claim that public buyers use any particular joining procedure or that these review lists exist. No misconduct is inferred. Counts of buyer-file records are not counts of unique authorities. Distinguish a stable number of selected records from stable membership. Always report the four files excluded from the UK simulation by the minimum group threshold. The 2026 data are incomplete.

## Rights
UK data contain public sector information licensed under the Open Government Licence v3.0 https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/ via the OCP Data Registry, from the Scottish Procurement and Commercial Directorate, Find a Tender, Contracts Finder and Sell2Wales. OpenTender transformations from Government Transparency Institute via OCP Data Registry are shared under CC BY-NC-SA 4.0 https://creativecommons.org/licenses/by-nc-sa/4.0/ . Transformations include field reduction, pseudonymous buyer identifiers, counts and analysis. See both guides for limitations. Original study material remains separate.
