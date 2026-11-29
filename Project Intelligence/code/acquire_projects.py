"""Acquire the official World Bank project metadata into immutable JSON pages.

Run: python code/acquire_projects.py --out datasets/raw/wb_projects --max-pages 2
Omit --max-pages for a full crawl after checking coverage and publisher limits.
Requires Python 3.10+; standard library only. No credentials or paid service.
"""
import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import time
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ENDPOINT = "https://search.worldbank.org/api/v3/projects"

def get(url):
    for attempt in range(4):
        try:
            with urlopen(Request(url, headers={"User-Agent": "ProjectIntelligenceResearch/0.1"}), timeout=60) as response:
                return response.read()
        except OSError:
            if attempt == 3:
                raise
            time.sleep(2 ** attempt)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--page-size", type=int, default=100)
    parser.add_argument("--max-pages", type=int)
    args = parser.parse_args()
    if not 1 <= args.page_size <= 500 or (args.max_pages is not None and args.max_pages < 1):
        parser.error("invalid pagination")
    args.out.mkdir(parents=True, exist_ok=True)
    if any(args.out.iterdir()):
        raise SystemExit("Use a new empty output directory for each acquisition.")
    manifest = []
    seen = set()
    offset = 0
    total = None
    while args.max_pages is None or len(manifest) < args.max_pages:
        url = ENDPOINT + "?" + urlencode({"format":"json", "rows":args.page_size, "os":offset})
        raw = get(url)
        payload = json.loads(raw)
        records = payload.get("projects")
        if not isinstance(records, dict):
            raise ValueError("Unexpected projects response schema")
        if not records:
            break
        if not all(isinstance(v, dict) for v in records.values()):
            raise ValueError("Unexpected project record schema")
        if seen.intersection(records):
            raise ValueError("Overlapping page; audit pagination or source drift")
        seen.update(records)
        page_total = int(payload["total"])
        if total is not None and page_total != total:
            raise ValueError("Source total changed during crawl; retry with a new snapshot")
        total = page_total
        name = f"page_{offset:07d}.json"
        (args.out / name).write_bytes(raw)
        manifest.append({"file":name,"url":url,"sha256":hashlib.sha256(raw).hexdigest(),
                         "bytes":len(raw),"records":len(records),"reported_total":total,
                         "retrieved_utc":dt.datetime.now(dt.timezone.utc).isoformat()})
        (args.out / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        offset += len(records)
        if offset >= total:
            break
        time.sleep(1)
    if not manifest:
        raise RuntimeError("No records retrieved")
    print(json.dumps({"records":len(seen),"pages":len(manifest),"reported_total":total,
                      "complete":len(seen)==total}, indent=2))

if __name__ == "__main__":
    main()
