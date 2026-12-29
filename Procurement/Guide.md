# When Procurement Rankings Reverse
Research database | 29 December 2026 | Exploratory release

## Which question does a row answer?

The main outcome is the fraction of processes whose reported procurement method is open among records coded open, limited, selective or direct. It does not measure actual competition, legality, AI adoption or purchasing success. Unknown methods stay in the files. The original study uses its own denominator. The supplementary prefix screen treats missing codes as non-open only for comparison with that original convention.

Each Parquet row is one compiled release within a publication and file year. Join key within this archive is source + year + ocid. Counts of releases, distinct OCIDs, tenders, contracts and real purchases are different quantities. Files can overlap and different OCIDs can represent related procurement. Never add the TED aggregate to the national files as independent observations. UK systems also overlap. Identifiers.csv accounts for exact reuse in lexicographic file order. Dates are source partitions, not necessarily the tender announcement year. Source coverage and publication conventions can change. The 2026 snapshots are incomplete. Comparisons describe recorded data only.

## How to use the database

Use DuckDB SQL from the unpacked root, for example:

    SELECT source, year, count(*) AS n,
      avg((method='open')::INTEGER) AS process_share,
      sum(weight*(method='open')::INTEGER)/sum(weight) AS joined_share
    FROM read_parquet('Panel/*.parquet')
    WHERE method IN ('open','limited','selective','direct')
    GROUP BY source, year ORDER BY source, year;

Or read individual partitions with pandas.read_parquet. Each name starts with the OCP registry publication number followed by the release file year. See Tables/Sources.csv for exact links, SHA-256 hashes of the downloaded compressed files, attribution and licensing. Data are compiled states. Revisions can replace archived URLs. The archive preserves analytical fields, not all original text. No supplier contact details have been copied.

## Field definitions

source and year identify the partition. ocid is the published process identifier. buyer is the first 20 hex characters of SHA-256 of the buyer ID, only comparable within a source and year. buyerPrefix is the two letters before _body_ where available. It is neither geographic verification nor a general buyer typology. method, category, currency, estimate and bids come from the tender fields procurementMethod, mainProcurementCategory, value.currency, value.amount and numberOfTenderers. No currency conversion. Missing values stay null. Awards, parties and lots count array entries, regardless of status. weight is max(awards,1) times max(parties,1). Award status.parquet records active and unsuccessful counts for source 41 in 2026 by OCID. Only the active sensitivity exercises change award counts.

strict searches the tender title plus description for six English phrases with word boundaries. textPresent flags any nonblank text. Multilingual recall is unknown. The model does not infer AI use. See Extract.py for the literal expression. Original flags, role rows and award rows are in the separate input CSVs. The incomplete original selection history makes a failed OCID match inconclusive. Do not describe this as a resampling of the original frame.

suppliers counts distinct non-null IDs of parties carrying the supplier role. candidates is awards times suppliers. supported counts distinct referenced supplier IDs per award that match this set. complete requires at least one award and supplier, unique non-null supplier IDs among the selected entries and at least one supplier reference per award with no unmatched or repeated references. This tests the internal evidence for links, not whether every real supplier is disclosed. A candidate without a direct reference is unsupported in these data. It is not evidence of wrongdoing. The multiple filter requires more than one award and supplier. Unsupported shares weight pairs, whereas affected processes count parents. A single multi-supplier award can be legitimate.

## Interpretation and checks

The counts include real process records. Joined rows are hypothetical multiplicities calculated without creating those rows. A product join is appropriate only if the intended unit really is an award by process-party combination. Neither every data user nor every publisher performs this join. Treat it as a controlled stress test.

For indicator x, process mean m and left-join counts A and P, the shift equals sum[(x-m)AP]/sum[AP]. Because AP = 1 + (A-1) + (P-1) + (A-1)(P-1), the three percentage-point components in Interaction sum exactly to the shift. Both opposite requires both single joins to move opposite the product join. Restored uses inverse multiplicity per expanded row, evaluated algebraically. This identity cannot restore dropped parents or correct wrong labels. Drop largest and Drop five remove the most heavily weighted processes with stable source-order ties. Processes also reports cap ten and a five-row deletion with arbitrary boundary ties. Effective N is squared total weight over sum of squared weights, a concentration diagnostic, not degrees of freedom.

Pairs compares national OpenTender partitions with at least 1,000 known records and 80% method coverage within a year. First minus second gives percentage point gaps. Thresholds are exploratory. Buyers compares hashed IDs within files with 30 and 100 known processes, excluding pairs tied on either definition. Buyer detail gives the 30 threshold records. Its sign switches flag compares the joined-minus-process difference before and after removing one process from BOTH calculations. Trends compares adjacent file years within a series. These comparisons share underlying units. No independent-sample significance tests are implied. Report both directions and sensitivity to exclusions. Confirm on a new frozen vintage before claiming external validity.

## Reconstruction

Use Python 3.11 or newer with pandas, pyarrow, numpy, scipy and optionally orjson. From the unpacked root run python Analyse.py and python Within.py. They use the supplied Parquet partitions, raw metadata JSON, map and original CSVs. For the additional test run python Stress.py using the archived award-status file. Run python Compare.py last to regenerate sensitivity tables and run checks. To regenerate the underlying partitions from publisher data use python Restore.py in a fresh copy and python Extract.py after downloading. Verify hashes before replacing any cached inputs. Logs of HTTP 404s are recorded in Unavailable.csv. Those four country-years are not zero activity.

## Attribution

OpenTender data from Government Transparency Institute via Open Contracting Partnership Data Registry, adapted into counts, field selections, pseudonymous keys and derived measures under CC BY-NC-SA 4.0 https://creativecommons.org/licenses/by-nc-sa/4.0/ . UK extracts contain public sector information licensed under the Open Government Licence v3.0 https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/ . UK sources are Scottish Procurement and Commercial Directorate, Find a Tender and Contracts Finder. See the full source register. The author's original files remain separate from these licences.
