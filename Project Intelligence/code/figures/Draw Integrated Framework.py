"""Figure source: Integrated Framework. Design preserved from the submitted manuscript; content amendments dated 29 November 2026."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from figstyle import *
OUTDIR = pathlib.Path(__file__).resolve().parents[2] / "results" / "figures"
import numpy as np
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Wedge, Circle, Arc
fig = plt.figure(figsize=(7.1, 7.1)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off"); ax.set_aspect("equal")
C = (50, 51)
def t(x, y, s, size=7, w="normal", c=INK, ha="center", va="center", style="normal", z=6, rot=0):
    ax.text(x, y, s, fontsize=size, fontweight=w, color=c, ha=ha, va=va, style=style, zorder=z, linespacing=1.12, rotation=rot)
def box(x, y, w, h, fc, ec=INK, lw=0.7, r=1.4, ls="-", z=3):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=fc, ec=ec, lw=lw, ls=ls, zorder=z))
def pol(r, ang):
    a = np.deg2rad(ang); return C[0] + r * np.cos(a), C[1] + r * np.sin(a)
# outer conditioning context ring
ax.add_patch(Circle(C, 47.5, fc="none", ec=MID, lw=0.7, ls=(0, (3, 2)), zorder=1))
ax.add_patch(Circle(C, 47.5, fc=PALE, ec="none", zorder=0))
# process cycle ring (clockwise arcs between stage panels)
R = 30.5
for a0, a1 in [(78, 12), (-12, -78), (-102, -168), (168, 102)]:
    ax.add_patch(Arc(C, 2 * R, 2 * R, theta1=min(a0, a1), theta2=max(a0, a1), color=STEEL, lw=2.4, zorder=2))
    x, y = pol(R, a1); x0, y0 = pol(R, a1 + 4)
    ax.add_patch(FancyArrowPatch((x0, y0), (x, y), arrowstyle="-|>,head_length=1.1,head_width=0.75", color=STEEL, lw=0, zorder=3))
# domain ring
domains = [("Strategic", "obs0"), ("Predictive", "obs2"), ("Execution", "obs2"), ("Value", "obs1"), ("Adaptive", "obs2"), ("Ecosystem", "obs2")]
style = {"obs2": dict(fc=SOFTSTEEL, ec=STEEL, ls="-", hatch=None), "obs1": dict(fc="white", ec=STEEL, ls="-", hatch="////"), "obs0": dict(fc="white", ec=MID, ls=(0, (2, 1.5)), hatch=None)}
for i, (name, st) in enumerate(domains):
    a_mid = 90 - i * 60; a0, a1 = a_mid - 29, a_mid + 29
    s = style[st]
    w = Wedge(C, 21, a0, a1, width=9.5, fc=s["fc"], ec=s["ec"], lw=0.8, ls=s["ls"], zorder=4, hatch=s["hatch"])
    if s["hatch"]: plt.rcParams["hatch.color"] = SOFTSTEEL; plt.rcParams["hatch.linewidth"] = 0.6
    ax.add_patch(w)
    x, y = pol(16.3, a_mid)
    ax.add_patch(FancyBboxPatch((x - 5.6, y - 1.7), 11.2, 3.4, boxstyle="round,pad=0,rounding_size=0.8", fc="white", ec="none", alpha=0.85, zorder=5)) if s["hatch"] else None
    t(x, y, name, 7.3, "bold", INK if st != "obs0" else MID, z=6)
# core
ax.add_patch(Circle(C, 11, fc=INK, ec="none", zorder=5))
t(C[0], C[1] + 3.2, "Project", 8.6, "bold", "white"); t(C[0], C[1] + 0.2, "Intelligence", 8.6, "bold", "white")
t(C[0], C[1] - 4.0, "sense, attend\nand interpret", 6.2, c="#D9D9D9")
# stage panels
def panel(cx, cy, w, h, num, title):
    box(cx - w / 2, cy - h / 2, w, h, "white", ec=INK, lw=0.8, z=5)
    ax.add_patch(FancyBboxPatch((cx - w / 2, cy + h / 2 - 4.2), w, 4.2, boxstyle="round,pad=0,rounding_size=1.4", fc=INK, ec=INK, lw=0.8, zorder=6))
    ax.add_patch(plt.Rectangle((cx - w / 2, cy + h / 2 - 4.2), w, 2, fc=INK, ec="none", zorder=6))
    t(cx, cy + h / 2 - 2.1, f"{num}  {title}", 7.4, "bold", "white", z=7)
# 1 Diagnose (north)
cx, cy, W, H = 50, 85.5, 31, 17
panel(cx, cy, W, H, "1", "Diagnose")
lenses = [("Strategic relevance", "benefits, obligations,\nalternatives"), ("Delivery outlook", "trajectory, cadence,\ndisbursement"), ("Uncertainty", "evidence reliability\nand corroboration"), ("Reversibility", "cost of delay\nagainst cost of error")]
for k, (a, b) in enumerate(lenses):
    x = cx - W / 2 + 1.2 + (k % 2) * (W / 2 - 0.6); y = cy + 1.2 - (k // 2) * 6.6
    box(x, y - 2.7, W / 2 - 1.8, 5.9, SOFTSTEEL if k == 1 else PALE, ec=STEEL if k == 1 else MID, lw=0.5, r=0.8, z=6)
    t(x + (W / 2 - 1.8) / 2, y + 1.6, a, 6.4, "bold", z=7); t(x + (W / 2 - 1.8) / 2, y - 0.9, b, 5.6, c="#4A4A4A", z=7)
# 2 Authorise (east)
cx, cy, W, H = 84.5, 51, 27, 25
panel(cx, cy, W, H, "2", "Authorise")
tiers = [("Portfolio board", "strategic commitments,\nreallocation, exit"), ("Sponsor", "action within\ndelegated limits"), ("Project team", "validate and record\nthe evidence")]
for k, (a, b) in enumerate(tiers):
    wdt = W - 7 - (2 - k) * 0 ; y = cy + 4.6 - k * 6.6; x0 = cx - W / 2 + 1.2 + k * 1.4
    box(x0, y - 2.7, W - 9.6 - k * 1.4, 5.8, [SOFTSTEEL, PALE, "white"][k], ec=STEEL, lw=0.5, r=0.8, z=6)
    t(x0 + (W - 9.6 - k * 1.4) / 2, y + 1.3, a, 6.4, "bold", z=7); t(x0 + (W - 9.6 - k * 1.4) / 2, y - 1.1, b, 5.6, c="#4A4A4A", z=7)
ax.add_patch(FancyArrowPatch((cx + W / 2 - 6.0, cy - 9.5), (cx + W / 2 - 6.0, cy + 7.5), arrowstyle="-|>,head_length=0.8,head_width=0.5", color=TEAL, lw=1.3, zorder=7))
t(cx + W / 2 - 3.2, cy - 1, "escalate when materiality\nand reliability are high", 5.4, c=TEAL, rot=90, z=7)
# 3 Intervene (south)
cx, cy, W, H = 50, 16.5, 33, 20
panel(cx, cy, W, H, "3", "Intervene and orchestrate")
gx, gy, gw, gh = cx - 11.5, cy - 7.4, 26, 11.4
cells = [("Support or redesign", 0, 1, SOFTTEAL), ("Protect and monitor", 1, 1, SOFTSTEEL), ("Exit or reallocate", 0, 0, LIGHT), ("Review commitment", 1, 0, PALE)]
for s_, i, j, fc in cells:
    box(gx + i * gw / 2, gy + j * gh / 2, gw / 2 - 0.4, gh / 2 - 0.4, fc, ec=MID, lw=0.5, r=0.6, z=6)
    t(gx + i * gw / 2 + gw / 4 - 0.2, gy + j * gh / 2 + gh / 4 - 0.2, s_, 6.1, "bold", z=7)
t(gx - 1.6, gy + gh / 2, "strategic relevance →", 5.6, c="#4A4A4A", rot=90, z=7)
t(gx + gw / 2, gy - 1.3, "delivery outlook →", 5.4, c="#4A4A4A", z=7)
# 4 Learn (west)
cx, cy, W, H = 15.5, 51, 27, 25
panel(cx, cy, W, H, "4", "Learn and recalibrate")
items = ["Signal, source, time stamp", "Materiality and relevance", "Decision owner and mandate", "Options and resources", "Review date and criteria"]
t(cx, cy + 6.3, "Decision record", 6.6, "bold", z=7)
for k, s_ in enumerate(items):
    y = cy + 3.2 - k * 3.15
    ax.add_patch(Circle((cx - W / 2 + 2.6, y), 0.8, fc=STEEL, ec="none", zorder=7)); t(cx - W / 2 + 2.6, y, str(k + 1), 5.0, "bold", "white", z=8)
    t(cx - W / 2 + 4.2, y, s_, 6.0, ha="left", z=7)
# radial links from domain ring to diagnose
for ang in [70, 110]:
    x0, y0 = pol(21.4, ang); x1, y1 = pol(26.0, ang)
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>,head_length=0.6,head_width=0.4", color=INK, lw=0.8, zorder=4))
# evidence callouts in the four corners
ev = [((1.5, 74.2), "E1  Signals inform late", "AUROC rises by 0.13 from mid-implementation\nto 12 months before closing; integration adds\nabout 0.02 over ratings in strict as-of tests"),
      ((71.0, 74.2), "E2  Simple rules hold up", "Integrated ranking never captured significantly\nmore failing projects than a transparent rating\nrule at fixed capacity (H4 unsupported)"),
      ((71.0, 2.0), "E3  Response is slow", "28.3% of warned projects restructured within\n12 months; early action after typical warnings\nOR 0.94; after severe warnings 0.32 (exploratory)"),
      ((1.5, 2.0), "E4  Context and transfer", "No moderation by government effectiveness\n(OR 1.10); public UK cost and schedule fields\nreduced accuracy (AUROC change −0.041)")]
for (x, y), head, body in ev:
    box(x, y, 27.5, 11.0, "white", ec=TEAL, lw=0.7, r=1.0, z=8)
    t(x + 1.3, y + 8.7, head, 6.9, "bold", TEAL, ha="left", z=9); t(x + 1.3, y + 4.2, body, 5.75, ha="left", z=9)
# context label along outer ring
ax.text(50, 4.3, "", fontsize=1)
for ang, s_ in [(135, "institutional"), (125, "context")]:
    pass
t(1.5, 96.0, "Outer ring: conditioning context\ninstitutional effectiveness, strategic\nuncertainty, capacity, reversibility", 6.0, c="#5A5A5A", style="italic", ha="left", z=2)
# legend for domain measurement
lx, ly = 73.0, 94.6
for k, (st, lab) in enumerate([("obs2", "signals observed; construct not validated"), ("obs1", "exploratory proxy only"), ("obs0", "not credibly measured")]):
    s = style[st]; y = ly + 2.0 - k * 2.3
    ax.add_patch(plt.Rectangle((lx, y - 0.9), 2.6, 1.8, fc=s["fc"], ec=s["ec"], ls=s["ls"], lw=0.7, hatch=s["hatch"], zorder=6))
    t(lx + 3.4, y, lab, 5.9, ha="left", z=6)
t(lx - 0.3, ly + 4.3, "Intelligence domains", 6.2, "bold", ha="left")
y2 = ly - 5.4
ax.add_patch(FancyBboxPatch((lx, y2 - 0.9), 2.6, 1.8, boxstyle="round,pad=0,rounding_size=0.3", fc="white", ec=TEAL, lw=0.8, zorder=6))
t(lx + 3.4, y2, "E1–E4: audited empirical findings", 5.9, ha="left", z=6)
ax.add_patch(plt.Rectangle((lx, y2 - 3.2), 2.6, 1.8, fc=INK, ec=INK, lw=0.7, zorder=6))
t(lx + 3.4, y2 - 2.3, "stages 1–4: proposed application, untested", 5.9, ha="left", z=6)
fig.savefig(OUTDIR / "Integrated Framework.png", dpi=400); fig.savefig(OUTDIR / "Integrated Framework.svg")
