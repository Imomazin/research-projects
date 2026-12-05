"""R2-C2 revision-stage membership inference with class counts, bootstrap intervals and a stronger attack.

Members: training rows of the federation. Non-members: held-out test rows. Loss-threshold attack (frozen
attack) and a reference-calibrated loss attack (difficulty calibration): score = loss under a reference model
trained without privacy on the calibration rows (disjoint from members and non-members) minus loss under the
target model. Rare-class results use every fault record available, without subsampling."""
import numpy as np, pandas as pd
from sklearn.metrics import roc_auc_score, roc_curve
from common import L, R, CONFIG, OUT

def auc_ci(lab, s, rng, B=2000):
    a = roc_auc_score(lab, s)
    pos, neg = s[lab == 1], s[lab == 0]
    boots = []
    for _ in range(B):
        pb, nb = rng.choice(pos, len(pos)), rng.choice(neg, len(neg))
        boots.append(roc_auc_score(np.r_[np.ones(len(pb)), np.zeros(len(nb))], np.r_[pb, nb]))
    return a, np.percentile(boots, 2.5), np.percentile(boots, 97.5)

rows = []
for ds, de in [("maintenance", "simulated"), ("semiconductor", "simulated"), ("bosch", "machines"), ("hai", "sessions")]:
    task = L.load_task(ds); hp = R.tuned().get(ds, {})
    for s in range(1, 11):
        prep = L.prepare(task, s, de, clients=CONFIG["clients"], alpha=CONFIG["dirichlet_alpha"])
        d = prep.clients[0]["Xtr"].shape[1]
        Xm, ym = R.pooled(prep, "tr"); Xc, yc = R.pooled(prep, "cal"); Xn, yn = prep.Xte, prep.yte
        models = {"central": L.train_central(Xm, ym, R.make_cfg(task, "central", hp), d, 1, s)}
        models["fedavg"], _ = L.federated_train(prep.clients, R.make_cfg(task, "fedavg", hp), d, 1, s)
        for e in (4.0, 1.0):
            models[f"dp eps {e:g}"], _ = L.federated_train(prep.clients, R.make_cfg(task, "dp", hp, target_epsilon=e, secure=True), d, 1, s)
        ref = L.train_central(Xc, yc, R.make_cfg(task, "central", hp), d, 1, s + 500)
        lref_m, lref_n = L.per_example_loss(ref, Xm, ym, "binary"), L.per_example_loss(ref, Xn, yn, "binary")
        rng = np.random.default_rng(1000 + s)
        for name, m in models.items():
            lm, ln = L.per_example_loss(m, Xm, ym, "binary"), L.per_example_loss(m, Xn, yn, "binary")
            for attack, sm, sn in (("loss threshold", -lm, -ln), ("reference calibrated", lref_m - lm, lref_n - ln)):
                k = min(len(sm), len(sn)); im = rng.choice(len(sm), k, replace=False); inn = rng.choice(len(sn), k, replace=False)
                lab = np.r_[np.ones(k), np.zeros(k)]; sc = np.r_[sm[im], sn[inn]]
                a, lo, hi = auc_ci(lab, sc, rng, 500)
                fpr, tpr, _ = roc_curve(lab, sc)
                fm, fn = ym == 1, yn == 1
                lab2 = np.r_[np.ones(fm.sum()), np.zeros(fn.sum())]; sc2 = np.r_[sm[fm], sn[fn]]
                a2, lo2, hi2 = auc_ci(lab2, sc2, rng, 2000) if fm.sum() >= 2 and fn.sum() >= 2 else (np.nan,) * 3
                rows.append({"dataset": ds, "design": de, "seed": s, "model": name, "attack": attack, "pairs": k,
                             "auc": a, "auc_lo": lo, "auc_hi": hi, "advantage": float(np.max(tpr - fpr)),
                             "tpr_at_1pct_fpr": float(np.interp(0.01, fpr, tpr)),
                             "member_faults": int(fm.sum()), "nonmember_faults": int(fn.sum()),
                             "auc_rare": a2, "auc_rare_lo": lo2, "auc_rare_hi": hi2})
        print(ds, s, flush=True)
df = pd.DataFrame(rows); df.to_csv(OUT / "Membership Inference Revision.csv", index=False)
g = df.groupby(["dataset", "model", "attack"]).agg(auc=("auc", "mean"), auc_rare=("auc_rare", "mean"),
    rare_lo_median=("auc_rare_lo", "median"), rare_hi_median=("auc_rare_hi", "median"),
    member_faults=("member_faults", "median"), nonmember_faults=("nonmember_faults", "median"),
    tpr1=("tpr_at_1pct_fpr", "mean"), adv=("advantage", "mean"))
g.to_csv(OUT / "Membership Inference Revision Summary.csv"); print(g.round(3).to_string())
