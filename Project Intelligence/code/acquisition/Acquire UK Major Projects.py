"""UK Government Major Projects Portfolio departmental data releases (GOV.UK content API),
2013 onwards. Downloads every CSV/XLSX/ODS attachment on each data publication."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, __import__("os").path.dirname(__file__))
from pifetch import RAW, Manifest, get, sha

import shutil
out = RAW / "UK Major Projects"; files = out / "files"
shutil.rmtree(files, ignore_errors=True); files.mkdir(parents=True, exist_ok=True)
m = Manifest(out, "UK01", "Open Government Licence v3.0", True, "gov.uk content API; departmental GMPP data")
col = json.loads(get("https://www.gov.uk/api/content/government/collections/major-projects-data"))
docs = col["links"]["documents"]
index, errors = [], []
for d in docs:
    bp = d["base_path"]
    if not re.search(r"major-projects|gmpp|major-project", bp): continue
    try:
        c = json.loads(get("https://www.gov.uk/api/content" + bp, pause=0.3))
    except Exception as e:
        errors.append({"publication": bp, "error": repr(e)}); continue
    atts = c.get("details", {}).get("attachments", []) or []
    for a in atts:
        url = a.get("url") or ""
        if not re.search(r"\.(csv|xlsx|xls|ods)$", url, re.I):
            index.append({"publication": bp, "title": d.get("title"), "attachment": a.get("title"), "url": url, "downloaded": False,
                          "content_type": a.get("content_type")}); continue
        if url.startswith("/"): url = "https://www.gov.uk" + url
        try:
            b = get(url, pause=0.3)
        except Exception as e:
            errors.append({"url": url, "error": repr(e)}); continue
        slug = bp.rsplit("/", 1)[-1]
        name = slug + " -- " + re.sub(r"[^A-Za-z0-9.\- ]+", " ", url.rsplit("/", 1)[-1]).strip()
        p = files / name
        p.write_bytes(b); m.add_file(p, extra={"publication": bp, "public_updated_at": d.get("public_updated_at"), "url": url})
        index.append({"publication": bp, "title": d.get("title"), "attachment": a.get("title"), "url": url, "downloaded": True,
                      "file": name, "sha256": sha(b), "public_updated_at": d.get("public_updated_at")})
    print(bp, len(atts), flush=True)
(out / "attachment index.json").write_text(json.dumps(index, indent=1), encoding="utf-8")
m.save(publications=len(docs), errors=errors, downloaded=sum(1 for i in index if i["downloaded"]))
