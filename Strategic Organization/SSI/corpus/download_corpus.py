#!/usr/bin/env python3
"""Download every SSI archive and manifest from GitHub; verify SHA-256 on arrival."""
import argparse, hashlib, pathlib, time, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent
p = argparse.ArgumentParser(description=__doc__)
p.add_argument("--ref", default="main", help="GitHub branch or immutable commit")
args = p.parse_args()
base = ("https://raw.githubusercontent.com/Imomazin/research-projects/"
        + urllib.parse.quote(args.ref, safe="") + "/Strategic%20Organization/SSI/corpus/")
for line in (ROOT / "SHA256SUMS.txt").read_text().splitlines():
    expected, filename = line.split("  ", 1)
    target = ROOT / filename
    if target.is_file() and hashlib.sha256(target.read_bytes()).hexdigest() == expected:
        print("Already verified:", filename, flush=True)
        continue
    part = target.with_suffix(target.suffix + ".part")
    for attempt in range(3):
        try:
            h = hashlib.sha256()
            with urllib.request.urlopen(base + urllib.parse.quote(filename), timeout=120) as response, part.open("wb") as out:
                for chunk in iter(lambda: response.read(1024 * 1024), b""):
                    h.update(chunk)
                    out.write(chunk)
            if h.hexdigest() != expected:
                raise ValueError("SHA-256 mismatch")
            part.replace(target)
            print("Downloaded and verified:", filename, flush=True)
            break
        except (OSError, ValueError) as exc:
            if part.exists():
                part.unlink()
            if attempt == 2:
                raise SystemExit(f"Cannot download {filename}: {exc}") from exc
            time.sleep(2 ** attempt)
print("All checksum-listed files verified. Run verify_corpus.py next.")
