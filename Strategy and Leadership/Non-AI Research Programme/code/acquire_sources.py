"""Download official source files and record immutable SHA256 provenance.

No package dependencies. Raw files may contain personnel names or source-specific
licence terms; keep the local acquisition output outside the public repository.
The workbooks are deliberately not flattened until their schema is audited.
"""
import argparse, csv, datetime, hashlib, io, json, zipfile
from pathlib import Path
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
def inventory(payload, fmt):
    if fmt == "csv":
        reader = csv.reader(io.StringIO(payload.decode("utf-8-sig")))
        columns = next(reader)
        required = {"Project Name", "GMPP ID", "IPA Delivery Confidence Assessment", "SRO Delivery Confidence Assessment"}
        if not required.issubset(columns): raise ValueError(f"Unexpected CSV headers: {columns}")
        return {"columns": columns, "data_rows": sum(bool(r) for r in reader)}
    with zipfile.ZipFile(io.BytesIO(payload)) as z:
        if fmt == "xlsx":
            root = ET.fromstring(z.read("xl/workbook.xml"))
            return {"sheets": [e.attrib["name"] for e in root.iter() if e.tag.endswith("}sheet")]}
        if fmt == "ods":
            root = ET.fromstring(z.read("content.xml"))
            return {"sheets": [e.attrib.get("{urn:oasis:names:tc:opendocument:xmlns:table:1.0}name") for e in root.iter("{urn:oasis:names:tc:opendocument:xmlns:table:1.0}table")]}
    raise ValueError(fmt)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    out = args.output.resolve()
    if out == ROOT or ROOT in out.parents: raise SystemExit("Choose an output directory outside the research programme.")
    out.mkdir(parents=True, exist_ok=True)
    sources = json.loads((ROOT/"sources.json").read_text(encoding="utf-8"))["sources"]
    records = []
    for s in sources:
        req = Request(s["asset_url"], headers={"User-Agent":"ResearchSourceAcquisition/1.0"})
        with urlopen(req, timeout=60) as response:
            payload = response.read(20_000_001)
            final_url = response.geturl()
        if len(payload)>20_000_000: raise ValueError("unexpected source size")
        meta = inventory(payload, s["format"])
        digest = hashlib.sha256(payload).hexdigest()
        path = out/(digest[:12]+"_"+s["filename"])
        if path.exists() and path.read_bytes()!=payload: raise RuntimeError(f"Hash prefix collision: {path}")
        if not path.exists(): path.write_bytes(payload)
        records.append({"source_id":s["id"],"landing_url":s["landing_url"],"asset_url":s["asset_url"],"final_url":final_url,"retrieved_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"filename":path.name,"sha256":digest,"bytes":len(payload),"inventory":meta})
        print(s["id"], len(payload), digest)
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    (out/f"manifest_{stamp}.json").write_text(json.dumps(records,indent=2)+"\n",encoding="utf-8")
if __name__ == "__main__":
    main()
