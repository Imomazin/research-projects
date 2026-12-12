"""Gate 4 input lists: every ISR and Project Paper with a public text rendition, and a
fresh random validation sample of ISRs (outside the pilot, stratified by year) for an
independent PDF re-reading. Seed 20261130."""
import sys
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
import pisources as s
OUT = s.PROJECT / "datasets" / "interim"
isr = s.documents("ISR"); pp = s.documents("Project Paper")
allx = pd.concat([isr, pp]); allx = allx[allx.txturl.notna() & allx.project_id.notna()]
allx = allx.drop_duplicates("doc_id").sort_values(["project_id", "docdt"])
allx.to_csv(OUT / "Full extraction documents.csv", index=False)
pilot = set(pd.read_csv(OUT / "Pilot documents.csv").doc_id.astype(str))
v = isr[isr.txturl.notna() & isr.pdfurl.notna() & ~isr.doc_id.astype(str).isin(pilot)].copy()
v["year"] = pd.to_datetime(v.docdt).dt.year
v = v.groupby("year", group_keys=False).apply(lambda g: g.sample(n=min(len(g), 40), random_state=20261130))
v.to_csv(OUT / "Validation sample documents.csv", index=False)
print(len(allx), allx.docty.value_counts().to_dict(), "validation", len(v))
