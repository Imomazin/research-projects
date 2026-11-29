"""Shared helpers for Project Intelligence acquisition: polite HTTP with retry,
hashing and per-source manifests. Standard library only."""
import datetime as dt, gzip, hashlib, json, time
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError

PROJECT = Path(__file__).resolve().parents[2]
RAW = PROJECT / "datasets" / "raw"
UA = {"User-Agent": "ProjectIntelligenceResearch/1.0 (academic secondary-data study; github.com/Imomazin/research-projects)"}

def now():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")

def get(url, tries=6, timeout=120, pause=0.0):
    last = None
    for i in range(tries):
        try:
            with urlopen(Request(url, headers=UA), timeout=timeout) as r:
                body = r.read()
                if pause:
                    time.sleep(pause)
                return body
        except HTTPError as e:
            last = e
            if e.code in (400, 401, 403, 404, 410):
                raise
            time.sleep(min(120, 5 * 2 ** i))
        except Exception as e:  # network errors, timeouts
            last = e
            time.sleep(min(120, 5 * 2 ** i))
    raise RuntimeError(f"Failed after {tries} attempts: {url}: {last!r}")

def sha(b):
    return hashlib.sha256(b).hexdigest()

def file_sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

class Manifest:
    """Per-source manifest written beside the data it describes."""
    def __init__(self, folder, source_id, licence, redistribution, notes="", name="manifest.json"):
        self.folder = Path(folder); self.folder.mkdir(parents=True, exist_ok=True); self.name = name
        self.meta = {"source_id": source_id, "licence": licence, "redistribution_allowed": redistribution,
                     "notes": notes, "started_utc": now(), "files": [], "requests": []}
    def request(self, url, body, records=None):
        self.meta["requests"].append({"url": url, "retrieved_utc": now(), "bytes": len(body),
                                      "sha256": sha(body), "records": records})
    def add_file(self, path, records=None, coverage=None, extra=None):
        path = Path(path)
        rec = {"local_path": str(path.relative_to(PROJECT)), "bytes": path.stat().st_size,
               "sha256": file_sha(path), "record_count": records, "coverage": coverage}
        if extra: rec.update(extra)
        self.meta["files"].append(rec)
    def save(self, **extra):
        self.meta.update(extra); self.meta["finished_utc"] = now()
        (self.folder / self.name).write_text(json.dumps(self.meta, indent=1), encoding="utf-8")

def write_jsonl_gz(path, rows):
    n = 0
    with gzip.open(path, "wt", encoding="utf-8", compresslevel=9) as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n"); n += 1
    return n
