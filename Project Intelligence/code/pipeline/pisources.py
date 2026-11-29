"""Readers that turn immutable raw snapshots into tidy tables. No values are altered;
fields are only parsed and typed. Every reader verifies the manifest hash first."""
import gzip, hashlib, json, re
from pathlib import Path
import pandas as pd

PROJECT = Path(__file__).resolve().parents[2]
RAW = PROJECT / "datasets" / "raw"

def _verify(folder, fname):
    m = json.loads((RAW / folder / "manifest.json").read_text())
    rec = next(f for f in m["files"] if f["local_path"].endswith(fname))
    h = hashlib.sha256((RAW / folder / fname).read_bytes()).hexdigest()
    if h != rec["sha256"]:
        raise ValueError(f"Hash mismatch for {folder}/{fname}")
    return m

def _pages(path):
    with gzip.open(path, "rt", encoding="utf-8") as f:
        for line in f:
            yield json.loads(line)

def first(v, key):
    if isinstance(v, dict):
        for x in v.values():
            if isinstance(x, dict) and key in x: return x[key]
    return v if isinstance(v, str) else None

def projects():
    _verify("World Bank Projects", "Projects API pages.jsonl.gz")
    rows = {}
    for p in _pages(RAW / "World Bank Projects" / "Projects API pages.jsonl.gz"):
        for k, v in json.loads(p["raw"])["projects"].items():
            if isinstance(v, dict): rows[k] = v
    return rows

def documents(label):
    fname = f"WDS pages {label}.jsonl.gz"
    _verify("World Bank Documents Metadata", fname)
    out = {}
    for p in _pages(RAW / "World Bank Documents Metadata" / fname):
        for k, v in json.loads(p["raw"]).get("documents", {}).items():
            if not k.startswith("D") or not isinstance(v, dict): continue
            out[k] = {"doc_id": v.get("id"), "project_id": v.get("projectid"), "docty": v.get("docty"),
                      "title": first(v.get("docna"), "docna") or v.get("display_title"), "repnb": v.get("repnb"),
                      "docdt": v.get("docdt"), "disclosure_date": v.get("disclosure_date"), "datestored": v.get("datestored"),
                      "txturl": v.get("txturl"), "pdfurl": v.get("pdfurl"), "lang": v.get("lang"),
                      "versiontyp": v.get("versiontyp"), "disclstat": v.get("disclstat"), "seccl": v.get("seccl"),
                      "country": v.get("count"), "region": v.get("admreg"), "instrument": v.get("lndinstr_exact")}
    return pd.DataFrame(out.values())

def ieg():
    _verify("IEG Project Ratings", "IEG Project Performance Ratings.csv")
    return pd.read_csv(RAW / "IEG Project Ratings" / "IEG Project Performance Ratings.csv", encoding="utf-8-sig")

def wgi():
    _verify("Worldwide Governance Indicators", "WGI long.jsonl.gz")
    return pd.DataFrame(list(_pages(RAW / "Worldwide Governance Indicators" / "WGI long.jsonl.gz")))
