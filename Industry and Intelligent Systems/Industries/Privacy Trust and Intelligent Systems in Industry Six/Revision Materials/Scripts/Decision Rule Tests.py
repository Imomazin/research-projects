"""Decision-rule boundary tests and an alarm-priority comparison on the frozen eps_C = 4 FedAvg policies."""
import json
import numpy as np, pandas as pd
from common import OUT
from core import counts, decide

def decide3(p, tl, th, rule):
    if rule == "alarm_priority":
        aa = p >= th; ap = (p < tl) & ~aa
        return ap, aa
    return decide(p, tl, th, rule)

# boundary tests: every rule, equal, separated and overlapping thresholds, scores on each threshold
tests = []
cases = {"separated": (0.3, 0.7), "equal": (0.5, 0.5), "overlap": (0.7, 0.3), "no pass region": (-np.inf, 0.7),
         "no alarm region": (0.3, np.inf)}
scores = np.array([0.0, 0.3, 0.5, 0.7, 1.0, np.nextafter(0.3, 0), np.nextafter(0.7, 1), 0.4, 0.6])
for name, (tl, th) in cases.items():
    for rule in ("pass_first", "conservative", "alarm_priority"):
        ap, aa = decide3(scores, tl, th, rule)
        esc = ~ap & ~aa
        ok_partition = bool(np.all(ap.astype(int) + aa.astype(int) + esc.astype(int) == 1))
        ok_pass = bool(np.all(scores[ap] < tl))          # every automatic pass lies in the certified pass region
        ok_alarm = bool(np.all(scores[aa] >= th))        # every automatic alarm lies in the certified alarm region
        tests.append({"case": name, "rule": rule, "t_low": tl, "t_high": th, "partition": ok_partition,
                      "pass_inside_pass_region": ok_pass, "alarm_inside_alarm_region": ok_alarm,
                      "decisions": "".join("P" if a else ("A" if b else "E") for a, b in zip(ap, aa))})
T = pd.DataFrame(tests)
assert T[["partition", "pass_inside_pass_region", "alarm_inside_alarm_region"]].all().all()
# specific boundary expectations under the conservative rule
c = T[(T.case == "equal") & (T.rule == "conservative")].decisions.item()
assert c[1] == "P" and c[2] == "A" and c[3] == "A"   # 0.3 < 0.5 passes; a score equal to t passes neither test of pass and alarms
# frozen policies: recompute with all three rules
A = pd.read_csv(OUT / "Frozen Policy Audit.csv")
from common import fedavg_scores
rows = []
for (ds, de, s, m), g in A[A.rule == "pass_first"].groupby(["dataset", "design", "seed", "method"]):
    tl, th = g.t_low.item(), g.t_high.item()
    if not tl > th:
        continue
    obj = fedavg_scores(ds, de, s); p, y = obj["test_scores"], obj["test_labels"]
    for rule in ("pass_first", "conservative", "alarm_priority"):
        ap, aa = decide3(p, tl, th, rule)
        pos, neg = y == 1, y == 0
        rows.append({"dataset": ds, "design": de, "seed": s, "method": m, "rule": rule, "t_low": tl, "t_high": th,
                     "n_pos": int(pos.sum()), "n_neg": int(neg.sum()), "misses": int((ap & pos).sum()),
                     "false_alarms": int((aa & neg).sum()), "auto": int((ap | aa).sum()), "n": len(y),
                     "overlap": int(((p < tl) & (p >= th)).sum())})
R = pd.DataFrame(rows)
S = R.groupby(["dataset", "method", "rule"]).agg(runs=("seed", "nunique"), misses=("misses", "sum"), n_pos=("n_pos", "sum"),
        fa=("false_alarms", "sum"), n_neg=("n_neg", "sum"), auto=("auto", "sum"), n=("n", "sum"), overlap=("overlap", "sum")).reset_index()
S["miss_rate"] = S.misses / S.n_pos; S["fa_rate"] = S.fa / S.n_neg; S["automation"] = S.auto / S.n; S["overlap_share"] = S.overlap / S.n
T.to_csv(OUT / "Decision Rule Boundary Tests.csv", index=False)
S.to_csv(OUT / "Decision Rule Comparison.csv", index=False)
print(T[T.case.isin(["equal", "overlap"])].to_string())
print(S[S.dataset == "iot"].round(5).to_string())
print(S[S.dataset != "iot"].round(5).to_string())
