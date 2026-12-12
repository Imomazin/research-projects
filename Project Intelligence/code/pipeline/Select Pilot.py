"""Gate 2: draw a stratified feasibility pilot of evaluated World Bank projects that have
public ISRs, and list every ISR and Project Paper for those projects for text retrieval.
Strata: region x instrument x closing-year band x outcome band. Seed fixed at 20261129."""
import sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
import pisources as s

OUT = s.PROJECT / "datasets" / "interim"; OUT.mkdir(parents=True, exist_ok=True)
SEED = 20261129
ieg = s.ieg()
first = (ieg[ieg["Evaluation Type"].isin(["ICRR", "EVM", "PCR"])]
         .sort_values(["Project ID", "Evaluation FY"]).groupby("Project ID").head(1))
isr = s.documents("ISR"); pp = s.documents("Project Paper")
n_isr = isr.groupby("project_id").size().rename("n_isr")
f = first.merge(n_isr, left_on="Project ID", right_index=True, how="inner")
f = f[(f.n_isr >= 2) & (f.Outcome != "Not Rated")]
f["close_band"] = pd.cut(f["Final Closing FY"], [0, 2015, 2018, 2021, 2030], labels=["to 2015", "2016-18", "2019-21", "2022+"])
f["outcome_band"] = np.where(f.Outcome.isin(["Highly Satisfactory", "Satisfactory", "Moderately Satisfactory"]), "MS+", "MU-")
f["stratum"] = f["WB Region"] + "|" + f["Lending Instrument Type"] + "|" + f.close_band.astype(str) + "|" + f.outcome_band
rng = np.random.default_rng(SEED)
# proportional allocation with at least one draw from each of the largest strata, oversampling MU- x2
w = f.groupby("stratum").size() * np.where(f.groupby("stratum").outcome_band.first() == "MU-", 2.0, 1.0)
alloc = (w / w.sum() * 100).round().astype(int).clip(lower=0)
picks = []
for st, k in alloc.items():
    pool = f[f.stratum == st]
    if k > 0: picks.append(pool.sample(n=min(k, len(pool)), random_state=int(rng.integers(1e9))))
pilot = pd.concat(picks)
pilot[["Project ID", "WB Region", "Lending Instrument Type", "Approval FY", "Final Closing FY", "Outcome", "n_isr", "stratum"]] \
    .to_csv(OUT / "Pilot projects.csv", index=False)
docs = pd.concat([isr[isr.project_id.isin(pilot["Project ID"])], pp[pp.project_id.isin(pilot["Project ID"])]])
docs = docs[docs.txturl.notna()]
docs.to_csv(OUT / "Pilot documents.csv", index=False)
print("eligible evaluated projects with >=2 ISRs:", len(f), "| pilot projects:", len(pilot), "| documents:", len(docs),
      docs.docty.value_counts().to_dict())
print(pilot.outcome_band.value_counts().to_dict() if "outcome_band" in pilot else "", pilot["WB Region"].value_counts().to_dict())
