"""Figures 1-4 for the Strategic Superintelligence manuscript.

Usage: python ssi-final-figures.py <analysis output folder> <figure folder>
Figures 3 and 4 are drawn only from files written by ssi-final-analysis.py.
Files carry no author metadata so that the anonymised manuscript stays anonymous.
"""
from __future__ import annotations

import pathlib
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle  # noqa: E402

IN = pathlib.Path(sys.argv[1])
OUT = pathlib.Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
CHAR, STEEL, TEAL, GREY, LIGHT = "#2B2B2B", "#3B5B7A", "#3F8A86", "#7A7A7A", "#F2F3F5"
FONT = "Inter" if any(f.name == "Inter" for f in font_manager.fontManager.ttflist) else "DejaVu Sans"
plt.rcParams.update({"font.family": FONT, "svg.fonttype": "none", "pdf.fonttype": 42, "text.color": CHAR,
                     "axes.edgecolor": CHAR, "axes.labelcolor": CHAR, "xtick.color": CHAR, "ytick.color": CHAR})


def save(fig, stem):
    kw = dict(facecolor="white", bbox_inches="tight", pad_inches=0.12)
    fig.savefig(OUT / f"{stem}.png", dpi=400, metadata={"Software": None}, **kw)
    fig.savefig(OUT / f"{stem}.svg", metadata={"Creator": None, "Date": None}, **kw)
    plt.close(fig)


def box(ax, x, y, w, h, title, sub, edge=STEEL, fill="white", lw=1.3, ls="-"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="square,pad=0", lw=lw, ec=edge, fc=fill, ls=ls, zorder=3))
    ax.text(x + w / 2, y + h - 0.16, title, ha="center", va="top", fontsize=9.2, weight="bold", zorder=4)
    ax.text(x + w / 2, y + h - 0.50, sub, ha="center", va="top", fontsize=7.3, color=CHAR, zorder=4, linespacing=1.35)


def arrow(ax, a, b, color=CHAR, lw=1.2, ls="-", rad=0.0, ms=10):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=ms, lw=lw, color=color, linestyle=ls,
                                 connectionstyle=f"arc3,rad={rad}", zorder=5, shrinkA=0, shrinkB=0))


# ------------------------------------------------------------------ Figure 1
fig, ax = plt.subplots(figsize=(10.4, 7.0))
ax.set_xlim(0, 14.3)
ax.set_ylim(-0.2, 9.4)
ax.axis("off")
W, Hh, Y = 2.75, 1.75, 4.6
xs = [0.3, 3.95, 7.6, 11.25]
titles = ["Intelligence capability", "Strategic judgement", "Strategic commitment", "Strategic recalibration"]
subs = ["Turning data into validated\nevidence for strategic choices", "Deciding which evidence\nmatters and what to do",
        "Allocating or withdrawing\nconsequential resources", "Maintaining, scaling, pausing,\nredirecting or terminating"]
for x, t, sb in zip(xs, titles, subs):
    ax.add_patch(Rectangle((x, Y), W, Hh, lw=1.4, ec=STEEL, fc="white", zorder=3))
    ax.text(x + W / 2, Y + Hh - 0.18, t, ha="center", va="top", fontsize=9.0, weight="bold", zorder=4)
    ax.text(x + W / 2, Y + Hh - 0.62, sb, ha="center", va="top", fontsize=7.4, zorder=4, linespacing=1.35)
for i in range(3):
    arrow(ax, (xs[i] + W + 0.04, Y + Hh / 2), (xs[i + 1] - 0.04, Y + Hh / 2), lw=1.5)
ax.text(7.15, Y + Hh + 0.12, "SSI: a higher-order capability constituted by four component capabilities (P5: complementarity, strongest for irreversible commitments)",
        ha="center", va="bottom", fontsize=7.3, color=STEEL, weight="bold")
# frontier band
ax.add_patch(Rectangle((0.3, 8.45), 13.7, 0.7, fc=LIGHT, ec=GREY, lw=0.8))
ax.text(7.15, 8.8, "Analytical frontier: AI-enabled analysis improves quickly and becomes accessible to rivals on similar terms", ha="center", va="center", fontsize=7.6)
arrow(ax, (1.675, 8.45), (1.675, Y + Hh + 0.5), color=GREY)
# M1 constraint migration
ax.annotate("", xy=(xs[3] + W / 2, 7.25), xytext=(xs[0] + W / 2 + 0.4, 7.25),
            arrowprops=dict(arrowstyle="-|>", color=STEEL, lw=1.6))
ax.text(7.9, 7.4, "M1  Constraint migration (P1): the binding constraint moves from intelligence toward judgement,\nauthority, commitment and recalibration; fails where proprietary data or compute keep analysis scarce",
        ha="center", va="bottom", fontsize=7.0, color=STEEL, linespacing=1.3)
# M2 amplification between intelligence and judgement
ax.text((xs[0] + W + xs[1]) / 2, Y - 0.25, "M2  Constraint amplification (P2):\nmore output congests fixed\ndecision capacity", ha="center", va="top", fontsize=6.9, color=STEEL, linespacing=1.25)
# M3 at commitment
ax.text(xs[2] + W / 2, Y - 0.25, "M3  Commitment divergence (P3):\nsimilar access, different allocations;\ndepends on effective authority\nand independent challenge", ha="center", va="top", fontsize=6.9, color=STEEL, linespacing=1.25)
# M4 feedback loop
fy_ = 2.55
xr = xs[3] + W / 2
ax.plot([xr, xr], [Y, fy_], color=TEAL, lw=1.2, ls="--")
ax.plot([xs[0] + W / 2, xr], [fy_, fy_], color=TEAL, lw=1.2, ls="--")
arrow(ax, (xs[0] + W / 2, fy_), (xs[0] + W / 2, Y - 0.03), color=TEAL, ls="--", lw=1.2)
ax.text(5.6, fy_ + 0.12, "M4  Recalibration asymmetry (P4): review runs slower than the frontier;\nquality is judged by the fit between evidence and response", ha="center", va="bottom", fontsize=6.9, color=TEAL, linespacing=1.25)
ax.text(xs[0] + W / 2 + 0.1, fy_ - 0.12, "Feedback: new evidence on the premises of commitments", ha="left", va="top", fontsize=6.6, color=TEAL)
# boundary conditions
ax.add_patch(Rectangle((0.3, 1.45), 13.7, 0.55, fc="white", ec=GREY, lw=0.8, ls="--"))
ax.text(7.15, 1.725, "Boundary conditions and moderators: comparability of analytical access; reversibility of commitments; allocation of decision rights; environmental velocity",
        ha="center", va="center", fontsize=6.9)
# empirical indicators row
ax.add_patch(Rectangle((0.3, -0.05), 13.7, 1.2, fc=LIGHT, ec="none"))
ax.text(0.45, 1.08, "Indicators used in this study (partial; none measures SSI)", ha="left", va="top", fontsize=6.9, weight="bold", color=GREY)
ind = ["AI-related disclosure in annual\nreports (communication)", "Not observed", "Capital expenditure and R&D\nintensity; their dispersion", "Not observed; cases only"]
for x, t in zip(xs, ind):
    ax.text(x + W / 2, 0.42, t, ha="center", va="center", fontsize=6.8, color=CHAR, linespacing=1.25)
save(fig, "Figure 1")

# ------------------------------------------------------------------ Figure 2
fig, ax = plt.subplots(figsize=(10.2, 5.9))
ax.set_xlim(-1.6, 15.2)
ax.set_ylim(-0.7, 7.6)
ax.axis("off")
gx, gy, cw, ch = 1.9, 1.2, 1.45, 1.35
levels_y = ["1 Analytic-\npredictive", "2 Intervention-\noriented", "3 Counterfactual-\nextrapolative", "4 Model-\ngenerative"]
levels_x = ["Analyst", "Associate", "Unit\nmanager", "CEO"]
for i in range(4):
    for k in range(4):
        fill = "#E3EAF1" if (i + k) <= 3 else "white"
        ax.add_patch(Rectangle((gx + i * cw, gy + k * ch), cw, ch, fc=fill, ec=CHAR, lw=0.7))
for i, t in enumerate(levels_x):
    ax.text(gx + i * cw + cw / 2, gy - 0.15, t, ha="center", va="top", fontsize=7.4, linespacing=1.1)
for k, t in enumerate(levels_y):
    ax.text(gx - 0.12, gy + k * ch + ch / 2, t, ha="right", va="center", fontsize=7.2, linespacing=1.15)
ax.text(gx + 2 * cw, 0.35, "Delegation ladder: discretion granted to AI", ha="center", fontsize=8.0)
ax.text(-1.55, gy + 2 * ch, "Causal ladder of strategic tasks", rotation=90, ha="left", va="center", fontsize=8.0)
ax.text(gx + 2 * cw, gy + 4 * ch + 0.2, "Illustrative adaptation of the dual-ladder framework", ha="center", va="bottom", fontsize=8.4, weight="bold")
ax.text(gx + 2 * cw, -0.15, "Shaded: combinations where verifiable feedback, bounded downside, specifiable\nobjectives and assignable accountability make delegation more likely (illustrative)",
        fontsize=6.5, color=GREY, ha="center", va="top", linespacing=1.2)
sx = 9.3
ax.text(sx + 2.85, gy + 4 * ch + 0.2, "Organisational conversion (SSI)", ha="center", va="bottom", fontsize=8.4, weight="bold", color=STEEL)
comps = [("Intelligence capability", "validates outputs as evidence"), ("Strategic judgement", "weighs evidence against goals"),
         ("Strategic commitment", "moves or withdraws resources"), ("Strategic recalibration", "revises or maintains commitments")]
bh = 4 * ch / 4
for j, (t, sb) in enumerate(comps):
    yy = gy + 4 * ch - (j + 1) * bh
    ax.add_patch(Rectangle((sx, yy + 0.07), 3.3, bh - 0.14, fc="white", ec=STEEL, lw=1.2))
    ax.text(sx + 1.65, yy + bh / 2 + 0.14, t, ha="center", va="center", fontsize=7.6, weight="bold")
    ax.text(sx + 1.65, yy + bh / 2 - 0.2, sb, ha="center", va="center", fontsize=6.8)
    if j < 3:
        arrow(ax, (sx + 1.65, yy + 0.07), (sx + 1.65, yy - 0.07), color=CHAR, lw=1.0, ms=7)
ax.text(sx + 1.65, gy - 0.15, "Distinct but interdependent components;\ncomplementarity is conditional (P5)", ha="center", va="top", fontsize=6.6, color=STEEL, linespacing=1.2)
mx = sx + 3.5
ax.add_patch(Rectangle((mx, gy + 0.07), 2.25, 4 * ch - 0.14, fc=LIGHT, ec=GREY, lw=0.8, ls="--"))
ax.text(mx + 1.125, gy + 4 * ch - 0.2, "Moderators", ha="center", va="top", fontsize=7.4, weight="bold", color=GREY)
ax.text(mx + 1.125, gy + 4 * ch - 0.6, "Comparability of\nanalytical access\n\nDecision authority\nand challenge\n\nRedeployability and\nreversibility\n\nReview criteria set\nbefore commitment", ha="center", va="top", fontsize=6.7, linespacing=1.22)
arrow(ax, (gx + 4 * cw + 0.08, gy + 2 * ch), (sx - 0.08, gy + 2 * ch), color=GREY, lw=1.1)
ax.text((gx + 4 * cw + sx) / 2, gy + 2 * ch + 0.15, "Outputs and\nretained human\ndecisions", ha="center", va="bottom", fontsize=6.5, color=GREY, linespacing=1.15)
save(fig, "Figure 2")

# ------------------------------------------------------------------ Figure 3
mt = pd.read_csv(IN / "matched-firms-fy2022-fy2025.csv")
sp = pd.read_csv(IN / "matched-firms-rank-correlations.csv").iloc[0]
dsp = pd.read_csv(IN / "capex-intensity-dispersion.csv")
import json as _json
dsp_firms = _json.loads((IN / "validation-results.json").read_text()).get("disp_change_by_firm_pp", {}).keys()
dsp_firms = list(dsp_firms)
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.4, 4.9), gridspec_kw={"width_ratios": [1.35, 1]})
ax.axhline(0, color=CHAR, lw=0.7)
ax.axvline(0, color=CHAR, lw=0.7)
for yv, lab in ((2, "+2 pp"), (5, "+5 pp"), (-2, "−2 pp"), (-5, "−5 pp")):
    ax.axhline(yv, color=GREY, lw=0.6, ls=(0, (3, 3)))
    ax.text(9.35, yv + 0.25, lab, fontsize=7, color=GREY, va="bottom", ha="right")
ax.scatter(mt["d_broad"], mt["d_capex_pp"], s=24, color=STEEL, zorder=3, edgecolor="white", lw=0.5)
near = {"KODK": (-0.55, 3.4), "NOW": (-0.75, -4.2), "UBER": (0.35, -5.6), "AVGO": (1.15, -6.4), "PLTR": (1.95, -5.2),
        "ADBE": (2.6, -3.6), "TSLA": (1.75, 3.6), "AMD": (2.65, 4.4), "AAPL": (3.45, 2.6)}
off = {"ORCL": (6, -2), "MSFT": (6, -2), "AMZN": (-8, 6), "INTC": (6, -3), "IBM": (6, -3)}
for r in mt.itertuples():
    if r.ticker in near:
        ax.annotate(r.ticker, (r.d_broad, r.d_capex_pp), xytext=near[r.ticker], textcoords="data", fontsize=7,
                    arrowprops=dict(arrowstyle="-", color=GREY, lw=0.5, shrinkA=1, shrinkB=3))
    else:
        dx, dy = off.get(r.ticker, (5, 3))
        ax.annotate(r.ticker, (r.d_broad, r.d_capex_pp), xytext=(dx, dy), textcoords="offset points", fontsize=7)
ax.set_xlabel("Change in broad AI-related disclosure, FY2022 to FY2025\n(matches per 10,000 words)", fontsize=8)
ax.set_ylabel("Change in capital expenditure intensity,\nFY2022 to FY2025 (percentage points of revenue)", fontsize=8)
ax.set_xlim(-2.2, 9.4)
ax.set_ylim(-13.5, 34)
ax.tick_params(labelsize=7.5)
ax.set_title("(a) Matched firms (n = 14)", fontsize=8.6, loc="left")
up, dn = int((mt["d_capex_pp"] > 0).sum()), int((mt["d_capex_pp"] < 0).sum())
up2, dn2 = int((mt["d_capex_pp"] > 2).sum()), int((mt["d_capex_pp"] < -2).sum())
ax.text(-2.0, 33.5, f"Capex intensity rose in {up} and fell in {dn} firms; above +2 pp: {up2}; below −2 pp: {dn2}\nSpearman rho = {sp['rho']:.2f}; permutation p = {sp['perm_p']:.2f}; bootstrap 95% interval {sp['boot_lo']:.2f} to {sp['boot_hi']:.2f}".replace("-0.", "−0."),
        fontsize=7, va="top", linespacing=1.4)
bx.fill_between(dsp["fy"], dsp["p25_pct"], dsp["p75_pct"], color="#DCE4EC", lw=0, label="Interquartile range")
bx.plot(dsp["fy"], dsp["median_pct"], color=STEEL, lw=1.6, marker="o", ms=3.5, label="Median")
bx.plot(dsp["fy"], dsp["sd_pp"], color=TEAL, lw=1.3, ls="--", marker="s", ms=3, label="Standard deviation (pp), 19 firms")
_p = pd.read_csv(IN / "sec-firm-year-panel-corrected.csv")
_bal = [t for t in dsp_firms if t not in {"MSFT", "GOOGL", "META", "AMZN", "ORCL"}]
_sd = _p[_p["ticker"].isin(_bal) & _p["fy"].between(2017, 2025)].groupby("fy")["capex_int"].std(ddof=1) * 100
bx.plot(_sd.index, _sd.values, color=GREY, lw=1.2, ls=":", marker="^", ms=3, label="Standard deviation (pp), excluding five cloud and platform firms")
bx.set_xticks(dsp["fy"])
bx.tick_params(labelsize=7.5)
bx.set_xlabel("Fiscal year", fontsize=8)
bx.set_ylabel("Capital expenditure intensity (% of revenue)", fontsize=8)
bx.set_title(f"(b) Dispersion across a balanced panel (n = {int(dsp['firms'].iloc[0])})", fontsize=8.6, loc="left")
bx.legend(fontsize=7, frameon=False, loc="upper left")
for a_ in (ax, bx):
    for s_ in ("top", "right"):
        a_.spines[s_].set_visible(False)
fig.tight_layout(w_pad=2.5)
save(fig, "Figure 3")

# ------------------------------------------------------------------ Figure 4
pr = pd.read_csv(IN / "fe-principal-estimates.csv")
rb = pd.read_csv(IN / "fe-robustness.csv")
cv3 = pd.read_csv(IN / "fe-cv3-jackknife.csv")
wv = pd.read_csv(IN / "fe-wild-bootstrap-verified.csv")
outs = [("capex_int_chg_next", "capex_int_chg_2y", "(a) Change in capex intensity"),
        ("op_margin_next", "op_margin_2y", "(b) Operating margin"),
        ("rev_growth_next", "rev_growth_2y", "(c) Revenue growth")]
order = ["Principal: CR1, t(G−1)", "Principal: wild-cluster bootstrap", "Principal: CV3 jackknife", "Core terms only", "Broad excluding generative AI",
         "log(1 + broad)", "Excluding five hyperscalers", "Prior outcome level and size", "Outcome winsorised at 5th/95th pct.",
         "FY2026 outcomes included", "Calendar-year mapping", "Two-year horizon (t+2)", "Publication-aligned (t+1 to t+2)"]
specs = ["Core terms only", "Broad excluding generative AI", "log(1 + broad)", "Excluding five hyperscalers", "Prior outcome level and size",
         "Outcome winsorised at 5th/95th percentiles", "FY2026 outcomes included", "Calendar-year mapping of both sides", "Two-year horizon (t+2)"]
pa = pd.read_csv(IN / "fe-publication-aligned.csv")
PA = {"capex_int_chg_next": 0, "op_margin_next": 1, "rev_growth_next": 2}
fig, axes = plt.subplots(1, 3, figsize=(7.6, 6.0), sharey=True)
for ax, (y1, y2, lab) in zip(axes, outs):
    p = pr[pr["outcome"] == y1].iloc[0]
    c3 = cv3[cv3["outcome"] == y1].iloc[0]
    w_ = wv[wv["outcome"] == y1].iloc[0]
    rows = [(p["coef"], p["ci_lo"], p["ci_hi"], p["n"], p["firms"]), (w_["coef"], w_["wild_lo"], w_["wild_hi"], w_["n"], w_["firms"]),
            (c3["coef"], c3["ci_lo"], c3["ci_hi"], p["n"], p["firms"])]
    for spec in specs:
        yy = y2 if spec.startswith("Two-year") else y1
        r = rb[(rb["spec"] == spec) & (rb["outcome"] == yy)].iloc[0]
        rows.append((r["coef"], r["ci_lo"], r["ci_hi"], r["n"], r["firms"]))
    q = pa.iloc[PA[y1]]
    rows.append((q["coef"], q["cr1_lo"], q["cr1_hi"], q["n"], q["firms"]))
    xmax = max(hi for _, _, hi, _, _ in rows) * 100
    for i, (b, lo, hi, nn, gg) in enumerate(rows):
        yv = len(rows) - 1 - i
        col = STEEL if i < 3 else GREY
        ax.plot([lo * 100, hi * 100], [yv, yv], color=col, lw=1.3)
        ax.plot(b * 100, yv, "o", color=col, ms=4.0, mec="white", mew=0.5)
        ax.text(1.02, yv, f"{int(nn)}/{int(gg)}", transform=ax.get_yaxis_transform(), fontsize=7.0, va="center", ha="left", color=GREY)
    ax.axvline(0, color=CHAR, lw=0.7)
    ax.axhline(len(rows) - 3.5, color="#D5D8DC", lw=0.6)
    ax.set_title(lab, fontsize=8.6, loc="left")
    ax.tick_params(labelsize=8.0)
    ax.set_xlabel("pp per 1 pooled SD", fontsize=8.0)
    for s_ in ("top", "right"):
        ax.spines[s_].set_visible(False)
axes[0].set_yticks(range(len(order)))
axes[0].set_yticklabels(order[::-1], fontsize=8.0)
axes[2].text(1.02, len(order) - 0.3, "n/G", transform=axes[2].get_yaxis_transform(), fontsize=6.3, ha="left", va="bottom", color=GREY)
fig.tight_layout(w_pad=2.2)
save(fig, "Figure 4")
print("figures written")
