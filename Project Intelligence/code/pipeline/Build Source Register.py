"""Compile the download manifest from every per-source manifest and update the source
register with actual acquisition status and record counts.
Run: python "code/pipeline/Build Source Register.py" """
import json
from pathlib import Path
import pandas as pd
P = Path(__file__).resolve().parents[2]; RAW = P / "datasets" / "raw"; META = P / "datasets" / "metadata"
rows = []
for mf in sorted(RAW.rglob("manifest*.json")):
    m = json.loads(mf.read_text())
    reqs = m.get("requests", [])
    for f in m.get("files", []):
        rows.append({"source_id": m.get("source_id"), "source_url": f.get("url") or (reqs[0]["url"].split("?")[0] if reqs else ""),
                     "retrieval_utc": m.get("finished_utc"), "local_path": f["local_path"], "sha256": f["sha256"], "bytes": f["bytes"],
                     "record_count": f.get("record_count"), "licence": m.get("licence"), "redistribution_allowed": m.get("redistribution_allowed"),
                     "notes": m.get("notes")})
dm = pd.DataFrame(rows); dm.to_csv(META / "Download Manifest.csv", index=False)
def manifest(folder, name="manifest.json"): return json.loads((RAW / folder / name).read_text())
fin = manifest("World Bank Loan Finance")["results"]
txt = sum(json.loads(p.read_text())["requested"] for p in (RAW / "World Bank Document Text" / "Full").glob("manifest shard *.json"))
failed = sum(json.loads(p.read_text())["failed"] for p in (RAW / "World Bank Document Text" / "Full").glob("manifest shard *.json"))
docs = manifest("World Bank Documents Metadata")["summary"]
status = {
 "WB01": ("acquired", f"{manifest('World Bank Projects')['unique_projects']} projects (two snapshots: default and all fields); CC BY 4.0"),
 "WB02": ("acquired", f"{manifest('IEG Project Ratings')['csv_rows']} evaluation rows, DS00053 RS00055, data as of 27 Nov 2026; CC BY 4.0"),
 "WB03": ("acquired", f"{docs['ISR']['unique']} ISR metadata records; text retrieved for {txt} ISR and Project Paper documents, {failed} failures; excerpts and hashes stored"),
 "WB04": ("acquired", f"{docs['Project Paper']['unique']} Project Paper and {docs['ICR Review']['unique']} ICR Review metadata records"),
 "WB05": ("acquired (aggregated)", f"{fin['IBRD']['raw_rows']} raw rows, sha256 {fin['IBRD']['raw_sha256'][:12]}..., aggregated to {fin['IBRD']['project_months']} project-statement dates"),
 "WB06": ("acquired (aggregated)", f"{manifest('World Bank Contract Awards')['raw_rows']} contracts since FY2020 aggregated to project-year; not used in primary models (coverage starts FY2020)"),
 "WB07": ("acquired", f"{manifest('Worldwide Governance Indicators')['files'][0]['record_count']} country-year-indicator rows; vintage {manifest('Worldwide Governance Indicators')['vintage_lastupdated'][0]}"),
 "WB08": ("not acquired", "Post-outcome lessons; excluded from predictors by protocol"),
 "UK01": ("acquired", f"{manifest('UK Major Projects')['downloaded']} attachments from {manifest('UK Major Projects')['publications']} collection items; OGL v3"),
 "US01": ("assessed, not acquired", "Data feeds page reachable; tested API endpoints returned HTTP 404; historical comparability unconfirmed"),
 "WB09": ("acquired (aggregated)", f"IDA historical statement DS00976 RS00906: {fin['IDA']['raw_rows']} raw rows aggregated to {fin['IDA']['project_months']} project-statement dates"),
}
sr = pd.read_csv(META.parent / "source_register.csv")
sr["acquisition_status"] = sr.source_id.map(lambda s: status.get(s, ("registered", ""))[0])
sr["acquired_note"] = sr.source_id.map(lambda s: status.get(s, ("", ""))[1])
sr.loc[sr.source_id == "WB09", "official_url"] = "https://financesone.worldbank.org/ida-statement-of-credits-grants-and-guarantees-historical-data/DS00976"
sr.to_csv(META.parent / "source_register.csv", index=False)
print(sr[["source_id", "acquisition_status", "acquired_note"]].to_string()); print(len(dm), "files in download manifest")
