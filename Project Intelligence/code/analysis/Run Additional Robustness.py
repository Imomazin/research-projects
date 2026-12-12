"""Remaining pre-specified robustness checks (Frozen Protocol v1.0):
region-held-out validation of B2 against I at D1 and D2; ordinal outcome Y2 with a
proportional-odds model and the ordinal concordance index; WGI regulatory quality in place
of government effectiveness for H2 and H3; agreement between Y1 and Y3; Holm adjustment.

Run: python "code/analysis/Run Additional Robustness.py"
"""
import importlib.util, json
from pathlib import Path
import numpy as np, pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from lifelines.utils import concordance_index
from sklearn.metrics import roc_auc_score
from statsmodels.miscmodels.ordinal_model import OrderedModel

P = Path(__file__).resolve().parents[2]
OUT = P / "results" / "robustness"; OUT.mkdir(parents=True, exist_ok=True)
def load_mod(name):
    spec = importlib.util.spec_from_file_location(name.replace(" ", ""), P / "code" / "analysis" / f"{name}.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
pm = load_mod("Run Prediction Models"); rt = load_mod("Run Response Timing")

def region_holdout(dp):
    F = pd.read_csv(P / "datasets" / "processed" / f"Features {dp}.csv"); F = F[F.y1.notna()]
    rows = []
    for reg in sorted(F.ieg_region.dropna().unique()):
        tr, te = F[F.ieg_region != reg], F[F.ieg_region == reg]
        if te.y1.sum() < 10: continue
        r = {"decision": dp, "held_out_region": reg, "n_test": len(te), "events_test": int(te.y1.sum())}
        for k in ["B2", "I"]:
            num, cat = pm.SETS[k]; cat = [c for c in cat if c != "ieg_region"]
            m, _ = pm.fit_logit(tr, tr.y1.astype(int), num, cat); r[f"auroc_{k}"] = roc_auc_score(te.y1, m.predict_proba(te)[:, 1])
        r["auroc_triage"] = roc_auc_score(te.y1, pm.triage_rank(te.reset_index(drop=True)))
        rows.append(r)
    return rows

def ordinal(dp):
    F = pd.read_csv(P / "datasets" / "processed" / f"Features {dp}.csv"); F = F[F.y2.notna()]
    tr, te = F[F.split == "train"], F[F.split == "test"]; out = {"decision": dp}
    for k in ["B2", "I"]:
        num = pm.SETS[k][0]
        med = tr[num].median(); Xtr = tr[num].fillna(med); Xte = te[num].fillna(med)
        mu, sd = Xtr.mean(), Xtr.std().replace(0, 1); Xtr = (Xtr - mu) / sd; Xte = (Xte - mu) / sd
        mod = OrderedModel(tr.y2.astype(int), Xtr, distr="logit").fit(method="bfgs", disp=False, maxiter=2000)
        lin = Xte.values @ mod.params[:len(num)].values
        out[f"ordinal_cindex_{k}"] = concordance_index(te.y2, lin)
    return out

def h2_with_rq():
    m, pan, ev = rt.load(); m = m.copy(); m["wgi_ge"] = m["wgi_rq"]
    t, meta, _ = rt.landmark(m, pan, ev, L=12); t["model"] = t.model.str.replace("GE", "RQ"); return t

def main():
    rh = pd.DataFrame(region_holdout("D1") + region_holdout("D2")); rh.to_csv(OUT / "Region Held Out Validation.csv", index=False)
    od = pd.DataFrame([ordinal("D1"), ordinal("D2")]); od.to_csv(OUT / "Ordinal Outcome Concordance.csv", index=False)
    rq = h2_with_rq(); rq.to_csv(OUT / "Landmark With Regulatory Quality.csv", index=False)
    F = pd.read_csv(P / "datasets" / "processed" / "Features D1.csv")
    agree = {"projects": int(F.y1.notna().sum()), "y1_equals_y3": float((F.y1 == F.y3)[F.y1.notna() & F.y3.notna()].mean())}
    # Holm adjustment across the four primary tests
    prim = {"H1 I vs B2 AUROC at D1 (one-sided)": pd.read_csv(P / "results" / "primary D1" / "Paired AUROC Differences.csv").set_index("comparison").loc["I minus B2", "p_one_sided"],
            "H2 early restructuring L=12 (adjusted)": pd.read_csv(P / "results" / "response timing" / "Landmark Associations.csv").set_index("model").loc["Adjusted L=12", "p_value"],
            "H3 interaction with GE L=12": pd.read_csv(P / "results" / "response timing" / "Landmark Associations.csv").set_index("model").loc["Interaction with GE L=12", "p_value"],
            "H4 recall at 20% capacity I vs triage (one-sided)": json.loads((P / "results" / "primary D1" / "Run Manifest.json").read_text())["capacity_test"]["p_one_sided"]}
    order = sorted(prim.items(), key=lambda x: x[1]); k = len(order); adj, running = {}, 0
    for i, (h, p) in enumerate(order):
        running = max(running, min(1.0, (k - i) * p)); adj[h] = running
    holm = pd.DataFrame([{"hypothesis": h, "p_raw": p, "p_holm": adj[h], "supported_at_0.05": adj[h] < 0.05} for h, p in prim.items()])
    holm.to_csv(OUT / "Primary Hypotheses Holm.csv", index=False)
    (OUT / "Outcome Agreement.json").write_text(json.dumps(agree, indent=1))
    print(rh.round(3).to_string()); print(od.round(3).to_string()); print(rq.round(3).to_string()); print(agree); print(holm.to_string())

if __name__ == "__main__":
    main()
