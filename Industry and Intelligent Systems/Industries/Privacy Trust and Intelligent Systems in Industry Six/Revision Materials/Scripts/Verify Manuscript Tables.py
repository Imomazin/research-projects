"""Compare the printed cells of Tables A3 to A6 in a manuscript .docx with the values regenerated from raw outputs.

Usage: python "Verify Manuscript Tables.py" <manuscript.docx> [label]. Run "Make Revision Tables.py" first.
Writes Outputs/Table Verification <label>.csv with one line per compared cell."""
import sys, zipfile, re
import pandas as pd
from lxml import etree
from common import OUT

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
def w(t): return f"{{{W}}}{t}"
def text(el):
    return "".join((t.text or "") for t in el.iter(w("t"))).strip()

def tables_after(doc, prefixes):
    root = etree.fromstring(zipfile.ZipFile(doc).read("word/document.xml"))
    body = root.find(w("body")); found, want = {}, None
    for el in body:
        if el.tag == w("p"):
            s = text(el)
            for p in prefixes:
                if s.startswith(p + "."):
                    want = p
        elif el.tag == w("tbl") and want:
            found[want] = [[text(c) for c in r.iter(w("tc"))] for r in el.iter(w("tr"))]
            want = None
    return found

doc = sys.argv[1]; label = sys.argv[2] if len(sys.argv) > 2 else "manuscript"
T = OUT / "Tables"
M = tables_after(doc, ["Table A3", "Table A4", "Table A5", "Table A6"])
rows = []
def check(table, key, column, printed, expected):
    norm = lambda s: re.sub(r"\s+", " ", str(s)).replace("−", "-").strip()
    rows.append({"table": table, "row": key, "column": column, "printed": printed, "regenerated": expected,
                 "agrees": norm(printed) == norm(expected)})

a3 = pd.read_csv(T / "Table A3.csv", dtype=str)
cols = ["miss_exceedance", "fa_exceedance", "automation", "paired_automation", "runs_fewer_more"]
for r in M["Table A3"][1:]:
    e = a3[a3.eps_c == r[0]]
    for c, v in zip(cols, r[1:6]):
        check("A3", r[0], c, v, e[c].item())

a4 = pd.read_csv(T / "Table A4.csv", dtype=str)
for r in M["Table A4"][1:]:
    e = a4[(a4.task == r[0]) & (a4.site == r[1])].iloc[0]
    for c, v in zip(["runs", "faults", "missed", "miss_rate", "fa_rate", "escalated", "runs_without_test_faults",
                     "worst_run_miss"], r[2:10]):
        check("A4", f"{r[0]} | {r[1]}", c, v.replace(",", ""), e[c])

a5 = pd.read_csv(T / "Table A5.csv")
h2 = pd.read_csv(T / "Table A5 H2 Counts.csv", index_col=0)
from decimal import Decimal, ROUND_HALF_UP
def pct(v, d=1):
    """Percentage rounded half up from the exact share (shares are ratios of integer counts)."""
    q = Decimal(repr(round(100 * float(v), 9))).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
    return f"{q}%"
def a5row(ds, de, m):
    return a5[(a5.dataset == ds) & (a5.design == de) & (a5.method == m)].iloc[0]
for r in M["Table A5"][1:]:
    name = r[0]
    if name.startswith("RT-IoT, PARC"):
        x = a5row("iot", "simulated", "proposed")
        check("A5", name, "runs", r[1], f"{int(x.runs_overlap)} of {int(x.runs)}")
        check("A5", name, "miss", r[3], f"6.5% / {pct(x.miss_conservative, 2)} (FedAvg)")
    elif name.startswith("RT-IoT, exact"):
        x = a5row("iot", "simulated", "nonprivate_ltt")
        check("A5", name, "runs", r[1], f"{int(x.runs_overlap)} of {int(x.runs)}")
    elif name.startswith("RT-IoT, uncorrected"):
        x = a5row("iot", "simulated", "ucb_without_noise")
        check("A5", name, "runs", r[1], f"{int(x.runs_overlap)} of {int(x.runs)}")
    elif name.startswith("RT-IoT, private"):
        x, y = a5row("iot", "simulated", "plugin"), a5row("iot", "simulated", "nonprivate_plugin")
        check("A5", name, "runs", r[1], f"{int(x.runs_overlap)} / {int(y.runs_overlap)} of {int(x.runs)}")
        check("A5", name, "miss", r[3], f"{pct(x.miss_pass_first)} / {pct(x.miss_conservative, 2)} (FedAvg, private)")
        check("A5", name, "automation", r[4], f"{pct(x.auto_pass_first, 0)} / {pct(x.auto_conservative)}")
    elif name.startswith("Bosch later"):
        x, y = a5row("bosch", "time holdout", "plugin"), a5row("bosch", "time holdout", "nonprivate_plugin")
        check("A5", name, "runs", r[1], f"{int(x.runs_overlap)} / {int(y.runs_overlap)} of {int(x.runs)}")
        check("A5", name, "miss", r[3], f"{pct(x.miss_pass_first)} / {pct(x.miss_conservative)} (FedAvg, private)")
        check("A5", name, "automation", r[4], f"{pct(x.auto_pass_first)} / {pct(x.auto_conservative)}")
    elif name.startswith("Bosch two"):
        x, y = a5row("bosch", "machine holdout", "plugin"), a5row("bosch", "machine holdout", "nonprivate_plugin")
        check("A5", name, "runs", r[1], f"{int(x.runs_overlap)} / {int(y.runs_overlap)} of {int(x.runs)}")
        check("A5", name, "miss", r[3], f"{pct(x.miss_pass_first)} / {pct(x.miss_conservative)} (FedAvg, private)")
        check("A5", name, "automation", r[4], f"{pct(x.auto_pass_first)} / {pct(x.auto_conservative)}")
check("A5", "H2 plug-in exceedances", "pass-first / conservative", "39 / 38",
      f"{int(h2.loc['plugin', 'pass_first'])} / {int(h2.loc['plugin', 'conservative'])}")

a6 = pd.read_csv(T / "Table A6.csv")
dsmap = {"Bosch machines": "bosch", "HAI sessions": "hai", "SECOM": "semiconductor", "AI4I": "maintenance"}
def g(eps, ds, var, dfn, col):
    return a6[(a6.eps_c == eps) & (a6.dataset == ds) & (a6.variant == var) & (a6.defence == dfn)][col].item()
f6 = lambda v: "100%" if pct(v) == "100.0%" else pct(v)
for r in M["Table A6"][1:]:
    task, variant = r[0], r[1]
    eps = 1.0 if "ε" in task else 4.0
    ds = dsmap[task.split(",")[0]]
    if variant == "Honest":
        vs = ["honest"]
    elif variant.startswith("Move own"):
        vs = ["bounded move 1"]
    else:
        vs = [f"unbounded deflate {k}" for k in re.findall(r"\d+", variant.split("low")[0].replace("Remove", ""))]
    exp = [" / ".join(f6(g(eps, ds, v, "none", c)) for v in vs) for c in
           ("pass_region_certified", "pooled_miss", "repetitions_above_miss_target")]
    exp.append(" / ".join(f6(g(eps, ds, v, "clip at zero", "repetitions_above_miss_target")) for v in vs))
    for c, p, e in zip(["pass region certified", "pooled miss", "repetitions above target", "with clipping"], r[2:6], exp):
        check("A6", f"{task} | {variant}", c, p, e)
V = pd.DataFrame(rows)
V.to_csv(OUT / f"Table Verification {label}.csv", index=False)
print(V.agrees.value_counts().to_string()); print(V[~V.agrees].to_string())
