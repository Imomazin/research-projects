import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
for f in fm.findSystemFonts():
    if "Carlito" in f: fm.fontManager.addfont(f)
plt.rcParams.update({"font.family": "Carlito", "font.size": 8, "axes.edgecolor": "#2B2B2B", "axes.labelcolor": "#2B2B2B",
    "xtick.color": "#2B2B2B", "ytick.color": "#2B2B2B", "savefig.facecolor": "white", "figure.facecolor": "white", "axes.linewidth": 0.6})
INK="#2B2B2B"; STEEL="#3E6A8A"; TEAL="#4F8A8B"; MID="#8C8C8C"; LIGHT="#E6E6E6"; PALE="#F4F4F4"; SOFTSTEEL="#DCE6EE"; SOFTTEAL="#DDEBEB"
