"""Harmonise UK GMPP departmental releases (2013 onwards, plus NISTA consolidated data)
into one project-release table. Field names differ by year and early releases are
transposed (one column per project), so columns are matched by explicit keyword rules."""
import io, json, re
from pathlib import Path
import pandas as pd

RAW = Path(__file__).resolve().parents[2] / "datasets" / "raw" / "UK Major Projects"

RULES = [  # (field, must contain all of, must contain none of)
    ("gmpp_id", ["gmpp id"], []), ("gmpp_id", ["major projects id"], []),
    ("project_name", ["project name"], []), ("project_name", ["project"], ["description", "aims", "date", "sro", "category", "id", "narrative", "commentary", "cost", "benefit", "baseline", "forecast", "variance"]),
    ("department", ["department"], ["commentary", "narrative"]),
    ("category", ["category"], []),
    ("dca", ["delivery confidence assessment"], ["sro", "commentary", "narrative", "explanation", "action", "rationale"]),
    ("dca", ["rag"], ["sro", "commentary", "narrative", "explanation", "action", "rationale"]),
    ("dca_sro", ["sro", "delivery confidence"], ["commentary", "narrative"]),
    ("start_date", ["start date"], []),
    ("end_date", ["end date"], ["narrative"]),
    ("fy_baseline", ["baseline"], ["whole life", "wlc", "benefit", "narrative", "variance", "date"]),
    ("fy_forecast", ["forecast"], ["whole life", "wlc", "benefit", "narrative", "variance", "date"]),
    ("fy_variance", ["variance"], ["narrative", "commentary", "explanation"]),
    ("wlc", ["whole life cost"], ["narrative", "commentary", "explanation"]),
    ("wlc", ["whole life costs"], ["narrative", "commentary", "explanation"]),
    ("benefits", ["benefits"], ["narrative", "commentary", "explanation", "date"]),
]

def _read_csv(path):
    b = path.read_bytes()
    for enc in ["utf-8-sig", "cp1252", "latin-1"]:
        try:
            txt = b.decode(enc); break
        except UnicodeDecodeError:
            continue
    return pd.read_csv(io.StringIO(txt), header=None, dtype=str, keep_default_na=False, on_bad_lines="skip", engine="python")

def _orient(raw):
    """Return a frame with one row per project and the original header labels as columns."""
    first_col = " ".join(raw.iloc[:12, 0].str.lower())
    if raw.shape[0] >= 3 and "department" in first_col and ("project" in first_col):
        t = raw.set_index(0).T.reset_index(drop=True)
        t.columns = [str(c) for c in t.columns]
        return t
    hdr_row = 0
    for i in range(min(8, len(raw))):
        if any("project name" in str(x).lower() for x in raw.iloc[i]):
            hdr_row = i; break
    df = raw.iloc[hdr_row + 1:].copy(); df.columns = [str(c) for c in raw.iloc[hdr_row]]
    return df.reset_index(drop=True)

def _map(cols):
    out, used = {}, set()
    norm = {c: re.sub(r"\s+", " ", c.lower()) for c in cols}
    for field, need, avoid in RULES:
        if field in out: continue
        for c, n in norm.items():
            if c in used: continue
            if all(w in n for w in need) and not any(w in n for w in avoid):
                out[field] = c; used.add(c); break
    return out

def release_year(publication, fname):
    m = re.search(r"(20\d\d)-(\d\d)$", publication) or re.search(r"annual-report-(20\d\d)-(20)?(\d\d)", publication)
    if "nista" in publication:
        m2 = re.search(r"(20\d\d)-(?:20)?(\d\d)", publication)
        return int(m2.group(1)) + 1 if m2 else None
    m = re.search(r"(20\d\d)", publication) or re.search(r"(20\d\d)", fname)
    return int(m.group(1)) if m else None

DCA = {"red": 1, "amber/red": 2, "amber-red": 2, "amber red": 2, "amber": 3, "amber/green": 4, "amber-green": 4, "amber green": 4, "green": 5}
def dca_code(x):
    if not isinstance(x, str): return None
    s = re.sub(r"\s+", " ", x.strip().lower()).replace(" / ", "/")
    s = s.replace("–", "-").replace("–", "-")
    if s in DCA: return DCA[s]
    for k in sorted(DCA, key=len, reverse=True):
        if s.startswith(k): return DCA[k]
    return None

def to_num(x):
    if not isinstance(x, str): return None
    s = x.replace(",", "").replace("£", "").replace("%", "").strip()
    try: return float(s)
    except ValueError: return None

def load():
    idx = json.loads((RAW / "attachment index.json").read_text())
    rows, audit = [], []
    for i in idx:
        if not i.get("downloaded") or not i["file"].lower().endswith(".csv"): continue
        p = RAW / "files" / i["file"]
        try:
            df = _orient(_read_csv(p))
        except Exception as e:
            audit.append({"file": i["file"], "error": repr(e)[:200]}); continue
        mp = _map(list(df.columns))
        yr = release_year(i["publication"], i["file"])
        audit.append({"file": i["file"], "publication": i["publication"], "release_year": yr, "rows": len(df), "mapped": mp})
        if "project_name" not in mp or "dca" not in mp: continue
        for _, r in df.iterrows():
            name = str(r[mp["project_name"]]).strip()
            if not name or name.lower() in ("nan", "project name"): continue
            rec = {"release_year": yr, "publication": i["publication"], "file": i["file"], "project_name": name}
            for f, c in mp.items():
                if f != "project_name": rec[f] = r[c]
            rows.append(rec)
    d = pd.DataFrame(rows)
    d["dca_code"] = d["dca"].map(dca_code)
    for c in ["fy_baseline", "fy_forecast", "fy_variance", "wlc", "benefits"]:
        if c in d: d[c + "_num"] = d[c].map(to_num)
    return d, audit

DEPT = {"mod": "MOD", "ho": "HO", "dft": "DFT", "hmrc": "HMRC", "moj": "MOJ", "co": "CO", "dwp": "DWP",
        "dhsc": "DHSC", "doh": "DHSC", "dh": "DHSC", "doh non capital": "DHSC", "doh capital": "DHSC",
        "defra": "DEFRA", "beis": "ENERGY", "decc": "ENERGY", "desnz": "ENERGY", "bis": "BUSINESS", "dbt": "BUSINESS",
        "dcms": "DCMS", "dfe": "DFE", "dluhc": "MHCLG", "mhclg": "MHCLG", "dclg": "MHCLG", "fco": "FCDO", "fcdo": "FCDO",
        "dfid": "FCDO", "dsit": "DSIT", "hmt": "HMT"}

def norm_name(s):
    s = re.sub(r"[^a-z0-9 ]", " ", str(s).lower())
    s = re.sub(r"\b(the|programme|program|project|phase)\b", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def parse_dates(series):
    vals = series.fillna("").astype(str).str.strip()
    parts = vals.str.extract(r"^(\d{1,4})[/-](\d{1,2})[/-](\d{2,4})")
    monthfirst = (pd.to_numeric(parts[1], errors="coerce") > 12).any()
    out = []
    for v, p in zip(vals, parts.itertuples(index=False)):
        if re.match(r"^\d{4}-\d{2}-\d{2}", v):
            out.append(pd.to_datetime(v[:10], errors="coerce")); continue
        if p[0] is None or (isinstance(p[0], float)):
            out.append(pd.NaT); continue
        a, b, c = p
        y = int(c); y = y + 2000 if y < 100 else y
        dd, mm = (int(b), int(a)) if monthfirst else (int(a), int(b))
        try: out.append(pd.Timestamp(year=y, month=mm, day=dd))
        except ValueError: out.append(pd.NaT)
    return pd.Series(out, index=series.index)

def build_panel(d):
    d = d.copy()
    d["dept"] = d["department"].fillna("").str.strip().str.lower().map(DEPT).fillna(d["department"].str.upper())
    d["key"] = d["project_name"].map(norm_name)
    d["end_dt"] = pd.NaT; d["start_dt"] = pd.NaT
    for f, g in d.groupby("file"):
        if "end_date" in g: d.loc[g.index, "end_dt"] = parse_dates(g["end_date"])
        if "start_date" in g: d.loc[g.index, "start_dt"] = parse_dates(g["start_date"])
    d = d[d.key != ""].sort_values(["key", "release_year"])
    d = d.drop_duplicates(["key", "release_year"], keep="first")
    g = d.groupby("key")
    d["prev_year"] = g.release_year.shift(1)
    d["prev_dca"] = g.dca_code.shift(1)
    d["prev_wlc"] = g.wlc_num.shift(1)
    d["prev_end"] = g.end_dt.shift(1)
    d["next_year"] = g.release_year.shift(-1)
    d["next_dca"] = g.dca_code.shift(-1)
    consecutive = (d.release_year - d.prev_year).isin([1, 2])
    d.loc[~consecutive, ["prev_dca", "prev_wlc", "prev_end"]] = None
    nxt = (d.next_year - d.release_year).isin([1, 2])
    d.loc[~nxt, ["next_dca"]] = None
    d["slip_months"] = (pd.to_datetime(d.end_dt) - pd.to_datetime(d.prev_end)).dt.days / 30.44
    d["wlc_change"] = d.wlc_num / d.prev_wlc - 1
    d["three_point"] = d.release_year >= 2022
    return d
