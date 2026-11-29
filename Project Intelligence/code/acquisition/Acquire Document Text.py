"""Download public text renditions of ISRs and Project Papers listed in a selection file,
store the SHA-256 and size of every full text and keep only rating-relevant excerpts
(header block plus fixed windows around rating, date and restructuring keywords).

Usage: python "Acquire Document Text.py" --list "<selection.csv>" --name "<run name>" [--shard i --of n] [--pdf-check]
The optional PDF check re-extracts the ratings block from the PDF rendition with
pdfplumber as an independent second reading for validation."""
import argparse, csv, gzip, json, re, sys, time
from pathlib import Path
sys.path.insert(0, __import__("os").path.dirname(__file__))
from pifetch import PROJECT, RAW, Manifest, get, sha, now
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pipeline"))
import piextract

KEYS = re.compile(r"(OVERALL RATINGS|Overall Ratings|Progress towards achievement of PDO|Overall Implementation Progress|"
                  r"Overall Risk Rating|Key Dates|KEY DATES|Original Closing Date|Revised Closing Date|Closing Date|"
                  r"Effectiveness Date|Mid[- ]?Term Review|Restructuring|RESTRUCTURING|Level \d|reallocat|cancell|"
                  r"Disbursed|Problem Project|Potential Problem|Archived on|Seq No)", re.I)
def excerpt(t, head=8000, win=500, cap=40000):
    parts = [t[:head]]; spans = []
    for mm in KEYS.finditer(t, head):
        s, e = max(head, mm.start() - win), min(len(t), mm.end() + win)
        if spans and s <= spans[-1][1]: spans[-1][1] = max(spans[-1][1], e)
        else: spans.append([s, e])
    for s, e in spans: parts.append(f"\n[[offset {s}]]\n" + t[s:e])
    return "".join(parts)[:cap]

def pdf_ratings(b):
    import io, pdfplumber
    with pdfplumber.open(io.BytesIO(b)) as pdf:
        txt = "\n".join((p.extract_text() or "") for p in pdf.pages[:4])
    out = {}
    for lab, pat in [("pdo", r"Progress towards achievement of PDO"), ("ip", r"Overall Implementation Progress \(IP\)"), ("risk", r"Overall Risk Rating")]:
        mm = re.search(pat + r"[ \t:]*(.{0,120})", txt)
        out[lab] = mm.group(1).strip() if mm else None
    return out, txt[:3000]

ap = argparse.ArgumentParser()
ap.add_argument("--list", required=True); ap.add_argument("--name", required=True)
ap.add_argument("--shard", type=int, default=0); ap.add_argument("--of", type=int, default=1)
ap.add_argument("--pdf-check", action="store_true")
ap.add_argument("--compact", action="store_true", help="smaller excerpts plus in-runner parsed fields")
a = ap.parse_args()
sel = list(csv.DictReader(open(PROJECT / a.list, encoding="utf-8")))
sel = [r for i, r in enumerate(sel) if i % a.of == a.shard]
out = RAW / "World Bank Document Text" / a.name; out.mkdir(parents=True, exist_ok=True)
tag = f"shard {chr(65 + a.shard)}" if a.of > 1 else "all"
m = Manifest(out, "WB03 WB04", name=f"manifest {tag}.json", licence="World Bank documents: CC BY 3.0 IGO unless the document states otherwise (verify per document)", redistribution="excerpts only",
             notes=f"selection {a.list}; {tag}")
rows, errs = [], []
for i, r in enumerate(sel):
    url = (r.get("txturl") or "").replace("http://", "https://")
    rec = {"doc_id": r["doc_id"], "project_id": r["project_id"], "docty": r.get("docty"), "txturl": url, "retrieved_utc": now()}
    try:
        b = get(url, tries=4, pause=0.15); t = b.decode("utf-8", "replace")
        if a.compact:
            rec.update(text_sha256=sha(b), text_bytes=len(b), text_chars=len(t), excerpt=excerpt(t, head=3000, win=700, cap=14000))
            try:
                if (r.get("docty") or "").startswith("Implementation"):
                    rec["parsed"] = piextract.isr(t)
                else:
                    rec["parsed"] = piextract.restructuring(r.get("title"), t)
            except Exception as ex:
                rec["parse_error"] = repr(ex)[:200]
        else:
            rec.update(text_sha256=sha(b), text_bytes=len(b), text_chars=len(t), excerpt=excerpt(t))
    except Exception as e:
        rec.update(error=repr(e)[:300]); errs.append(rec["doc_id"])
    if a.pdf_check and r.get("pdfurl"):
        try:
            pb = get(r["pdfurl"].replace("http://", "https://"), tries=3, pause=0.15)
            rec["pdf_sha256"] = sha(pb); rec["pdf_ratings"], rec["pdf_head"] = pdf_ratings(pb)
        except Exception as e:
            rec["pdf_error"] = repr(e)[:300]
    rows.append(rec)
    if i % 200 == 0: print(i, len(sel), len(errs), flush=True)
path = out / f"Excerpts {tag}.jsonl.gz"
with gzip.open(path, "wt", encoding="utf-8") as f:
    for r in rows: f.write(json.dumps(r, ensure_ascii=False) + "\n")
m.add_file(path, records=len(rows))
m.save(requested=len(sel), failed=len(errs), failed_ids=errs[:500])
print("done", len(sel), "failed", len(errs))
