"""Assembles the replication package folder and the public-repository destination manifest.
The public deposit excludes manuscript-derived material (registers quoting the unpublished manuscript, the AI
involvement account, the manuscript text) and all Bastani participant-level data."""
import os, shutil, glob, sys
import pandas as pd
PKG = sys.argv[1]; RERUN = sys.argv[2] if len(sys.argv) > 2 else "outputs-rerun"
REPO_BASE = "Strategy & Leadership/SSI - Strategic Intelligence Sovereignty"
if os.path.exists(PKG): shutil.rmtree(PKG)
os.makedirs(PKG)
rows = []
def add(src, rel, public_dir=None, licence="Author's own work (analysis code and derived aggregates)"):
    dst = os.path.join(PKG, rel); os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy2(src, dst)
    rows.append(dict(source=rel, destination=(f"{REPO_BASE}/{public_dir}/{os.path.basename(rel)}" if public_dir else "Not deposited publicly"),
                     licence_or_restriction=licence, deposited="pending" if public_dir else "no"))
for f in sorted(glob.glob("scripts/*.py")):
    b = os.path.basename(f)
    if b in ("build_workbook.py", "run_all.py", "exhibits.py"): continue  # superseded by the final versions
    private = b in ("final_registers_part2.py", "final_registers.py", "build_workbook_final.py")
    add(f, f"scripts/{b}", None if private else "13 - Replication Package/SIWT",
        "Contains text quoting or describing the unpublished manuscript; kept private" if private else "Author's own work (analysis code)")
for f in ["data/official-lifecycle-transcription.csv", "data/official-lifecycle-transcription-pre-june-2024.csv"]:
    add(f, f, "06 - Processed Datasets/SIWT", "Transcribed facts from public provider documentation")
for st in ["study1", "study2", "study3"]:
    for f in sorted(glob.glob(f"outputs/{st}/*.csv")):
        add(f, f, "09 - Statistical Analysis/SIWT/" + st, "Derived aggregate outputs; no participant-level rows")
for f in sorted(glob.glob("outputs/exhibits/Exhibit*.*")):
    if f.endswith((".png", ".svg")): add(f, f, "11 - Figures and Tables/SIWT")
for f in sorted(glob.glob("outputs/siwt/*.csv")):
    add(f, f, "07 - Research Instruments/SIWT", "Author's own work; worked-case values constructed")
for f in sorted(glob.glob("outputs/registers/*.csv")):
    pub = os.path.basename(f) in ("novelty-du-comparison.csv", "functional-equivalents.csv", "publisher-policy.csv")
    add(f, f, "14 - Independent Scientific Audits/SIWT" if pub else None,
        "Public sources only" if pub else "Quotes or describes the unpublished manuscript or the author's private submissions; kept private")
for f in sorted(glob.glob("outputs/references/*.csv")):
    add(f, f, "01 - Literature and Construct Genealogy/SIWT", "Bibliographic metadata")
for f in ["assertions.csv", "reproduction-check.csv", "hashes.csv", "run-log.csv"]:
    add(os.path.join(RERUN, f), f"checks/{f}", "13 - Replication Package/SIWT/checks")
for f in ["package/README.md", "package/environment.txt"]:
    add(f, os.path.basename(f), "13 - Replication Package/SIWT")
rows.append(dict(source="Bastani et al. (2025) final_data.csv", destination="Not deposited; obtain from github.com/obastani/GenAICanHarmLearning at 2f63dae1",
                 licence_or_restriction="No licence file in the source repository; redistribution not authorised", deposited="no"))
rows.append(dict(source="HAIID haiid_dataset.csv", destination=f"{REPO_BASE}/02 - Raw Datasets/HAIID (already present; unchanged)",
                 licence_or_restriction="MIT licence; attribution to Vodrahalli et al. (2022) preserved", deposited="already present"))
rows.append(dict(source="Du (2026) full text and the Strategic Change manuscript", destination="Not deposited", licence_or_restriction="Third-party or unpublished; not authorised", deposited="no"))
rows.append(dict(source="Manuscript file and evidence workbook", destination="Not deposited publicly", licence_or_restriction="Unpublished manuscript material", deposited="no"))
pd.DataFrame(rows).to_csv(os.path.join(PKG, "repository-manifest.csv"), index=False)
pd.DataFrame(rows).to_csv("outputs/repository-manifest.csv", index=False)
print(len(rows), "manifest rows;", sum(r["deposited"] == "pending" for r in rows), "for public deposit")
