#!/usr/bin/env python3
"""Validate and optionally extract the SSI filing corpus offline (Python 3.9+)."""
import argparse, collections, csv, hashlib, json, pathlib, sys, zipfile

ROOT = pathlib.Path(__file__).resolve().parent
EXPECTED = {"2021": 311, "2022": 246, "2023": 215, "2024": 257, "2025": 235}

def digest_file(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def require(ok, message):
    if not ok:
        raise ValueError(message)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extract", type=pathlib.Path, help="Directory for 1,264 verified accession-named texts")
    args = parser.parse_args()
    inventory = read_csv(ROOT / "archive_inventory.csv")
    master = read_csv(ROOT / "SSI_master_manifest.csv")
    records = {r["accession"]: r for r in master}
    require(len(master) == len(records) == 1264, "Master manifest count or uniqueness failure")
    require(dict(collections.Counter(r["filing_date"][:4] for r in master)) == EXPECTED, "Year count mismatch")
    require(all(r["status"] == "available" for r in master), "Unavailable filing record")
    require(len(inventory) == 21 and len({r["filename"] for r in inventory}) == 21, "Archive inventory incomplete")
    for line in (ROOT / "SHA256SUMS.txt").read_text().splitlines():
        sha, filename = line.split("  ", 1)
        require(pathlib.Path(filename).name == filename, "Unexpected checksum filename")
        f = ROOT / filename
        require(f.is_file(), f"Missing: {filename}")
        require(digest_file(f) == sha, f"File checksum mismatch: {filename}")
    seen = collections.defaultdict(set)
    preferred = {}
    occurrences = 0
    if args.extract:
        args.extract.mkdir(parents=True, exist_ok=True)
    for row in inventory:
        path = ROOT / row["filename"]
        require(path.is_file() and path.stat().st_size == int(row["bytes"]), f"Archive size mismatch: {path.name}")
        require(digest_file(path) == row["sha256"], f"Archive hash mismatch: {path.name}")
        with zipfile.ZipFile(path) as z:
            names = z.namelist()
            require(len(names) == len(set(names)), f"Duplicate ZIP members: {path.name}")
            texts = [n for n in names if n.endswith(".txt")]
            require(len(texts) == int(row["filing_texts"]), f"Archive filing count mismatch: {path.name}")
            for name in names:
                require(pathlib.Path(name).name == name, f"Unsafe member: {name}")
                if name == "manifest.csv":
                    z.read(name)
                    continue
                require(name.endswith(".txt"), f"Unexpected member: {name}")
                accession = pathlib.Path(name).stem
                require(accession in records, f"Unlisted accession: {accession}")
                record = records[accession]
                data = z.read(name)
                require(data and len(data) == int(record["text_bytes"]), f"Text length mismatch: {accession}")
                require(hashlib.sha256(data).hexdigest() == record["text_sha256"], f"Text hash mismatch: {accession}")
                seen[accession].add(path.name)
                occurrences += 1
                if path.name == record["preferred_archive"]:
                    preferred[accession] = path.name
                    if args.extract:
                        (args.extract / name).write_bytes(data)
    require(set(seen) == set(records) == set(preferred), "Missing accession or preferred copy")
    for accession, record in records.items():
        require(record["preferred_archive"] in seen[accession], f"Preferred archive missing: {accession}")
    result = {"archives": len(inventory), "archive_filing_occurrences": occurrences, "unique_filing_texts": len(seen),
              "counts_by_year": EXPECTED, "missing_texts": 0, "extracted_text_sha256_mismatches": 0,
              "raw_source_sha256_reverified": False,
              "note": "Original raw SEC submissions are not included. Their recorded hashes are provenance, not independently reverified here."}
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, zipfile.BadZipFile, KeyError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
