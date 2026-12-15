"""Render a Power BI-style dashboard preview (KPI cards + chart panels) as a PNG.

This is a static preview of the report layout described in powerbi/README.md,
drawn with matplotlib so it can be shown in the README.
"""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

NAVY, ACCENT, GREY = "#1F4E79", "#F2C811", "#F4F6F8"


def dashboard(title, subtitle, kpis, panels, path):
    """kpis: list of (label, value) up to 4. panels: list of (panel_title, draw_fn(ax)) up to 4."""
    fig = plt.figure(figsize=(14, 8.2), facecolor=GREY)
    fig.text(0.02, 0.955, title, fontsize=19, weight="bold", color=NAVY)
    fig.text(0.02, 0.925, subtitle, fontsize=10.5, color="#555")
    fig.add_artist(plt.Line2D([0.02, 0.98], [0.912, 0.912], color=ACCENT, linewidth=3))
    w = 0.96 / len(kpis)
    for i, (label, value) in enumerate(kpis):
        x = 0.02 + i * w
        fig.add_artist(FancyBboxPatch((x + 0.005, 0.775), w - 0.012, 0.115, boxstyle="round,pad=0.004",
                                      transform=fig.transFigure, facecolor="white", edgecolor="#DDD"))
        fig.text(x + 0.018, 0.855, label, fontsize=10, color="#666")
        fig.text(x + 0.018, 0.795, value, fontsize=21, weight="bold", color=NAVY)
    n = len(panels)
    cols = 2 if n > 1 else 1
    rows = (n + 1) // 2
    gs = fig.add_gridspec(rows, cols, left=0.13, right=0.98, top=0.72, bottom=0.08, hspace=0.5, wspace=0.42)
    for i, (ptitle, draw) in enumerate(panels):
        ax = fig.add_subplot(gs[i // cols, i % cols])
        ax.set_facecolor("white")
        draw(ax)
        ax.set_title(ptitle, fontsize=11.5, weight="bold", color=NAVY, loc="left")
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
    fig.text(0.98, 0.012, "Preview of the Power BI report layout (rendered in Python)", fontsize=8, color="#888", ha="right")
    fig.savefig(path, dpi=100, facecolor=GREY)
    plt.close(fig)
