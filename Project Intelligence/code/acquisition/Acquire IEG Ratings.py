"""IEG World Bank Project Performance Ratings (FinancesOne DS00053 / RS00055), CSV export
plus a JSON API count cross-check."""
import csv, io, json, sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from pifetch import RAW, Manifest, get

out = RAW / "IEG Project Ratings"
m = Manifest(out, "WB02", "CC BY 4.0", True, "financesone DS00053 RS00055")
url = "https://financesonefiles.worldbank.org/f-one/DS00053/RS00055/IEG_World_Bank_Project_Performance_Ratings.csv"
b = get(url); m.request(url, b)
(out / "IEG Project Performance Ratings.csv").write_bytes(b)
rows = list(csv.DictReader(io.StringIO(b.decode("utf-8-sig"))))
m.add_file(out / "IEG Project Performance Ratings.csv", records=len(rows), extra={"columns": list(rows[0].keys()) if rows else []})
api = "https://datacatalogapi.worldbank.org/dexapps/fone/api/apiservice?datasetId=DS00053&resourceId=RS00055&top=1&type=json"
try:
    a = get(api); m.request(api, a); j = json.loads(a)
    api_count = j.get("count") if isinstance(j, dict) else None
    head = a[:3000].decode("utf-8", "replace")
except Exception as e:
    api_count, head = None, repr(e)
m.save(csv_rows=len(rows), api_reported_count=api_count, api_head=head)
print(len(rows), api_count)
