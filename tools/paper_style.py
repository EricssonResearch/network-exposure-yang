"""One plot style for every data figure of the paper (import and call apply()).

    import sys; sys.path.insert(0, "<kit>/scripts"); import paper_style as ps; ps.apply()
    fig, ax = ps.figure(rows=1, cols=2)            # 4.75 in wide, text >= 8 pt at print size
    ax.bar(x, y, color=ps.color("RL agent")); ps.save(fig, "out.pdf")

Rules: no titles inside figures (captions carry them), no internal labels or file names in any text,
method names and order exactly as in METHODS, units in axis labels, error bars = 95 % CI.
"""
import matplotlib as mpl
import matplotlib.pyplot as plt

WIDTH_IN = 4.75
METHODS = ["Rule table", "Catalogue search", "Exact solver", "RL agent"]
PALETTE = {
    "Rule table": "#9e9e9e", "Catalogue search": "#e69f00", "Exact solver": "#0072b2", "RL agent": "#009e73",
    # ablations / secondary series (shades), extra series for system plots
    "w/o pre-training": "#66c2a5", "w/o RL fine-tuning": "#b2e2d6", "w/o action mask": "#cc79a7",
    "w/o ontology": "#d55e00", "flat policy": "#f0e442",
    "requested": "#bdbdbd", "delivered": "#0072b2", "with safeguards": "#009e73", "without safeguards": "#d55e00",
}
MARKERS = {"Rule table": "s", "Catalogue search": "D", "Exact solver": "^", "RL agent": "o"}


def apply():
    mpl.rcParams.update({
        "font.size": 8, "axes.labelsize": 8, "axes.titlesize": 8, "xtick.labelsize": 8, "ytick.labelsize": 8,
        "legend.fontsize": 8, "font.family": "DejaVu Sans", "pdf.fonttype": 42, "ps.fonttype": 42,
        "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.alpha": 0.3,
        "grid.linewidth": 0.5, "lines.linewidth": 1.4, "lines.markersize": 4, "errorbar.capsize": 2,
        "legend.frameon": False, "figure.dpi": 150, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
    })


def figure(rows=1, cols=1, height_in=None, **kw):
    h = height_in if height_in else (2.1 * rows if cols > 1 else 2.6 * rows)
    return plt.subplots(rows, cols, figsize=(WIDTH_IN, h), **kw)


def color(name):
    return PALETTE.get(name, "#333333")


def marker(name):
    return MARKERS.get(name, "o")


def save(fig, path):
    fig.savefig(path)
    if path.endswith(".pdf"):
        fig.savefig(path[:-4] + ".png", dpi=200)
    plt.close(fig)
