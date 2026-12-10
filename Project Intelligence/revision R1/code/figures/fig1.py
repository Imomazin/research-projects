"""Figure source: Theoretical Framework. Design preserved from the submitted manuscript; content amendments dated 29 November 2026."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from figstyle import *
OUTDIR = pathlib.Path("results/revision/figures"); OUTDIR.mkdir(parents=True, exist_ok=True)
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Polygon, Circle
fig = plt.figure(figsize=(7.1, 5.75)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 142); ax.set_ylim(-20, 95); ax.axis("off")
def box(x, y, w, h, fc, ec=INK, lw=0.7, r=1.6, ls="-", z=2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=fc, ec=ec, lw=lw, ls=ls, zorder=z))
def arrow(p, q, c=INK, lw=0.9, ls="-", rad=0.0, head=6, z=3):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=f"-|>,head_length={head/10},head_width={head/16}", color=c, lw=lw, ls=ls,
                                 connectionstyle=f"arc3,rad={rad}", zorder=z, shrinkA=0, shrinkB=0))
def t(x, y, s, size=8, w="normal", c=INK, ha="center", va="center", style="normal", z=5):
    ax.text(x, y, s, fontsize=size, fontweight=w, color=c, ha=ha, va=va, style=style, zorder=z, linespacing=1.15)
# overarching dynamic capabilities band
box(4, 82, 134, 9.5, SOFTSTEEL, ec=STEEL, lw=0.8)
t(71, 88.6, "Dynamic capabilities: the organising logic across time (Teece, 2007)", 8.6, "bold", STEEL)
for x, s in [(27, "SENSING"), (71, "SEIZING"), (115, "TRANSFORMING")]:
    t(x, 84.6, s, 7.4, "bold", STEEL)
for x0, x1 in [(4, 50), (50, 92), (92, 138)]:
    ax.plot([x1, x1], [82.8, 86.2], color=STEEL, lw=0.5) if x1 < 138 else None
# five stage chevrons
stages = [("Signal\nvisibility", "Information processing and\nattention: Galbraith (1974);\nOcasio (1997)"),
          ("Interpretation", "Sensemaking\nWeick et al. (2005)"),
          ("Authorised\ncommitment", "Project governance\nToo and Weaver (2014)"),
          ("Resource\norchestration", "Orchestration\nSirmon et al. (2011)"),
          ("Outcome and\nlearning", "Independent evaluation\nand feedback")]
xs = [6, 33, 60, 87, 114]; W, Y, H = 24, 48, 20
fills = [SOFTSTEEL, "white", SOFTSTEEL, "white", SOFTSTEEL]
for i, ((name, theory), x) in enumerate(zip(stages, xs)):
    tip = 4.5 if i < 4 else 0
    notch = 4.5 if i > 0 else 0
    pts = [(x, Y), (x + W, Y), (x + W + tip, Y + H / 2), (x + W, Y + H), (x, Y + H), (x + notch, Y + H / 2)]
    ax.add_patch(Polygon(pts, closed=True, fc=fills[i], ec=INK, lw=0.8, zorder=2, ls=('-' if i in (0, 2, 4) else (0, (3, 2)))))
    t(x + W / 2 + 1.5, Y + 13.2, name, 8.6, "bold")
    t(x + W / 2 + 1.5, Y + 5.2, theory, 6.7, c="#4A4A4A", style="italic")
    t(x + 3.8, Y + H - 2.6, str(i + 1), 7, "bold", "white")
    ax.add_patch(Circle((x + 3.8, Y + H - 2.6), 1.9, fc=INK, ec="none", zorder=4))
# failure points
fails = ["Visibility failure\nmaterial evidence never reaches\ndecision makers' attention", "Interpretation failure\nwrong significance assigned\nto available evidence",
         "Commitment failure\njustified action cannot\nbe authorised", "Implementation failure\nauthorised action is not\nresourced or delivered"]
for i, s in enumerate(fails):
    cx = xs[i] + W + 2.2
    box(cx - 12.5, 26.5, 25, 12.2, "white", ec=MID, lw=0.6, ls=(0, (2.5, 1.5)))
    t(cx, 32.6, s, 6.5, c="#3A3A3A")
    ax.plot([cx, cx], [38.7, Y + H / 2 - 0.3], color=MID, lw=0.6, ls=(0, (2, 1.5)), zorder=1)
    ax.add_patch(Circle((cx, Y + H / 2), 1.5, fc="white", ec=MID, lw=0.7, zorder=6)); t(cx, Y + H / 2, "×", 7.5, "bold", MID, z=7)
# conditioning factors band
box(4, 2, 134, 14.5, LIGHT, ec=MID, lw=0.6)
t(71, 13.6, "Conditioning factors: raise or lower the likelihood of each failure", 8, "bold")
conds = [("Institutional context", "government effectiveness"), ("Strategic uncertainty", "shifting assumptions"),
         ("Decision capacity", "bounded attention and review capacity"), ("Decision reversibility", "cost of delay against error")]
for j, (a, b) in enumerate(conds):
    cx = xs[j] + W + 2.2
    t(cx, 9.0, a, 7.3, "bold"); t(cx, 5.2, b, 6.5, c="#4A4A4A", style="italic")
    arrow((cx, 16.5), (cx, 26.2), c=MID, lw=0.7, ls=(0, (2, 1.5)), head=5)
# propositions above chain
props = [(6, 53, "P1  Incremental intelligence: do pre-decision signals add information beyond ratings?"),
         (33, 107, "P2  Documented responsiveness: warning-to-response timing and later outcome"),
         (60, 107, "P3  Institutional conditions modify response association"),
         (6, 80, "P4  Attention allocation under fixed review capacity")]
rows = [76.6, 73.2, 69.9]
def bracket(x0, x1, y, label, c=INK):
    ax.plot([x0, x0, x1, x1], [y - 1.1, y, y, y - 1.1], color=c, lw=0.7)
    t((x0 + x1) / 2, y + 1.6, label, 6.8, "bold", c)
bracket(7, 57, 75.2, "P1  incremental information before a decision", STEEL)
bracket(60, 110, 75.2, "P2  warning-to-response timing and later outcome", STEEL)
bracket(7, 84, 71.0, "P4  attention allocation: ranking projects for review at fixed capacity", TEAL)
t(126.5, 76.2, "P3  context\nmoderates P2", 6.8, "bold", TEAL)
arrow((118.6, 76.2), (111.2, 75.6), c=TEAL, lw=0.7, head=5)
# ambidexterity tension into stage 3
box(54.5, 40.4, 38, 6.0, "white", ec=TEAL, lw=0.6)
t(73.5, 43.4, "Ambidexterity: protect ↔ revise commitment\n(March, 1991; O'Reilly and Tushman, 2013)", 6.3, c=TEAL)
# learning feedback loop from 5 to 1 (below chain? use top route under band)
ax.add_patch(FancyArrowPatch((126, 47.6), (10, 47.6), arrowstyle="-|>,head_length=0.6,head_width=0.38", color=STEEL, lw=1.0,
             connectionstyle="arc3,rad=-0.0", zorder=1, alpha=0))
path_x = [128, 128, 139, 139, 2, 2, 6]; path_y = [48, 44, 44, 22.5, 22.5, 58, 58]
ax.plot([129.5, 129.5], [48, 20.5], color=STEEL, lw=1.0, zorder=1)
ax.plot([129.5, 2.2], [20.5, 20.5], color=STEEL, lw=1.0, zorder=1)
ax.plot([2.2, 2.2], [20.5, 58], color=STEEL, lw=1.0, zorder=1)
arrow((2.2, 58), (5.6, 58), c=STEEL, lw=0.9, head=5)
ax.text(5.6, 33.8, "Learning loop: outcomes\nrevise evidence and rules", fontsize=6.6, fontweight="bold", color=STEEL, rotation=90, ha="center", va="center", zorder=5)

# empirical access row (revision)
t(71, -1.2, "Empirical access in this study", 8, "bold")
acc = ["Observed indicators: ratings,\nrisk, cadence, disbursement,\nnarrative text", "Not observed:\ndeliberation and\njudgement", "Observed indicator:\ndisclosed restructuring\n(keyword classes)", "Not observed:\nresourcing and\ndelivery of action", "Recorded IEG rating;\nnot strategic value"]
for i, s_ in enumerate(acc):
    x = xs[i]; obs = i in (0, 2, 4)
    box(x, -14.5, W + 2, 10.5, SOFTSTEEL if obs else "white", ec=STEEL if obs else MID, lw=0.6, ls="-" if obs else (0, (2.5, 1.5)))
    t(x + W / 2 + 1, -9.2, s_, 6.2, c=INK if obs else "#5A5A5A", style="normal" if obs else "italic")
t(71, -18.0, "Shaded, solid outline: stage reached only through observable indicators.  Dashed outline: stage not observed.  P1 to P4 test indicators, not the capability.", 6.2, c="#3A3A3A")
fig.savefig(OUTDIR / "Figure 1 Theoretical Framework.png", dpi=400)
