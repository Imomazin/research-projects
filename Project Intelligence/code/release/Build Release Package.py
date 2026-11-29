"""Builds the distributable reproducibility package for a tagged release.

The repository keeps the raw snapshots exactly as downloaded. The package differs from the
repository in four ways:
1. compiled Python caches and test caches are left out;
2. the Projects API "all fields" snapshot drops the task team leader name and staff identifier;
3. WDS document metadata drops the author fields and ISR and Project Paper excerpts replace
   the names that follow staff role labels (Task Team Leader, Country Director and similar)
   with [redacted]; the parsed ratings and the full-text SHA-256 of each original are kept;
4. the UK GMPP attachment files are left out because they name Senior Responsible Owners;
   the attachment index (publisher URLs and hashes) and the harmonised panel without names
   are included.

Run: python "code/release/Build Release Package.py" <tag>
Output: <PI_RELEASE_DIR>/<package name>.zip (default: a release-build folder beside the repository) with a SHA-256 manifest of every file.
"""
import gzip
import hashlib
import os
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

P = Path(__file__).resolve().parents[2]
TAG = sys.argv[1] if len(sys.argv) > 1 else "untagged"
NAME = "Project Intelligence Reproducibility Package"
OUT = Path(os.environ.get("PI_RELEASE_DIR", str(P.parent.parent / "release-build")))  # outside the repository
STAGE = OUT / NAME
SKIP_DIRS = {"__pycache__", ".pytest_cache"}
SKIP_PATHS = {Path("datasets/raw/UK Major Projects/files")}
PERSON_KEYS = {"teamleadname", "teamleaderupi", "author", "authors", "authr"}

ROLE = (r"(?:Acting\s+)?(?:Co-)?(?:Task Team Leader\s*\(s\)|Task Team Leaders?|Team Leader\s*\(s\)|Team Leaders?|"
        r"Project Team Leader|Task Manager|TTL|Country Directors?|Country Managers?|Regional Vice President|Vice President|"
        r"Sector Manager\s*/\s*Director|Sector DirectorManager|Sector ManagerDirector|Sector Managers?|Sector Directors?|"
        r"Practice Manager\s*/\s*Manager|Practice Managers?|Global Practice Senior Director|Senior Global Practice Director|"
        r"Practice Directors?|Program(?:me)? Managers?|Global Directors?|Regional Directors?|Operations Managers?|Unit Managers?|"
        r"Program Leaders?|Programme Leaders?|Division Directors?|Regional Practice Directors?|Practice Leaders?|Global Practice Directors?)")
ROLE_RE = re.compile(ROLE)
STOP_RE = re.compile(r"\s{3,}(?=[A-Z][A-Za-z /&()-]{1,40}:)|\s{3,}(?=" + ROLE + r")|(?=" + ROLE + r")")


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def strip_keys(o):
    if isinstance(o, dict):
        return {k: strip_keys(v) for k, v in o.items() if k not in PERSON_KEYS}
    if isinstance(o, list):
        return [strip_keys(v) for v in o]
    return o


FIELD_RE = re.compile(r"\d{2,}|\d/|:|\b(Date|Project|Country|Countries|Region|Sector|Board|Approval|Closing|Original|Financing|Beneficiary|"
                      r"Instrument|Lending|Report|ISR|Implementing|Agency|Status|Investment|Loan|Credit|Grant|Restructuring|"
                      r"Paper|Additional|Basic|Information|Results|Objective|Rating|Risk|Overall|Progress)\b")


def redact_text(text):
    """Replace the names that follow staff role labels. Handles names on the same line as the label,
    on the next line and in column layouts where a stack of labels is followed by a stack of names.
    Returns (text, labels found)."""
    lines = re.split(r"(\r?\n)", text)
    found = 0
    pending, blanks, col = False, 0, None
    for i in range(0, len(lines), 2):
        line = lines[i]
        stripped = line.strip()
        if pending and stripped == ":":
            continue
        is_label_line = bool(ROLE_RE.match(stripped))
        if pending and col is not None and stripped and not is_label_line:
            cut = col
            gap = line.rfind("  ", 0, col + 1)
            if gap != -1 and line[gap:col].strip() == "":
                cut = gap
            elif gap != -1:
                cut = gap + 2
            if len(line) > cut and line[cut:].strip():
                lines[i] = line[:cut] + "  [redacted]"
            elif not FIELD_RE.search(stripped):
                lines[i] = line[:len(line) - len(line.lstrip())] + "[redacted]"
            pending, col = False, None
            continue
        if pending and not is_label_line:
            if not stripped:
                blanks += 1
                if blanks > 2:
                    pending = False
                continue
            if FIELD_RE.search(stripped):
                pending = False
            else:
                lead = len(line) - len(line.lstrip())
                lines[i] = line[:lead] + "[redacted]"
                blanks = -99  # keep redacting consecutive name lines until a blank or field line
                continue
        if pending and blanks < 0 and not stripped:
            pending = False
        out, pos = [], 0
        label_only, label_col = False, None
        for m in ROLE_RE.finditer(line):
            if m.start() < pos:
                continue
            found += 1
            out.append(line[pos:m.end()])
            rest_start = m.end()
            colon = re.match(r"\s*:?\s*", line[rest_start:])
            out.append(colon.group(0))
            body_start = rest_start + colon.end()
            stop = STOP_RE.search(line, body_start)
            body_end = stop.start() if stop and stop.start() > body_start else len(line)
            if stop and stop.start() == body_start:
                body_end = body_start
            if line[body_start:body_end].strip():
                out.append("[redacted]")
                trail = line[body_start:body_end]
                out.append(" " * (len(trail) - len(trail.rstrip())))
            elif body_end == len(line):
                label_only = True
                label_col = m.start() if line[:m.start()].strip() and re.search(r"\S\s{3,}\S", line[:m.end()]) else None
            pos = body_end
        out.append(line[pos:])
        lines[i] = "".join(out)
        if label_only:
            pending, blanks, col = True, 0, label_col
        elif stripped and not is_label_line:
            pending = False
    return "".join(lines), found


def copy_tree():
    if OUT.exists():
        shutil.rmtree(OUT)
    for src in P.rglob("*"):
        rel = src.relative_to(P)
        if any(part in SKIP_DIRS for part in rel.parts) or src.suffix == ".pyc":
            continue
        if any(rel == s or s in rel.parents for s in SKIP_PATHS):
            continue
        if rel.parts and rel.parts[0] in {"release", "release-build"}:
            continue
        dst = STAGE / rel
        if src.is_dir():
            dst.mkdir(parents=True, exist_ok=True)
        else:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)


def redact_jsonl(rel, field_fn):
    src, dst = P / rel, STAGE / rel
    n = 0
    with gzip.open(src, "rt", encoding="utf-8") as fi, gzip.open(dst, "wt", encoding="utf-8") as fo:
        for line in fi:
            r = json.loads(line)
            r, k = field_fn(r)
            n += k
            fo.write(json.dumps(r, ensure_ascii=False) + "\n")
    return n


def strip_raw(r):
    raw = r.get("raw")
    obj = json.loads(raw) if isinstance(raw, str) else raw
    clean = strip_keys(obj)
    changed = int(clean != obj)
    if changed:
        r["raw"] = json.dumps(clean, ensure_ascii=False) if isinstance(raw, str) else clean
        r["sha256_note"] = "sha256 refers to the publisher response before person fields were removed"
    return r, changed


def _countries():
    f = P / "datasets/raw/World Bank Country Codes/Countries.jsonl.gz"
    names = set()
    if f.exists():
        with gzip.open(f, "rt", encoding="utf-8") as h:
            for line in h:
                names.add(json.loads(line)["name"].strip().lower())
    return names | {"west bank and gaza", "kyrgyz republic", "turkey", "world", "africa", "central african re"}


COUNTRIES = _countries()
NAME_RE = re.compile(r"[A-Z][a-z]+\.?(?:[ -][A-Z][a-zA-Z'.-]+){1,3}")


def second_pass(e):
    """Catch names left after a role label in irregular layouts: a capitalised two to four word
    token that is not a country, a field label or another role label."""
    out, pos = [], 0
    for m in ROLE_RE.finditer(e):
        if m.start() < pos:
            continue
        g = re.match(r"[\s:]*", e[m.end():])
        start = m.end() + g.end()
        seg = re.match(r"[^\r\n]{0,60}", e[start:]).group(0)
        token = seg.split("  ")[0].strip().rstrip(",")
        tok_name = re.match(NAME_RE, token)
        if (tok_name and tok_name.group(0) == token.split(",")[0].strip() and token.lower() not in COUNTRIES
                and not FIELD_RE.search(token) and not ROLE_RE.match(token) and not token.startswith("[redacted]")):
            end = start + len(seg.split("  ")[0].rstrip())
            out.append(e[pos:start]); out.append("[redacted]"); pos = end
    out.append(e[pos:])
    return "".join(out)


def redact_excerpt(r):
    r["excerpt"], k = redact_text(r.get("excerpt") or "")
    r["excerpt"] = second_pass(r["excerpt"])
    r["excerpt_note"] = "staff names after role labels replaced with [redacted]; text_sha256 refers to the full original document"
    return r, k


def main():
    copy_tree()
    log = {"tag": TAG, "redactions": {}}
    for rel in ["datasets/raw/World Bank Projects/All fields/Projects API pages all fields.jsonl.gz",
                "datasets/raw/World Bank Projects/Projects API pages.jsonl.gz"] + \
               [str(p.relative_to(P)) for p in (P / "datasets/raw/World Bank Documents Metadata").glob("*.jsonl.gz")]:
        log["redactions"][rel] = {"pages_changed": redact_jsonl(rel, strip_raw)}
    for p in sorted((P / "datasets/raw/World Bank Document Text").rglob("Excerpts*.jsonl.gz")):
        rel = str(p.relative_to(P))
        log["redactions"][rel] = {"role_labels_redacted": redact_jsonl(rel, redact_excerpt)}
    # residual check: role labels followed by text that is not [redacted], a label or blank
    residual, checked = 0, 0
    for p in sorted((STAGE / "datasets/raw/World Bank Document Text").rglob("Excerpts*.jsonl.gz")):
        with gzip.open(p, "rt", encoding="utf-8") as f:
            for line in f:
                e = json.loads(line)["excerpt"]
                for m in ROLE_RE.finditer(e):
                    checked += 1
                    nxt = re.match(r"[\s:]*([^\r\n]{0,45})", e[m.end():]).group(1)
                    w = nxt.split("  ")[0].strip()
                    if (nxt and not nxt.startswith("[redacted]") and not ROLE_RE.match(nxt) and re.match(r"[A-Z][a-z]+\.?\s+[A-Z]", nxt)
                            and w.lower() not in COUNTRIES and not FIELD_RE.search(w)):
                        residual += 1
    log["residual_check"] = {"role_labels_checked": checked, "followed_by_capitalised_name_pattern": residual,
                            "note": "excludes country names and field labels; flagged cases should be reviewed by hand"}
    (STAGE / "release").mkdir(exist_ok=True)
    (STAGE / "release" / "Redaction Log.json").write_text(json.dumps(log, indent=1), encoding="utf-8")
    manifest = []
    for f in sorted(STAGE.rglob("*")):
        if f.is_file():
            manifest.append({"path": str(f.relative_to(STAGE)), "bytes": f.stat().st_size, "sha256": sha(f)})
    (STAGE / "release" / "Package Manifest.json").write_text(json.dumps({"tag": TAG, "files": manifest}, indent=1), encoding="utf-8")
    zpath = OUT / f"{NAME}.zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for f in sorted(STAGE.rglob("*")):
            if f.is_file():
                z.write(f, Path(NAME) / f.relative_to(STAGE))
    print(json.dumps(log["residual_check"]), len(manifest), "files", zpath, zpath.stat().st_size, sha(zpath))


if __name__ == "__main__":
    main()
