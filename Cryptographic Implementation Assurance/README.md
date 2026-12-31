# Cryptographic Implementation Assurance

Replication package for a study of operation-bound compositional assurance during legacy cryptographic migration.

## Evidence freeze

31 December 2026 UTC. Publication window: 1 January 2010 through the retrieval time on 31 December 2026. The final day is partial. Four NVD CVE API searches (ElGamal, exact El Gamal, OpenPGP and Diffie-Hellman) yielded 151 query hits and 145 unique CVE identifiers. Fourteen were outside the window. One prespecified adjacent ECC comparator was retrieved separately, giving 132 included unique records. Priority for disjoint reporting cohorts is ElGamal, OpenPGP, Diffie-Hellman, then comparator. The query names are not exhaustive vulnerability classifications; search membership and manually coded direct mechanisms are kept separate.

All 132 included records have FIRST EPSS scores dated 30 December 2026. KEV membership uses the official CISA GitHub mirror snapshot, released 30 December 2026 (catalogue 2026.12.30; 1,882 entries); none of the selected IDs appears. Absence from KEV is not evidence of no exploitation. CVSS version 3.1 is preferred to 3.0; within a version, prefer NVD then a primary provider. No mixing CVSS v2/v4, no imputation. CVE publication date and identifier year are separated. CWE source assignments are a many-to-many table rather than counts of unique vulnerabilities.

The nine direct ElGamal reports are coded descriptively; three related cross-configuration CVEs stem from a common research cluster. CVE-2018-6829 is disputed as a library flaw by Red Hat. CVE-2026-145535 was published by its CNA Ribose but NVD awaits analysis; a GitHub advisory lookup failed, as recorded in the acquisition exceptions. The contextual and ECC comparison cohorts must not be counted as ElGamal vulnerabilities. The earlier IEEE DataPort dataset (DOI 10.21227/th01-4t03) is acknowledged as historical provenance; the new sample was reconstructed independently from the public sources, not from unverified legacy aggregates.

## Files

- **Sources:** exact JSON API-response archive, source URLs and SHA-256 hashes, exceptions and bibliographic metadata. Source record names retain external CVE identifiers.
- **Data:** unique CVE table; overlapping query-hit table; exclusion log; source-specific CWE assignments; direct mechanism coding; hand-labelled normative scenario fixtures.
- **Experiments:** local Libgcrypt primitive round trips, an independent Libgcrypt/Python-OpenSSL X25519 positive-control exchange, and a three-valued operation-bound assurance prototype. No private keys, secrets or ciphertexts are retained. These are isolated synthetic fixtures, not live attacks or deployed-system trials.
- **Results:** complete per-trial records, all 36 labelled contract decisions, 81 abstract truth-table states, summary tables and figures.
- **Refresh Sources** repeats the original GET requests into a new directory; the original bytes remain unchanged. Current API records can differ from the freeze.

## Reproduce frozen evidence and analysis

From this directory, using Python 3:

```sh
python "Assemble Evidence.py"
python "Experiments/Assurance Contracts.py"
python "Summarise Results.py"
python "Validate Construct.py"
python "Generate Figures.py"
```

The first command reconstructs the source-linked data tables directly from the frozen archive and verifies every source checksum. The results scripts reproduce summary statistics from the saved raw observations. Figure regeneration uses Matplotlib.

To rerun the locally isolated experiments, use a separately downloaded copy or write new result paths. Install Python cryptography and a compatible Libgcrypt system library (versions for the frozen run in the environment manifest and row logs). These probes intentionally exercise only harmless synthetic values. Reruns generate new random ephemeral keys and will have different timing measurements.

```sh
python "Experiments/Native Probe.py" --keys 5 --messages 20 --bits 2048 3072 --output /tmp/native-observations.csv
python "Experiments/Curve Probe.py" --valid 100 --invalid-per-length 10 --output /tmp/curve-observations.csv
```

The full ElGamal experiment is a **raw MPI primitive** positive control: it is not permission to produce new ElGamal OpenPGP keys or messages. RFC 9580 forbids these new operations. The X25519 experiment compares two independent primitive implementations, not an end-to-end OpenPGP encryption session. The Libgcrypt malformed-length check belongs to the local wrapper; it is not attributed to the native fixed-buffer API. GnuPG end-to-end experiments could not run in the execution environment because gpg-agent could not create its local socket.

The policy prototype only covers two specified profile/operation families and routes unknown scope to review. A local rule requires a warning for legacy decryption, whereas RFC 9580 recommends the warning. The evidence-binding selector is meaningful only with a trusted acquisition layer; a public digest alone does not authenticate an issuer. Scenario fixtures and the abstract truth table establish conformance to the specified model, not a population-level prevention rate. No claim of resistance to side channels, memory compromise, active attacks, malicious producers or post-quantum attacks follows from these tests.

## Source attribution

NVD: https://nvd.nist.gov/developers/vulnerabilities  
CVE Program: https://www.cve.org/  
CISA KEV: https://github.com/cisagov/kev-data  
FIRST EPSS: https://www.first.org/epss/  
RFC 9580: https://www.rfc-editor.org/rfc/rfc9580.html  
RFC 7748: https://www.rfc-editor.org/rfc/rfc7748.html  
IEEE DataPort historical record: https://doi.org/10.21227/th01-4t03  
Crossref and DataCite: bibliographic metadata responses listed in the source manifest.

External data retain their respective source attribution and terms. The archived data are publicly sourced records; the original API URLs and exact bytes provide provenance.
