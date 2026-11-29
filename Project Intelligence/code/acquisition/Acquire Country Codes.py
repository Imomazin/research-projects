"""World Bank country and aggregate list (API v2) for an ISO2 to ISO3 crosswalk."""
import json, sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from pifetch import RAW, Manifest, get, write_jsonl_gz
out = RAW / "World Bank Country Codes"
m = Manifest(out, "WB07", "CC BY 4.0", True, "api.worldbank.org/v2/country")
url = "https://api.worldbank.org/v2/country?format=json&per_page=1000"
b = get(url); m.request(url, b); j = json.loads(b)
rows = [{"iso3": c["id"], "iso2": c["iso2Code"], "name": c["name"], "region": c["region"]["value"],
         "income": c["incomeLevel"]["value"], "lending": c["lendingType"]["value"]} for c in j[1]]
n = write_jsonl_gz(out / "Countries.jsonl.gz", rows); m.add_file(out / "Countries.jsonl.gz", records=n); m.save()
