"""Master execution script for the final revision.
Runs every analysis, exhibit and register script into a clean output folder, asserts the headline values, records
sha256 hashes of inputs and outputs, and compares every CSV with the reference outputs.
Usage: python run_all_final.py [OUT]   (default outputs-rerun; reference outputs in outputs/)
Environment: BASTANI_DIR (clone of obastani/GenAICanHarmLearning at 2f63dae1), ORIGINAL (HAIID haiid_dataset.csv),
ASSEMBLED (output of the repository's assemble.py), RAW (repository folder '02 - Raw Datasets')."""
import os, sys, runpy, time, glob, hashlib, shutil
import pandas as pd, numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else "outputs-rerun"
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT); os.environ["OUT"] = OUT
here = os.path.dirname(os.path.abspath(__file__))
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
W = os.path.expandvars("$CS_WORKDIR/.cache")
inputs = {"Bastani final_data.csv": os.path.join(os.environ.get("BASTANI_DIR", f"{W}/bastani"), "main_regressions/final_data.csv"),
          "HAIID original haiid_dataset.csv": os.environ.get("ORIGINAL", f"{W}/haiid-original/haiid_dataset.csv"),
          "HAIID assembled haiid_dataset.csv": os.environ.get("ASSEMBLED", f"{W}/haiid-assembly/haiid_dataset.csv"),
          "Official lifecycle transcription": "data/official-lifecycle-transcription.csv",
          "Official lifecycle, pre-June 2024 rows": "data/official-lifecycle-transcription-pre-june-2024.csv"}
t0 = time.time(); log = []
for s in ["study1_bastani.py", "study1_extensions.py", "study2_haiid.py", "study2_extensions.py", "study3_lifecycle.py", "study3_extensions.py",
          "exhibits_final.py", "final_registers.py", "final_registers_part2.py"]:
    t = time.time(); runpy.run_path(os.path.join(here, s), run_name="__main__"); log.append(dict(script=s, seconds=round(time.time() - t, 1)))
# headline assertions
te = pd.read_csv(f"{OUT}/study1/treatment-effects-inference.csv"); r = te[(te.outcome == "Part3Tot") & (te.term == "GPTBase")].iloc[0]
pv = pd.read_csv(f"{OUT}/study1/predictive-grouped-validation.csv").set_index("arm")
rr = pd.read_csv(f"{OUT}/study2/reliance-rates.csv").set_index("subset"); me = pd.read_csv(f"{OUT}/study2/label-marginal-effects.csv").set_index("quantity")
ns = pd.read_csv(f"{OUT}/study3/notice-window-summary.csv"); ga = pd.read_csv(f"{OUT}/study3/grouped-announcement-sensitivity.csv").set_index("analysis")
checks = [("Study I rows", 2848, int(r.n)), ("Unrestricted exam effect", -0.054, round(r.estimate, 3)), ("CR2 p", 0.112, round(r.p_cr2_bm, 3)),
          ("R2 gain control", 0.163, round(pv.loc["Control", "r2_gain"], 3)), ("R2 gain unrestricted", 0.007, round(pv.loc["Unrestricted", "r2_gain"], 3)),
          ("Beneficial acceptance n", 7018, int(rr.loc["Crowdworkers, all tasks", "n_eligible_correction"])),
          ("Harmful acceptance", 0.307, round(rr.loc["Crowdworkers, all tasks", "harmful_acceptance"], 3)),
          ("Label effect difference", 0.004, round(me.loc["Difference between the two label effects (correct minus incorrect)", "estimate"], 3)),
          ("Primary entries", 108, int(ns.iloc[0].entries)), ("Entry median days", 182.0, float(ns.iloc[0].median_days)),
          ("Announcement median days", 94.0, float(ga.loc["Announcement batches: median of batch medians", "median_days"]))]
ck = pd.DataFrame([dict(check=c, expected=e, observed=o, passed=(e == o)) for c, e, o in checks]); ck.to_csv(f"{OUT}/assertions.csv", index=False)
assert ck.passed.all(), ck[~ck.passed]
# hashes
hs = [dict(kind="input", item=k, path=v, sha256=sha(v)) for k, v in inputs.items() if os.path.exists(v)]
for f in sorted(glob.glob(f"{OUT}/**/*.*", recursive=True)):
    if f.endswith((".csv", ".png", ".svg")): hs.append(dict(kind="output", item=os.path.relpath(f, OUT), path=f, sha256=sha(f)))
pd.DataFrame(hs).to_csv(f"{OUT}/hashes.csv", index=False)
# comparison with reference outputs
rows = []
for f in sorted(glob.glob("outputs/**/*.csv", recursive=True)):
    rel = os.path.relpath(f, "outputs"); g = os.path.join(OUT, rel)
    if rel.startswith(("references", "data-inventory", "bastani-file-integrity")) or rel in ("assertions.csv", "hashes.csv", "reproduction-check.csv"): continue
    if not os.path.exists(g): rows.append(dict(file=rel, status="not produced by this workflow")); continue
    a, b = pd.read_csv(f), pd.read_csv(g)
    if a.shape != b.shape: rows.append(dict(file=rel, status=f"shape differs {a.shape} {b.shape}")); continue
    num = a.select_dtypes("number").columns.intersection(b.select_dtypes("number").columns)
    diff = float(np.nanmax(np.abs(a[num].values - b[num].values))) if len(num) else 0.0
    same_text = a.drop(columns=num).fillna("").astype(str).equals(b.drop(columns=num).fillna("").astype(str))
    rows.append(dict(file=rel, status="identical" if diff == 0 and same_text else ("numeric difference" if same_text else "text difference"), max_abs_numeric_difference=diff))
rep = pd.DataFrame(rows); rep.to_csv(f"{OUT}/reproduction-check.csv", index=False)
pd.DataFrame(log).to_csv(f"{OUT}/run-log.csv", index=False)
print("minutes", round((time.time() - t0) / 60, 1)); print(rep.status.value_counts().to_string()); print(ck.to_string())
