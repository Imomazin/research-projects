"""Round-two check: how many attack events and role blocks lie behind the HAI calibration attack windows.

Uses the frozen role assignment (L.prepare with the frozen seeds), so the windows are exactly those used by the
confirmatory runs. Writes Outputs/HAI Calibration Units.csv."""
import numpy as np, pandas as pd
from common import L, CONFIG, OUT

task = L.load_task("hai")
ev = task.events.reset_index(drop=True)
rows = []
for seed in range(1, 11):
    prep = L.prepare(task, seed, "sessions", clients=CONFIG["clients"], alpha=CONFIG["dirichlet_alpha"])
    cal = np.concatenate([c["rows"]["cal"] for c in prep.clients])
    te = np.concatenate([c["rows"]["test"] for c in prep.clients])
    y = task.y
    ca, cn = cal[y[cal] == 1], cal[y[cal] == 0]
    blocks = ev.loc[cal].assign(block=ev.loc[cal, "Window Index"] // 20)
    rows.append({"seed": seed, "cal_attack_windows": len(ca),
                 "cal_attack_events": ev.loc[ca].groupby(["Session", "Event ID"]).ngroups,
                 "cal_attack_blocks": blocks.loc[ca].groupby(["Session", "block"]).ngroups,
                 "cal_normal_windows": len(cn), "cal_blocks": blocks.groupby(["Session", "block"]).ngroups,
                 "test_attack": int((y[te] == 1).sum())})
D = pd.DataFrame(rows)
D.to_csv(OUT / "HAI Calibration Units.csv", index=False)
print(D.to_string(index=False))
print(D.describe().loc[["mean", "min", "max"]].round(1).to_string())
