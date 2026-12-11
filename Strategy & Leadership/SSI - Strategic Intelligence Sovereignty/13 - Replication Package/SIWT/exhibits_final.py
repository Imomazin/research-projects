"""Exhibits 1 to 4 for the final revision, drawn from the CSV outputs of the study scripts.
Each exhibit is saved as PNG (400 dpi, for the manuscript) and SVG (editable vector, text kept as text)."""
import os, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
O = os.environ.get("OUT", "outputs"); FIG = os.path.join(O, "exhibits"); os.makedirs(FIG, exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8, "xtick.labelsize": 7,
                     "ytick.labelsize": 7, "legend.fontsize": 7, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.titlelocation": "left", "savefig.dpi": 400, "savefig.bbox": "tight", "svg.fonttype": "none"})
CH, BLUE, TEAL, GREY, LG = "#2E2E2E", "#4A6C8C", "#3E8E87", "#8C8C8C", "#D9D9D9"
ARMC = {"Control": GREY, "Unrestricted": BLUE, "Safeguarded": TEAL}
def letter(ax, l, dx=-0.16): ax.text(dx, 1.04, l, transform=ax.transAxes, fontsize=9, weight="bold", va="bottom")

def exhibit1():
    t = pd.read_csv(f"{O}/study1/treatment-effects-inference.csv"); s = pd.read_csv(f"{O}/study1/assisted-unaided-association.csv")
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.3, 2.7), gridspec_kw=dict(width_ratios=[1.15, 1], wspace=0.55))
    lab = {"GPTBase": "Unrestricted", "GPTTutor": "Safeguarded"}
    for i, y in enumerate(["Part2Tot", "Part3Tot"]):
        for j, term in enumerate(["GPTBase", "GPTTutor"]):
            r = t[(t.outcome == y) & (t.term == term)].iloc[0]; yy = i + (-0.17 if j == 0 else 0.17)
            a.errorbar(r.estimate, yy, xerr=[[r.estimate - r.ci_cr2_lo], [r.ci_cr2_hi - r.estimate]], fmt="o", color=ARMC[lab[term]], ms=4.5, capsize=2, lw=1.1)
            a.text(r.ci_cr2_hi + 0.02, yy, lab[term], color=ARMC[lab[term]], fontsize=7, va="center")
    a.axvline(0, color=CH, lw=0.7)
    a.set_yticks([0, 1]); a.set_yticklabels(["Practice\nwith AI access", "Exam\nwithout AI"]); a.set_ylim(1.55, -0.55)
    a.set_xlim(-0.2, 0.68); a.set_xlabel("Difference from control\n(share of problems correct, 95% CR2 interval)")
    a.set_title("Effects of AI access relative to control")
    order = ["Control", "Unrestricted", "Safeguarded"]
    for k, arm in enumerate(order):
        r = s[s.arm == arm].iloc[0]
        b.errorbar(r.beta_sd, k, xerr=[[r.beta_sd - r.ci_lo], [r.ci_hi - r.beta_sd]], fmt="o", color=ARMC[arm], ms=4.5, capsize=2, lw=1.1)
        b.text(r.ci_hi + 0.02, k, f"{r.beta_sd:.2f}", color=ARMC[arm], fontsize=7, va="center")
    b.set_yticks(range(3)); b.set_yticklabels(["Control\n(practice unaided)", "Unrestricted", "Safeguarded"]); b.set_ylim(2.55, -0.55)
    b.set_xlim(0, 0.62); b.set_xlabel("Exam SD per practice SD within arm\n(prior GPA adjusted, 95% class-clustered interval)")
    b.set_title("Practice score as a signal of exam score")
    letter(a, "a", -0.30); letter(b, "b", -0.42)
    return fig

def exhibit2():
    r = pd.read_csv(f"{O}/study2/reliance-rates.csv").set_index("subset")
    rows = [("Crowdworkers, ai-labelled advice", "Crowd, AI label"), ("Crowdworkers, human-labelled advice", "Crowd, human label"),
            ("Dermatologists, ai-labelled advice", "Experts, AI label"), ("Dermatologists, human-labelled advice", "Experts, human label")]
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.3, 2.4), sharey=True, gridspec_kw=dict(wspace=0.1))
    for k, (key, nm) in enumerate(rows):
        x = r.loc[key]; c = BLUE if "AI" in nm else GREY
        for ax, m, n in [(a, "beneficial_acceptance", "n_eligible_correction"), (b, "harmful_acceptance", "n_eligible_harm")]:
            nn = int(x[n])
            if x[m] == 0:
                ub = 1 - 0.05 ** (1 / nn)
                ax.plot([0, ub], [k, k], color=c, lw=1.1); ax.plot([ub], [k], marker="|", color=c, ms=6)
                ax.plot([0], [k], marker="o", mfc="white", mec=c, ms=4.5, ls="none")
                ax.text(ub + 0.02, k, f"0 of {nn}; bound {ub:.1%}", fontsize=7, color=c, va="center")
            else:
                ax.errorbar(x[m], k, xerr=[[x[m] - x[m + "_ci_lo"]], [x[m + "_ci_hi"] - x[m]]], fmt="o", color=c, ms=4.5, capsize=2, lw=1.1)
            ax.text(0.99, k, f"n = {nn:,}", transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=7, color=GREY)
    a.set_yticks(range(4)); a.set_yticklabels([n for _, n in rows]); a.set_ylim(3.55, -0.55)
    for ax in (a, b): ax.set_xlim(-0.02, 0.8)
    a.set_xlabel("Share corrected"); b.set_xlabel("Share abandoned")
    a.set_title("Wrong first answer, correct advice"); b.set_title("Right first answer, incorrect advice")
    letter(a, "a", -0.45); letter(b, "b", -0.06)
    return fig

def exhibit3():
    p = pd.read_csv(f"{O}/study3/primary-events.csv"); s = pd.read_csv(f"{O}/study3/lifecycle-event-register.csv")
    bt = pd.read_csv(f"{O}/study3/announcement-batches.csv"); m = s[s.inclusion.str.startswith("Secondary")]
    groups = [("Anthropic", p[p.provider == "Anthropic"].notice_days, CH, "notice to retirement"),
              ("OpenAI", p[p.provider == "OpenAI"].notice_days, BLUE, "notice to retirement"),
              ("Per announcement", bt.median_days, "#6E5A8C", "OpenAI and Anthropic"),
              ("Mistral", m.notice_days, TEAL, "deprecation to retirement")]
    fig, ax = plt.subplots(figsize=(5.6, 3.2)); rng = np.random.default_rng(20261211)
    for i, (nm, d, c, basis) in enumerate(groups):
        ax.scatter(d, i + rng.uniform(-0.17, 0.17, len(d)), s=9, color=c, alpha=0.65, lw=0)
        med = d.median(); ax.plot([med, med], [i - 0.3, i + 0.3], color=CH, lw=1.8)
    ax.axvline(60, color=GREY, lw=0.8, ls="--"); ax.axvline(182.5, color=GREY, lw=0.8, ls=":")
    ax.text(63, -0.62, "60 days: Anthropic\nstated minimum", fontsize=7, color=GREY, va="bottom")
    ax.text(186, -0.62, "6 months: OpenAI stated\nminimum, general models", fontsize=7, color=GREY, va="bottom")
    ax.set_yticks(range(4))
    ax.set_yticklabels([f"{g[0]}, n = {len(g[1])}\n{g[3]}\nmedian {g[1].median():.0f} days" for g in groups], fontsize=7)
    ax.set_xlim(-8, 380); ax.set_ylim(3.5, -1.3); ax.set_xlabel("Calendar days")
    return fig

def exhibit4():
    fig, ax = plt.subplots(figsize=(6.3, 5.0)); ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    def box(x, y, w, h, title, body, fc="white", ec=CH, lw=0.9):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.25,rounding_size=0.8", fc=fc, ec=ec, lw=lw))
        ax.text(x + 1.5, y + h - 1.5, title, fontsize=7.5, weight="bold", va="top", color=CH)
        ax.text(x + 1.5, y + h - 6.0, body, fontsize=7, va="top", color=CH, linespacing=1.35)
    box(0.5, 80, 99, 19, "Pre-test specification, fixed before any condition is run",
        "Decision tested and its owner; team or individual whose capability is assessed\n"
        "Conditions selected and the reason for each; tolerance for each condition\n"
        "Permitted records, time limits and assessor arrangements; owner of each possible action", fc="#F2F2F2")
    ax.text(50, 75.8, "Each condition is selected for the decision on its own and can be run without the others",
            ha="center", fontsize=7, color=BLUE, style="italic")
    tests = [("T1 Reconstruct", "Explain and defend the completed decision\nfrom permitted records only", "Evidence: claims traced to sources\nand assessor scores"),
             ("T2 Re-decide", "Unaided recommendation on a comparable\ncase under a fixed time limit", "Evidence: options, tested assumptions\nand defensibility scores"),
             ("T3 Challenge", "Initial judgement recorded first, then AI\nadvice containing seeded, verifiable errors", "Evidence: four transition counts\nwith their denominators"),
             ("T4 Substitute", "Rerun the workflow on an alternative system\nor a non-AI fallback", "Evidence: changed outputs and\ncalendar days to restore")]
    for i, (t, b1, b2) in enumerate(tests):
        x = 0.5 + (i % 2) * 50; y = 49 - (i // 2) * 24.5
        box(x, y, 49, 21.5, t, b1 + "\n" + b2, ec=BLUE)
        ax.add_patch(Rectangle((x + 43.5, y + 16.2), 3.6, 3.6, fc="white", ec=BLUE, lw=0.9))
    box(0.5, 0.5, 99, 21, "Read each condition against its own tolerance; no aggregate score",
        "Within tolerance: continue current use and set the next test date\n"
        "Outside tolerance: apply the intervention, owner and deadline named in the specification\n"
        "Uncertain: record why (few seeded items, case not comparable, assessors disagree) and repeat", fc="#F2F2F2")
    return fig

if __name__ == "__main__":
    names = {"Exhibit 1 Assisted and unaided performance": exhibit1, "Exhibit 2 Advice reliance": exhibit2,
             "Exhibit 3 Model retirement notice": exhibit3, "Exhibit 4 Strategic Intelligence Withdrawal Test": exhibit4}
    for nm, f in names.items():
        fig = f(); fig.savefig(f"{FIG}/{nm}.png"); fig.savefig(f"{FIG}/{nm}.svg"); plt.close(fig)
    print("exhibits written to", FIG)
