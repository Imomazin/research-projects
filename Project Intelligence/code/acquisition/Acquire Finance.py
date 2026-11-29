"""IBRD Statement of Loans and Guarantees historical data (DS00975 RS00905) and the IDA
historical counterpart. The raw files are large, so they are streamed, hashed and
aggregated to project x statement date (End of Period, parsed from MM/DD/YYYY); aggregates are stored with the raw hash."""
import csv, gzip, hashlib, io, json, re, sys, tempfile
from collections import defaultdict
from pathlib import Path
from urllib.request import Request, urlopen
sys.path.insert(0, __import__("os").path.dirname(__file__))
from pifetch import RAW, Manifest, get, UA, write_jsonl_gz

out = RAW / "World Bank Loan Finance"
m = Manifest(out, "WB05 WB09", "CC BY 4.0", True, "Aggregated from FinancesOne historical statements; raw not redistributed here due to size")

def stream(url, label):
    h = hashlib.sha256(); n = 0
    tmp = Path(tempfile.mkdtemp()) / "raw.csv"
    with urlopen(Request(url, headers=UA), timeout=600) as r, open(tmp, "wb") as f:
        while True:
            c = r.read(1 << 22)
            if not c: break
            h.update(c); f.write(c); n += len(c)
    print(label, n, flush=True)
    return tmp, h.hexdigest(), n

def discover_ida():
    found = []
    for q in ["ida-statement-of-credits-grants-and-guarantees-historical-data",
              "ida-statement-of-credits-and-grants-historical-data"]:
        for ds in ["DS00976", "DS00977", "DS00978", "DS00979", "DS00980"]:
            try:
                t = get(f"https://financesone.worldbank.org/{q}/{ds}", tries=1).decode("utf-8", "replace")
                links = re.findall(r"https://financesonefiles\.worldbank\.org/f-one/DS\d+/RS\d+/[^\"'\\\s<>]+\.csv", t)
                title = re.search(r"<title>([^<]+)", t)
                found.append({"page": f"{q}/{ds}", "title": title.group(1) if title else None, "links": sorted(set(links))})
            except Exception as e:
                pass
    return found

results = {}
targets = [("IBRD", "https://financesonefiles.worldbank.org/f-one/DS00975/RS00905/IBRD_Statement_Of_Loans_and_Guarantees___Historical_Data.csv")]
ida = discover_ida()
results["ida_discovery"] = ida
for f in ida:
    for l in f["links"]:
        if "IDA" in l and "Historical" in l:
            targets.append(("IDA", l)); break
    if len(targets) > 1: break
for label, url in targets:
    try:
        tmp, digest, size = stream(url, label)
    except Exception as e:
        results[label] = {"url": url, "error": repr(e)}; continue
    agg = defaultdict(lambda: defaultdict(float)); meta = {}; cols = None; nrows = 0
    with open(tmp, newline="", encoding="utf-8-sig", errors="replace") as f:
        rd = csv.DictReader(f); cols = rd.fieldnames
        lc = {c.lower(): c for c in cols}
        def col(*names):
            for n in names:
                for k, v in lc.items():
                    if k == n: return v
            return None
        c_date = col("end of period"); c_proj = col("project id"); c_loan = col("loan number", "credit number")
        num = [c for c in cols if any(w in c.lower() for w in ["disbursed", "cancelled", "original principal", "undisbursed", "repaid", "due to", "borrower's obligation"])]
        c_status = col("loan status", "credit status")
        for r in rd:
            nrows += 1
            raw_d = (r.get(c_date, "") or "").strip()
            mdy = re.match(r"(\d{1,2})/(\d{1,2})/(\d{4})", raw_d)
            iso = f"{mdy.group(3)}-{int(mdy.group(1)):02d}-{int(mdy.group(2)):02d}" if mdy else raw_d[:10]
            key = (r.get(c_proj, ""), iso)
            a = agg[key]
            for c in num:
                try: a[c] += float((r.get(c) or "0").replace(",", ""))
                except ValueError: pass
            a["_loans"] += 1
            if c_status: meta.setdefault(key, set()).add(r.get(c_status, ""))
    rows = [{"project_id": k[0], "snapshot_date": k[1], **dict(v), "statuses": sorted(meta.get(k, []))} for k, v in agg.items()]
    path = out / f"{label} project snapshot aggregates.jsonl.gz"
    write_jsonl_gz(path, rows)
    m.add_file(path, records=len(rows))
    results[label] = {"url": url, "raw_sha256": digest, "raw_bytes": size, "raw_rows": nrows, "columns": cols,
                      "aggregated_columns": num, "project_months": len(rows)}
    print(label, results[label], flush=True)
m.save(results=results)
