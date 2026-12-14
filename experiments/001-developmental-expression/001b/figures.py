"""Static population plots. All labels refer to source weeks post-fertilization."""

import matplotlib

from access import begin
from analyze import genes
from design import out, pop

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ink = "#19334a"
teal = "#00766b"
rust = "#b74920"
plt.rcParams.update(
    {
        "text.color": ink,
        "axes.labelcolor": ink,
        "xtick.color": ink,
        "ytick.color": ink,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.spines.left": False,
        "axes.spines.bottom": False,
        "font.size": 10,
    }
)


def finish(fig, name):
    fig.savefig(out / (name + ".png"), dpi=180, bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)


def coverage():
    d = pd.read_csv(out / "coverage.csv")
    f = d.pivot_table(
        index="tissue", columns="week", values="donors_ge30", aggfunc="max"
    ).sort_index()
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.imshow(f, cmap="BuGn", vmin=0, vmax=4, aspect="auto")
    ax.set_xticks(range(len(f.columns)), f.columns)
    ax.set_yticks(range(len(f)), f.index)
    ax.set_xlabel("Week post-fertilization")
    ax.set_title(
        "Maximum donors for any one cell type",
        loc="left",
        weight="bold",
        fontsize=16,
        pad=30,
    )
    ax.text(
        0,
        1.025,
        "≥30 nuclei per donor   •   3 or 4 qualifies   •   blank = no eligible annotation",
        transform=ax.transAxes,
    )
    for (i, j), v in np.ndenumerate(f.values):
        if np.isfinite(v):
            ax.text(
                j,
                i,
                str(int(v)),
                ha="center",
                va="center",
                color="white" if v >= 3 else ink,
            )
    ax.tick_params(length=0)
    finish(fig, "coverage")


def landscape():
    d = pd.read_csv(out / "populations.csv").query('run=="primary"')
    g = d[d.gene == "SETD5"].sort_values(pop).set_index(pop)
    donors = pd.read_csv(out / "donors.csv").query('gene=="SETD5"').groupby(pop)
    labels = [
        f"{t.title()} {w}   ·   {c}    {int(r.donors)} / {int(r.n):,}"
        for (t, w, c), r in g.iterrows()
    ]
    fig, (ax, b) = plt.subplots(
        1, 2, figsize=(10, 11), gridspec_kw={"width_ratios": [2, 1], "wspace": 0.07}
    )
    matrix = (
        d.pivot(index=pop, columns="gene", values="detection")
        .loc[g.index, genes]
        .values
        * 100
    )
    im = ax.imshow(matrix, cmap="YlGnBu", vmin=0, aspect="auto")
    ax.set_xticks(range(8), genes, rotation=35, ha="left", weight="bold")
    ax.xaxis.tick_top()
    ax.set_yticks(range(len(g)), labels, fontsize=9)
    ax.tick_params(length=0)
    ax.set_title(
        "Median donor detection (%)", loc="left", pad=12, weight="bold", fontsize=14
    )
    b.set_title("SETD5 donor CPM", loc="left", weight="bold", fontsize=14, pad=60)
    b.set_ylim(ax.get_ylim())
    b.set_yticks([])
    b.xaxis.tick_top()
    b.grid(axis="x", alpha=0.22)
    for i, k in enumerate(g.index):
        for j, v in enumerate(matrix[i]):
            ax.text(
                j,
                i,
                f"{v:.1f}",
                color="white" if im.norm(v) > 0.57 else ink,
                ha="center",
                va="center",
                fontsize=9,
            )
        x = donors.get_group(k).cpm.sort_values()
        b.scatter(x, i + np.linspace(-0.15, 0.15, len(x)), color=teal, s=22, zorder=3)
        b.scatter(g.loc[k, "cpm"], i, marker="|", s=115, color=rust, zorder=4)
        if i and k[:2] != g.index[i - 1][:2]:
            for a in ax, b:
                a.axhline(i - 0.5, color=ink, lw=1)
    fig.text(
        0,
        0.01,
        "Rows show tissue, week, cell type and donors / nuclei. Each dot represents one donor. Orange ticks mark medians.",
    )
    finish(fig, "landscape")


def stages():
    d = pd.read_csv(out / "populations.csv").query(
        'run=="primary" and tissue=="lung" and gene=="SETD5"'
    )
    g = d.pivot(index="cell_type", columns="week", values="cpm").dropna()
    fig, ax = plt.subplots(figsize=(8, 4.6))
    for w, off, color in [(16, -0.15, teal), (17, 0.15, rust)]:
        s = d[d.week == w].set_index("cell_type").loc[g.index]
        y = np.arange(len(g)) + off
        ax.hlines(y, s.min_cpm, s.max_cpm, color=color, lw=1.6)
        ax.scatter(s.cpm, y, color=color, label=f"Week {w}", s=40)
        for pos, (_, r) in zip(y, s.iterrows()):
            ax.text(
                r.max_cpm + 5,
                pos,
                f"{int(r.donors)} / {int(r.n)}",
                va="center",
                fontsize=8,
            )
    ax.set_yticks(np.arange(len(g)), g.index)
    ax.set_xlim(0, d.max_cpm.max() * 1.25)
    ax.set_xlabel("SETD5 pseudobulk CPM")
    ax.grid(axis="x", alpha=0.2)
    ax.legend(loc="upper right", frameon=False)
    ax.set_title(
        "Lung across two fetal weeks", loc="left", weight="bold", fontsize=15, pad=28
    )
    ax.text(
        0,
        1.03,
        "Cross-sectional medians and donor ranges   •   labels give donors / nuclei",
        transform=ax.transAxes,
    )
    finish(fig, "stages")


if __name__ == "__main__":
    begin()
    coverage()
    landscape()
    stages()
