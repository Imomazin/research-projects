"""Controlled C2 candidate-selection analysis with the corrected client boundary rule.

A credit limit equal to a quintile boundary goes to the lower-limit client, as in the
main experiment. Everything else follows revision/legacy_controlled.py: the same 100
seeds (17286 to 17385), training settings, candidate pools and order of random draws.
--boundary right runs the earlier rule, for comparison with the archived results.

Usage, from the reproducibility folder:
  python corrected_boundary/run_corrected_boundary.py inputs/taiwan.xls --boundary left --out OUTPUT_FOLDER
"""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ.setdefault(v, "1")
import argparse, functools, multiprocessing, pathlib, sys
import numpy as np, pandas as pd
from scipy import stats
from scipy.special import expit
from sklearn.model_selection import train_test_split
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "revision"))
import legacy_controlled as lc

SEEDS = range(17286, 17386)
TREATMENTS = ("D0", "D0C", "D2")
X = y = li = None

def one_seed(s, side):
    tr, te = train_test_split(np.arange(len(y)), test_size=0.2, stratify=y, random_state=s)
    mu, sd = X[tr].mean(0), X[tr].std(0); sd[sd == 0] = 1.0
    Xtr, Xte, yte = (X[tr] - mu) / sd, (X[te] - mu) / sd, y[te]
    inner = np.unique(np.quantile(X[tr, li], np.linspace(0, 1, 6)))[1:-1]
    place = lambda lim: np.searchsorted(inner, lim, side=side)
    b, seg_te = place(X[tr, li]), place(X[te, li])
    clients = lc.severe([dict(X=Xtr[b == c], y=y[tr][b == c], limit=X[tr, li][b == c], seg=b[b == c]) for c in range(5)], np.random.RandomState(s))
    mX, my, ms = (np.concatenate([c[k] for c in clients]) for k in ("X", "y", "seg"))
    ref, ev = train_test_split(np.arange(len(yte)), test_size=0.5, stratify=yte, random_state=s)
    rate = yte.mean(); rows, counts = [], []
    for t in TREATMENTS:
        score = lambda w, A, lab: lc.loss_score(expit(A @ w[:-1] + w[-1]), lab)
        w = lc.train(clients, X.shape[1], t, np.random.RandomState(s + 1))
        sm, sn = score(w, mX, my), score(w, Xte, yte)
        r = np.random.RandomState(s + 2)
        mi, ni = r.choice(len(my), 3000, replace=False), r.choice(ev, 3000, replace=False)
        chosen = {"unmatched": (mi, ni)}
        def match(name, groups):
            M, N = [], []
            for g, k, a, bb, quota in groups:
                n = min(quota, len(a), len(bb))
                M.append(r.choice(a, n, replace=False)); N.append(r.choice(bb, n, replace=False))
                if t == "D2": counts.append(dict(seed=s, match=name, segment=g, outcome=k, members_before=len(a), nonmembers_before=len(bb), quota=quota, members_after=n, nonmembers_after=n))
            chosen[name] = np.concatenate(M), np.concatenate(N)
        evs = np.sort(ev)
        match("outcome", [(0, k, np.flatnonzero(my == k), evs[yte[evs] == k], int(round(3000 * (rate if k else 1 - rate)))) for k in (0, 1)])
        match("joint", [(g + 1, k, np.flatnonzero((ms == g) & (my == k)), evs[(seg_te[evs] == g) & (yte[evs] == k)], 300) for g in range(5) for k in (0, 1)])
        adv = {k: lc.adv_and_tpr(sm[a], sn[c]) + (len(a), len(c)) for k, (a, c) in chosen.items()}
        wr = lc.train([dict(X=Xte[ref], y=yte[ref])], X.shape[1], t, np.random.RandomState(s + 3))
        adv["reference_gap_unmatched"] = lc.adv_and_tpr(sm[mi] - score(wr, mX[mi], my[mi]), sn[ni] - score(wr, Xte[ni], yte[ni])) + (3000, 3000)
        for k, (a, tpr, nm, nn) in adv.items():
            rows.append(dict(seed=s, treatment=t, selection=k, advantage=a, tpr_at_1pct_fpr=tpr, members=nm, nonmembers=nn))
    return rows, counts

def interval(v):
    v = np.asarray(v, float); h = stats.t.ppf(.975, len(v) - 1) * v.std(ddof=1) / np.sqrt(len(v))
    return dict(n_seeds=len(v), mean=v.mean(), ci_low=v.mean() - h, ci_high=v.mean() + h)

def main():
    global X, y, li
    p = argparse.ArgumentParser(); p.add_argument("data"); p.add_argument("--boundary", choices=("left", "right"), default="left"); p.add_argument("--out", required=True)
    a = p.parse_args(); X, y, li = lc.load(a.data); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    with multiprocessing.get_context("fork").Pool() as pool: res = pool.map(functools.partial(one_seed, side=a.boundary), SEEDS, chunksize=1)
    d = pd.DataFrame([x for r, _ in res for x in r]); c = pd.DataFrame([x for _, k in res for x in k])
    w = d.pivot(index="seed", columns=["treatment", "selection"], values="advantage"); S = []
    for t in TREATMENTS:
        for k in ("unmatched", "outcome", "joint", "reference_gap_unmatched"): S.append(dict(treatment=t, quantity=k, **interval(w[t][k])))
        for k in ("outcome", "joint"): S.append(dict(treatment=t, quantity=f"unmatched minus {k}", **interval(w[t]["unmatched"] - w[t][k])))
    d.to_csv(out / "seed_results.csv", index=False); c.to_csv(out / "group_counts_by_seed.csv", index=False)
    pd.DataFrame(S).to_csv(out / "summary.csv", index=False)
    c.groupby(["match", "segment", "outcome"])[["members_before", "nonmembers_before", "quota", "members_after", "nonmembers_after"]].mean().round(2).reset_index().to_csv(out / "group_counts_mean.csv", index=False)
    print(pd.DataFrame(S).round(4).to_string(index=False)); print(d.groupby("selection")[["members", "nonmembers"]].agg(["mean", "min", "max"]).round(2).to_string())

if __name__ == "__main__": main()
