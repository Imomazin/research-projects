# Decision Stability in Homomorphic Inference

Reproducibility archive for Imo Enang, Florida Atlantic University. This benchmark evaluates decision agreement between clear logistic scores and actual encrypted CKKS scores, threshold review bands, top-k boundary stability, quantisation and packing. It is not a cryptographic security certification or a deployed decision service.

## Data and reproduction

Two public UCI archives (Adult and Bank Marketing) contain 90,030 records. Sources.csv records their licences, links and SHA-256 values; the raw archives are not redistributed. Model training and calibration are separate from the held-out tests. Adult uses its official test split; Bank uses chronological source order. Bank excludes call duration. No raw personal records, trained coefficients, keys or individual predictions are published here.

Python 3.12 was used with the versions in Requirements.txt. On a compatible platform install dependencies, then run:

    python "Retrieve Sources.py"
    python "Analyse.py"
    python "Draw Figures.py"
    python "Build Database.py"

Fresh CKKS keys and encryption randomness mean low-order digits and timing can change. The reference run is preserved in outputs, not regenerated on the repository. The source-retrieval script rejects mismatched archive hashes. Do not overwrite reference outputs without preserving them first. The SQLite database can be generated locally; the downloadable data archive includes a populated binary. Original CSVs are authoritative. The SQL dump can reconstruct the database; indexes and views are created by Build Database.py. References.tsv contains the cited bibliographic register.

## Interpretation

The guard radius is 1.25 times the largest absolute calibration logit error plus 1e-9. It is an empirical envelope and does not guarantee future error bounds. The quantisation bound concerns direct deterministic rounding and is not a bound on CKKS approximation error. The measured client/server separation uses serialized contexts and ciphertexts inside one process; timing excludes a live network, key distribution, training and setup. The server holds plaintext model weights; only the client holds the secret key. No malicious-server integrity, output privacy or fairness claim is made. The parameter choices are experimental, not recommended production security levels.

See Data Dictionary.md for every table and interpretation. The results describe the supplied public data and software configuration only.
