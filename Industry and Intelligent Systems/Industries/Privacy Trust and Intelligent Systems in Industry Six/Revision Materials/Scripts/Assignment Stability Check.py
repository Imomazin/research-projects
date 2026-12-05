"""Round-two check: do the frozen seeded client and role assignments stay fixed for other records when one record
is removed?

The privacy argument of Proposition 2 couples neighbouring datasets so that every record other than the added or
removed one keeps its client and role. This script applies the frozen L.prepare with each confirmatory seed to the
full data and to the data without one record (the first record of the federation), and counts the remaining
federation records whose client or role differs. No model is trained. Writes Outputs/Assignment Stability Check.csv."""
import copy
import numpy as np, pandas as pd
from common import L, CONFIG, OUT

def assignments(task, seed, design):
    p = L.prepare(task, seed, design, clients=CONFIG["clients"], alpha=CONFIG["dirichlet_alpha"])
    n = len(task.y); own = np.full(n, -1); role = np.full(n, -1)
    for k, c in enumerate(p.clients):
        for r, name in enumerate(("train", "cal", "test")):
            own[c["rows"][name]] = k; role[c["rows"][name]] = r
    return own, role

def without(task, i):
    keep = np.ones(len(task.y), bool); keep[i] = False
    t = copy.copy(task)
    t.X = task.X.iloc[keep].reset_index(drop=True); t.y = np.asarray(task.y)[keep]
    for a in ("natural_clients", "periods", "sessions", "time_index"):
        v = getattr(task, a)
        if v is not None: setattr(t, a, np.asarray(v)[keep])
    return t, keep

rows = []
for dataset, designs in CONFIG["designs"].items():
    task = L.load_task(dataset)
    for design in designs:
        for seed in (range(1, 6) if dataset == "iot" else range(1, 11)):
            o0, r0 = assignments(task, seed, design)
            i = int(np.flatnonzero(o0 >= 0)[0])
            t1, keep = without(task, i)
            o1, r1 = assignments(t1, seed, design)
            fed = o0[keep] >= 0
            rows.append({"dataset": dataset, "design": design, "seed": seed, "removed_row": i,
                         "federation_records": int(fed.sum()),
                         "client_changed": int((o0[keep][fed] != o1[fed]).sum()),
                         "role_changed": int((r0[keep][fed] != r1[fed]).sum()),
                         "either_changed": int(((o0[keep][fed] != o1[fed]) | (r0[keep][fed] != r1[fed])).sum())})
            print(rows[-1], flush=True)
D = pd.DataFrame(rows)
D.to_csv(OUT / "Assignment Stability Check.csv", index=False)
S = D.groupby(["dataset", "design"]).agg(records=("federation_records", "mean"), runs=("seed", "size"),
                                         runs_changed=("either_changed", lambda v: int((v > 0).sum())),
                                         min_changed=("either_changed", "min"), max_changed=("either_changed", "max"))
print(S.to_string())
