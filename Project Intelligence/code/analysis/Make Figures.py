"""Publication figures from versioned result tables. Each figure is saved as SVG (editable
vector) and PNG at 300 dpi. Palette: charcoal, steel blue and light grey with line styles
and markers so every figure reads in greyscale.

Run: python "code/analysis/Make Figures.py"
"""
import json
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

P = Path(__file__).resolve().parents[2]
R = P / "results"; OUT = R / "figures"; OUT.mkdir(parents=True, exist_ok=True)
INK, BLUE, GREY = "#2B2B2B", "#3E6A8A", "#A6A6A6"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": INK, "axes.labelcolor": INK,
                     "xtick.color": INK, "ytick.color": INK, "axes.spines.top": False, "axes.spines.right": False,
                     "savefig.facecolor": "white", "figure.facecolor": "white"})
SRC = "Source: World Bank Documents & Reports ISRs, IEG ratings (DS00053); authors' analysis."

def save(fig, name):
    fig.savefig(OUT / f"{name}.svg", bbox_inches="tight"); fig.savefig(OUT / f"{name}.png", dpi=300, bbox_inches="tight"); plt.close(fig)

def sample_flow():
    f = pd.read_csv(P / "datasets" / "processed" / "Eligibility Flow.csv")
    keep = f[f.step.str.contains("Projects in Projects API|With first|First evaluation|Investment Project|Approved FY2011|Complete public|Approval and original|D1: projects open|D1: training|D1: test")]
    fig, ax = plt.subplots(figsize=(6.2, 0.48 * len(keep) + 0.6)); ax.axis("off")
    for i, (_, r) in enumerate(keep.iterrows()):
        y = len(keep) - i
        ax.add_patch(plt.Rectangle((0.02, y - 0.38), 0.72, 0.76, fill=False, edgecolor=INK, lw=0.8))
        lab = r.step.replace("D1: projects open at decision point with at least one disclosed ISR", "Open at mid-implementation point, one or more ISRs disclosed").replace("D1: training projects", "Training cohort (approved FY2011 to FY2015)").replace("D1: test projects", "Test cohort (approved FY2016 or later)")
        ax.text(0.04, y, lab, va="center", fontsize=8.5, color=INK)
        ax.text(0.71, y, f"{int(r['count']):,}", va="center", ha="right", fontsize=9, color=INK, weight="bold")
        if i < len(keep) - 1: ax.annotate("", xy=(0.38, y - 0.4), xytext=(0.38, y - 0.6), arrowprops=dict(arrowstyle="<-", color=GREY, lw=0.8))
    ax.set_xlim(0, 0.8); ax.set_ylim(0.4, len(keep) + 0.6)
    ax.set_title("Sample flow for the primary cohort (C1) and the D1 prediction sample", loc="left", fontsize=10, color=INK)
    fig.text(0.02, 0.0, SRC + " Snapshot 29 November 2026.", fontsize=7, color=INK)
    save(fig, "Sample Flow")

def ratings_by_year():
    d = pd.read_csv(R / "descriptives" / "ISR Coverage And Ratings By Year.csv"); d = d[(d.year >= 2011) & (d.year <= 2026)]
    fig, ax = plt.subplots(figsize=(6.2, 3.2))
    ax.plot(d.year, d.share_warning * 100, color=INK, marker="o", ms=3.5, label="ISRs with PDO or IP at Moderately Unsatisfactory or worse")
    ax.plot(d.year, d.share_risk_high_or_substantial * 100, color=BLUE, ls="--", marker="s", ms=3.5, label="ISRs with overall risk Substantial or High")
    ax.set_ylabel("Share of ISRs disclosed in year (%)"); ax.set_xlabel("Calendar year of ISR disclosure"); ax.set_ylim(0, None)
    ax.legend(frameon=False, fontsize=8, loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=1); ax.set_title("Warning and risk signals in public ISRs, 2011 to 2026", loc="left", fontsize=10)
    fig.text(0.0, -0.2, SRC + " 2026 is a partial year.", fontsize=7); save(fig, "Warning Signals By Year")

def cumulative_incidence():
    a = pd.read_csv(R / "response timing" / "Cumulative Incidence Restructuring.csv"); b = pd.read_csv(R / "response timing" / "Cumulative Incidence Closure.csv")
    fig, ax = plt.subplots(figsize=(6.2, 3.2))
    ax.step(a.months, a.iloc[:, 1] * 100, where="post", color=INK, label="Restructuring disclosed")
    ax.step(b.months, b.iloc[:, 1] * 100, where="post", color=BLUE, ls="--", label="Closed without restructuring (competing event)")
    ax.set_xlim(0, 84); ax.set_ylim(0, 100); ax.set_xlabel("Months since first documented warning"); ax.set_ylabel("Cumulative incidence (%)")
    ax.legend(frameon=False, fontsize=8); ax.set_title("From first warning to first restructuring (C2, approvals FY2011 onwards)", loc="left", fontsize=10)
    fig.text(0.0, -0.04, SRC + " Aalen-Johansen estimator; ongoing projects censored at 29 November 2026.", fontsize=7); save(fig, "Warning To Restructuring")

def calibration(folder="primary D1"):
    c = pd.read_csv(R / folder / "Calibration Bins.csv")
    fig, ax = plt.subplots(figsize=(3.6, 3.4))
    ax.plot([0, 1], [0, 1], color=GREY, lw=0.8, ls=":")
    for k, col, ls, mk in [("B1", GREY, "-", "^"), ("B2", BLUE, "--", "s"), ("I", INK, "-", "o")]:
        s = c[c.model == k]; ax.plot(s.mean_predicted, s.observed, color=col, ls=ls, marker=mk, ms=3.5, label={"B1": "B1 lagged rating", "B2": "B2 ratings and delivery", "I": "I integrated"}[k])
    m = max(c.mean_predicted.max(), c.observed.max()) * 1.05
    ax.set_xlim(0, m); ax.set_ylim(0, m); ax.set_xlabel("Mean predicted probability (decile)"); ax.set_ylabel("Observed unsatisfactory share")
    ax.legend(frameon=False, fontsize=7.5); ax.set_title("Calibration, test cohort (approvals FY2016+)", loc="left", fontsize=9.5)
    save(fig, "Calibration D1")

def decision_curve(folder="primary D1"):
    d = pd.read_csv(R / folder / "Decision Curve.csv"); d = d[(d.threshold >= 0.05) & (d.threshold <= 0.5)]
    fig, ax = plt.subplots(figsize=(5.2, 3.2))
    ax.plot(d.threshold, d.treat_all, color=GREY, ls=":", label="Review all projects")
    ax.plot(d.threshold, d.treat_none, color=GREY, lw=0.8, label="Review none")
    ax.plot(d.threshold, d.B2, color=BLUE, ls="--", label="B2 ratings and delivery")
    ax.plot(d.threshold, d.I, color=INK, label="I integrated")
    lo = min(0, d[["B2", "I"]].min().min()) - 0.01; ax.set_ylim(lo, max(d.treat_all.max(), d.I.max()) + 0.02)
    ax.set_xlabel("Risk threshold for escalating a project to review"); ax.set_ylabel("Net benefit (per project)")
    ax.legend(frameon=False, fontsize=7.5); ax.set_title("Decision curve at the mid-implementation decision point", loc="left", fontsize=9.5)
    save(fig, "Decision Curve D1")

def capacity(folder="primary D1"):
    c = pd.read_csv(R / folder / "Capacity Simulation.csv")
    fig, ax = plt.subplots(figsize=(5.2, 3.2)); w = 0.25; x = np.arange(3)
    for j, (k, col, hatch, lab) in enumerate([("Triage rule", "white", "///", "Rules-based triage"), ("B2", GREY, "", "B2 ranking"), ("I", INK, "", "Integrated ranking")]):
        s = c[c.policy == k].sort_values("capacity_share")
        ax.bar(x + (j - 1) * w, s.recall * 100, w, color=col, edgecolor=INK, hatch=hatch, lw=0.7, label=lab,
               yerr=[(s.recall - s.recall_lo) * 100, (s.recall_hi - s.recall) * 100], error_kw=dict(lw=0.7, capsize=2, ecolor=INK))
    ax.set_xticks(x); ax.set_xticklabels(["10%", "20%", "30%"]); ax.set_xlabel("Review capacity (share of active portfolio at decision point)")
    ax.set_ylabel("Unsatisfactory-outcome projects captured (%)"); ax.legend(frameon=False, fontsize=7.5)
    ax.set_title("Fixed-capacity portfolio review: who gets reviewed", loc="left", fontsize=9.5)
    fig.text(0.0, -0.05, "Hypothetical review policy on the test cohort; 95% bootstrap intervals. Not realised benefits.", fontsize=7); save(fig, "Capacity Simulation D1")

if __name__ == "__main__":
    for f in [sample_flow, ratings_by_year, cumulative_incidence, calibration, decision_curve, capacity]:
        try: f(); print("ok", f.__name__)
        except Exception as ex: print("skipped", f.__name__, repr(ex))
