"""Rebuild the controlled-analysis candidate counts from code and seeds. No model is trained.
Usage: python supplementary_checks/counts/reconstruct_counts.py inputs/taiwan.xls """
import sys, pathlib, numpy as np, pandas as pd
from sklearn.model_selection import train_test_split
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H.parents[1] / "revision"))
import legacy_controlled as ce
X, y, li = ce.load(sys.argv[1]); rows = []
for s in range(17286, 17386):
    cl, Xte, yte, lt, ed = ce.base_split(X, y, li, s); cl = ce.severe(cl, np.random.RandomState(s))
    my = np.concatenate([c["y"] for c in cl]); ms = np.concatenate([c["seg"] for c in cl])
    st = np.clip(np.searchsorted(ed[1:-1], lt, side="right"), 0, 4)
    _, ev = train_test_split(np.arange(len(yte)), test_size=.5, stratify=yte, random_state=s); rate = yte.mean()
    for k in (0, 1):
        a, b = (my == k).sum(), (yte[ev] == k).sum(); q = min(int(round(3000 * (rate if k else 1 - rate))), a, b)
        rows.append((s, "outcome", -1, k, a, b, q, q))
    for g in range(5):
        for k in (0, 1):
            a, b = ((my == k) & (ms == g)).sum(), ((yte[ev] == k) & (st[ev] == g)).sum(); q = min(a, b, 300)
            rows.append((s, "segment_outcome", g, k, a, b, q, q))
ref = pd.read_csv(H / "controlled_matching_counts_reconstructed.csv"); new = pd.DataFrame(rows, columns=ref.columns)
key = ["seed", "match", "segment", "outcome"]
assert (new.set_index(key).sort_index() == ref.set_index(key).sort_index()).all().all(); print(len(new), "rows match")
