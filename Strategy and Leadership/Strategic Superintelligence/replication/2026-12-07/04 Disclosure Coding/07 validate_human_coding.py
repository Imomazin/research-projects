"""Compare genuine human codes with the original AI-assigned codes (run only after human coding is complete).

Usage
    python validate_human_coding.py "<completed worksheet 1.xlsx>" ["<completed worksheet 2.xlsx>"] \
        --key "06 CONCEALED AI classifications for comparison.xlsx" --out validation-results

Reports, at the four-category level of the original scheme (P product, R risk, C commitment, X context):
overall agreement, Cohen's kappa with a 2,000-draw bootstrap interval, the confusion matrix, per-category
precision, recall and F1 (human codes as reference), the frequency of ambiguous cases and, where two human
worksheets are supplied, human-human agreement at the ten-category and four-category levels.
Human categories with no counterpart in the original scheme (internal operational adoption, governance and
organisational change) are reported separately and excluded from AI-human agreement.
"""
from __future__ import annotations

import argparse
import pathlib

import numpy as np
import pandas as pd

MAP = {"AI product or service": "P", "Risk disclosure": "R", "Announced investment": "C", "Authorised commitment": "C",
       "Implemented investment": "C", "Contextual mention": "X", "Strategic aspiration": "X",
       "Internal operational adoption": None, "Governance and organisational change": None, "Ambiguous or insufficient context": None}


def kappa(a, b):
    a, b = np.asarray(a), np.asarray(b)
    cats = sorted(set(a) | set(b))
    po = (a == b).mean()
    pe = sum((a == c).mean() * (b == c).mean() for c in cats)
    return (po - pe) / (1 - pe) if pe < 1 else np.nan


def boot_kappa(a, b, reps=2000, seed=20261207):
    r = np.random.default_rng(seed)
    a, b = np.asarray(a), np.asarray(b)
    ks = [kappa(a[i], b[i]) for i in (r.integers(0, len(a), len(a)) for _ in range(reps))]
    return np.nanpercentile(ks, [2.5, 97.5])


def load(path):
    d = pd.read_excel(path, sheet_name="Coding")
    d = d[d["Primary classification"].notna()].copy()
    return d


ap = argparse.ArgumentParser()
ap.add_argument("worksheets", nargs="+")
ap.add_argument("--key", required=True)
ap.add_argument("--out", default="validation-results")
a = ap.parse_args()
out = pathlib.Path(a.out)
out.mkdir(exist_ok=True)
key = pd.read_excel(a.key, sheet_name="Comparison key")
hs = [load(p) for p in a.worksheets]
h = hs[0].merge(key, on="Observation ID")
h["human4"] = h["Primary classification"].map(MAP)
h["ai4"] = h["original_ai_assigned_code"].str[0]
summary = {"coded": len(h), "ambiguous_flag_Y": int((h["Ambiguous (Y/N)"] == "Y").sum()),
           "ambiguous_category": int((h["Primary classification"] == "Ambiguous or insufficient context").sum()),
           "unmapped_human_categories": int(h["human4"].isna().sum() - (h["Primary classification"] == "Ambiguous or insufficient context").sum())}
c = h.dropna(subset=["human4"])
summary["compared"] = len(c)
summary["agreement"] = float((c["human4"] == c["ai4"]).mean())
summary["kappa"] = float(kappa(c["human4"], c["ai4"]))
summary["kappa_ci"] = [float(x) for x in boot_kappa(c["human4"], c["ai4"])]
pd.crosstab(c["human4"], c["ai4"], rownames=["human"], colnames=["AI"]).to_csv(out / "confusion-matrix.csv")
rows = []
for cat in "PRCX":
    tp = ((c["ai4"] == cat) & (c["human4"] == cat)).sum()
    fp = ((c["ai4"] == cat) & (c["human4"] != cat)).sum()
    fn = ((c["ai4"] != cat) & (c["human4"] == cat)).sum()
    p = tp / (tp + fp) if tp + fp else np.nan
    r = tp / (tp + fn) if tp + fn else np.nan
    rows.append({"category": cat, "human_n": int((c["human4"] == cat).sum()), "ai_n": int((c["ai4"] == cat).sum()),
                 "precision": p, "recall": r, "f1": 2 * p * r / (p + r) if p and r else np.nan})
pd.DataFrame(rows).to_csv(out / "category-performance.csv", index=False)
h["Primary classification"].value_counts().to_csv(out / "human-ten-category-distribution.csv")
if len(hs) == 2:
    m = hs[0].merge(hs[1], on="Observation ID", suffixes=("_1", "_2"))
    summary["human_human_n"] = len(m)
    summary["human_human_agreement_10"] = float((m["Primary classification_1"] == m["Primary classification_2"]).mean())
    summary["human_human_kappa_10"] = float(kappa(m["Primary classification_1"], m["Primary classification_2"]))
    m4 = m.assign(a=m["Primary classification_1"].map(MAP), b=m["Primary classification_2"].map(MAP)).dropna(subset=["a", "b"])
    summary["human_human_kappa_4"] = float(kappa(m4["a"], m4["b"]))
    m[m["Primary classification_1"] != m["Primary classification_2"]].to_csv(out / "human-disagreements-for-adjudication.csv", index=False)
pd.Series(summary).to_json(out / "summary.json", indent=1)
print(pd.Series(summary))
