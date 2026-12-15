from inventory_c import config
import pandas as pd
import numpy as np


def tau(values):
    a = np.asarray(values)
    return (
        (1 - a / a.max()).sum() / (len(a) - 1) if len(a) > 1 and a.max() > 0 else np.nan
    )


def summarize(g):
    out = {"donors": len(g), "n": g.n.sum(), "median_depth": g.depth.median()}
    for k in ["detection", "cpm"]:
        x = g[k]
        leave = [x.drop(i).median() for i in x.index]
        out.update(
            {
                k: x.median(),
                k + "_min": x.min(),
                k + "_max": x.max(),
                k + "_loo_low": min(leave),
                k + "_loo_high": max(leave),
            }
        )
    return pd.Series(out)


def run():
    frame = pd.read_pickle("private/counts")
    rng = np.random.default_rng(config["thin_seed"])
    labels = pd.read_pickle("private/obs").donor_id
    records = []
    for res, stage, cell, seed, j, idx in pd.read_pickle("private/draws"):
        x = frame.loc[idx]
        assert labels.loc[idx].nunique() == 1
        j = labels.loc[idx[0]]
        for mode in (["main", "thin"] if seed == 1 else ["alternate"]):
            t = x[x.depth >= config["depth"]] if mode == "thin" else x
            if len(t) < config["min_rows"]:
                continue
            for gene in frame.columns[1:]:
                v = t[gene].values
                depth = t.depth.values
                if mode == "thin":
                    v = rng.hypergeometric(v, depth - v, config["depth"])
                    depth = np.full(len(v), config["depth"])
                records.append(
                    [
                        res,
                        stage,
                        mode,
                        gene,
                        cell,
                        j,
                        len(v),
                        np.median(depth),
                        (v > 0).mean(),
                        1e6 * v.sum() / depth.sum(),
                    ]
                )
    keys = ["resolution", "stage", "mode", "gene"]
    d = pd.DataFrame(
        records,
        columns=keys + ["cell_type", "local_slot", "n", "depth", "detection", "cpm"],
    )
    # Post hoc paired description. Match on the private source label only.
    from itertools import combinations

    pairs = []
    for key, g in d.groupby(keys):
        for a, b in combinations(sorted(g.cell_type.unique()), 2):
            left = g[g.cell_type == a].set_index("local_slot")
            right = g[g.cell_type == b].set_index("local_slot")
            for metric in ["detection", "cpm"]:
                delta = (left[metric] - right[metric]).dropna()
                if len(delta) >= 3:
                    pairs.append(
                        [
                            *key,
                            a,
                            b,
                            metric,
                            len(delta),
                            delta.median(),
                            delta.min(),
                            delta.max(),
                            (delta > 0).sum(),
                        ]
                    )
    pd.DataFrame(
        pairs,
        columns=keys
        + [
            "a",
            "b",
            "metric",
            "paired",
            "median_a_minus_b",
            "minimum",
            "maximum",
            "positive",
        ],
    ).to_csv("results/paired.csv", index=False)
    d = d.sort_values(keys + ["cell_type", "detection", "cpm"]).drop(
        columns="local_slot"
    )
    d.to_csv("results/donors.csv", index=False)
    s = (
        d.groupby(keys + ["cell_type"])
        .apply(summarize, include_groups=False)
        .reset_index()
    )
    s = s[s.donors >= config["min_labels"]]
    s.to_csv("results/expression.csv", index=False)
    rows = []
    for key, g in s.groupby(keys):
        rows.append(
            [
                *key,
                len(g),
                *(g.detection.ge(t).mean() for t in config["breadth"]),
                tau(g.cpm),
                g.detection.max() - g.detection.min(),
                g.loc[g.cpm.idxmax(), "cell_type"],
            ]
        )
    pd.DataFrame(
        rows,
        columns=keys
        + [
            "types",
            "breadth05",
            "breadth10",
            "breadth20",
            "tau",
            "detection_range",
            "highest_cpm_type",
        ],
    ).to_csv("results/comparisons.csv", index=False)
    plot(s)


def plot(s):
    import matplotlib.pyplot as plt

    a = s[s["mode"] == "main"]
    fig, axes = plt.subplots(1, 3, figsize=(11, 4), layout="constrained", sharey=True)
    for ax, stage in zip(axes, ["23", "15-19", "20-24"]):
        p = (
            a[a.stage == stage].pivot(
                index="gene", columns="cell_type", values="detection"
            )
            * 100
        )
        im = ax.imshow(p, cmap="Blues", vmin=0, vmax=100, aspect="auto")
        ax.set_xticks(
            range(4),
            ["Astrocyte", "Microglia", "Neural cell", "OPC"],
            rotation=30,
            ha="right",
        )
        ax.set_yticks(range(len(p)), p.index)
        ax.set_title(("Week " if stage == "23" else "Weeks ") + stage)
        for (i, j), v in np.ndenumerate(p.values):
            ax.text(
                j,
                i,
                f"{v:.1f}",
                ha="center",
                va="center",
                color="white" if v > 55 else "#102840",
            )
    fig.suptitle("Ramos frontal cortex   |   Median donor detection (%)")
    fig.savefig("results/detection.png", dpi=180)


if __name__ == "__main__":
    run()
