"""Figure source: Supplementary Figure Empirical Evidence. Design preserved from the submitted manuscript; content amendments dated 29 November 2026."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from figstyle import *
OUTDIR = pathlib.Path("results/revision/figures")
import pandas as pd, numpy as np, json
R = "repo/research-projects/Project Intelligence/results/"
fig, axs = plt.subplots(2, 2, figsize=(7.1, 5.6), gridspec_kw=dict(hspace=0.62, wspace=0.62, left=0.075, right=0.985, top=0.93, bottom=0.09))
def tag(ax, s, title):
    ax.text(-0.13, 1.1, s, transform=ax.transAxes, fontsize=9.5, fontweight="bold", va="bottom")
    ax.text(-0.04, 1.1, title, transform=ax.transAxes, fontsize=8.6, fontweight="bold", va="bottom")
for ax in axs.flat:
    ax.spines[["top", "right"]].set_visible(False); ax.tick_params(labelsize=7.2, length=2.5, width=0.6)
# (a) discrimination
ax = axs[0, 0]; tag(ax, "a", "Discrimination by decision point (test cohort)")
models = [("B1", "B1 lagged rating", MID, "^"), ("B2", "B2 ratings and delivery", STEEL, "s"), ("I", "I integrated signals", INK, "o"), ("Triage rule", "Rules-based triage", TEAL, "D")]
for k, dp in enumerate(["D1", "D2"]):
    d = pd.read_csv(R + f"primary {dp}/Model Performance.csv").set_index("model")
    for j, (m, lab, c, mk) in enumerate(models):
        x = k + (j - 1.5) * 0.17; r = d.loc[m]
        ax.errorbar(x, r.auroc, yerr=[[r.auroc - r.auroc_lo], [r.auroc_hi - r.auroc]], fmt=mk, color=c, ms=4.2, lw=0.9, capsize=2, label=lab if k == 0 else None, mfc=c if m != "Triage rule" else "white")
ax.axhline(0.5, color=MID, lw=0.6, ls=":"); ax.text(1.45, 0.505, "chance", fontsize=6.5, color=MID, ha="right", va="bottom")
ax.set_xticks([0, 1]); ax.set_xticklabels(["D1 mid-implementation\n749 projects, 132 events", "D2 12 months before closing\n724 projects, 122 events"], fontsize=6.9)
ax.set_ylabel("AUROC (95% project bootstrap CI)", fontsize=7.4); ax.set_ylim(0.48, 0.82); ax.set_xlim(-0.5, 1.5)
ax.legend(frameon=False, fontsize=6.4, loc="upper left", ncol=2, handletextpad=0.3, columnspacing=0.8)
ax.annotate("I − B2 = +0.012\ncountry CI −0.022 to 0.040", xy=(-0.12, 0.712), fontsize=6.4, ha="center", color=INK)
ax.annotate("I − B2 = +0.034\ncountry CI 0.010 to 0.057", xy=(1.0, 0.605), fontsize=6.4, ha="center", color=INK)
# (b) cumulative incidence
ax = axs[0, 1]; tag(ax, "b", "From first warning to first restructuring")
a = pd.read_csv(R + "response timing/Cumulative Incidence Restructuring.csv"); b = pd.read_csv(R + "response timing/Cumulative Incidence Closure.csv")
ax.fill_between(a.months, 0, a.iloc[:, 1] * 100, step="post", color=SOFTSTEEL, alpha=0.9, lw=0)
ax.step(a.months, a.iloc[:, 1] * 100, where="post", color=STEEL, lw=1.2, label="Restructuring disclosed")
ax.step(b.months, b.iloc[:, 1] * 100, where="post", color=INK, lw=1.0, ls="--", label="Closed without restructuring")
for m_, v in [(12, 28.3), (24, 50.4), (36, 65.1)]:
    ax.plot([m_, m_], [0, v], color=MID, lw=0.5, ls=":"); ax.plot(m_, v, "o", color=STEEL, ms=3)
    ax.text(m_ + 1, v - 6, f"{v:.1f}%", fontsize=6.6, color=STEEL)
ax.set_xlim(0, 84); ax.set_ylim(0, 100); ax.set_xticks([0, 12, 24, 36, 48, 60, 72, 84])
ax.set_xlabel("Months since first documented warning", fontsize=7.4); ax.set_ylabel("Cumulative incidence (%)", fontsize=7.4)
ax.legend(frameon=False, fontsize=6.6, loc="center right"); ax.text(2, 95, "Descriptive cohort: 2,031 warned projects,\nevaluated or not; median 17.3 months\namong the 1,537 restructured", fontsize=6.3, ha="left", va="top", color="#4A4A4A")
# (c) capacity
ax = axs[1, 0]; tag(ax, "c", "Who gets reviewed at fixed capacity")
pol = [("Triage rule", "Rules-based triage", TEAL, "D"), ("I", "Integrated ranking", INK, "o"), ("B2", "B2 ranking", STEEL, "s")]
for k, dp in enumerate(["D1", "D2"]):
    c = pd.read_csv(R + f"primary {dp}/Capacity Simulation.csv")
    for j, (p, lab, col, mk) in enumerate(pol):
        s = c[c.policy == p].sort_values("capacity_share"); x = np.array([0, 1, 2]) + k * 3.6 + (j - 1) * 0.22
        ax.errorbar(x, s.recall * 100, yerr=[(s.recall - s.recall_lo) * 100, (s.recall_hi - s.recall) * 100], fmt=mk + "-", color=col, ms=3.6, lw=0.8, capsize=1.6,
                    mfc="white" if p == "Triage rule" else col, label=lab if k == 0 else None)
ax.set_xticks([0, 1, 2, 3.6, 4.6, 5.6]); ax.set_xticklabels(["10%", "20%\nD1 mid-implementation", "30%", "10%", "20%\nD2 12 months before closing", "30%"], fontsize=6.9)
ax.set_xlabel("Review capacity, share of active test portfolio", fontsize=7.2)
ax.set_ylim(0, 80); ax.set_ylabel("Unsatisfactory projects captured (%)", fontsize=7.4); ax.axvline(2.8, color=LIGHT, lw=0.8)
for k in range(2):
    for j, f in enumerate([10, 20, 30]):
        x0 = j + k * 3.6; ax.plot([x0 - 0.33, x0 + 0.33], [f, f], color=MID, lw=0.9, ls=(0, (2, 1.2)), label="Random allocation" if (k == 0 and j == 0) else None)
ax.legend(frameon=False, fontsize=6.4, loc="upper left")
# (d) forest plot
ax = axs[1, 1]; tag(ax, "d", "Early restructuring and the IEG outcome")
L = pd.read_csv(R + "response timing/Landmark Associations.csv").set_index("model")
rows = [("Adjusted L=6", "Within 6 months", INK), ("Adjusted L=12", "Within 12 months (primary)", INK), ("Adjusted L=18", "Within 18 months", INK),
        ("Adjusted L=12 threshold U", "Severe warnings, exploratory (n = 146)", TEAL), ("Interaction with GE L=12", "× govt effectiveness (P3)", STEEL), ("GE main effect L=12", "Govt effectiveness per SD", STEEL)]
for i, (k, lab, col) in enumerate(rows):
    y = len(rows) - i; r = L.loc[k]
    ax.plot([r.or_lo, r.or_hi], [y, y], color=col, lw=1.1); ax.plot(r.odds_ratio, y, "s" if i < 4 else "o", color=col, ms=4.2, mfc=col if "primary" in lab else "white" if i == 3 else col)
    ax.text(-0.03, y, lab, fontsize=6.6, va="center", ha="right", color=col, transform=ax.get_yaxis_transform())
    ax.text(11.5, y, f"{r.odds_ratio:.2f} ({r.or_lo:.2f}–{r.or_hi:.2f})", fontsize=6.4, va="center", ha="right", color=col)
ax.axvline(1, color=MID, lw=0.6, ls=":"); ax.set_xscale("log"); ax.set_xlim(0.04, 12); ax.set_ylim(0.3, len(rows) + 0.7)
ax.set_xticks([0.1, 0.25, 0.5, 1, 2, 4]); ax.set_xticklabels(["0.1", "0.25", "0.5", "1", "2", "4"], fontsize=6.9); ax.set_yticks([]); ax.spines["left"].set_visible(False)
ax.set_xlabel("Adjusted odds ratio of an unsatisfactory outcome (95% CI)", fontsize=7.2)
fig.savefig(OUTDIR / "Figure 2 Empirical Evidence.png", dpi=400)
