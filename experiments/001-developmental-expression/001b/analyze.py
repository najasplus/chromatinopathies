"""Donor summaries, exact matches and prespecified robustness checks."""

from itertools import combinations

import numpy as np
import pandas as pd

from access import C, begin, cache
from design import D, keys, out, pop

genes = list(C["genes"])


def aggregate(frame, features, thin=False):
    rng = np.random.default_rng(D["thinning"])
    if not frame.index.is_unique or not frame.index.isin(features.index).all():
        raise ValueError("row alignment")
    result = []
    for key, group in frame.groupby(keys, observed=True):
        if thin:
            group = group[group.library >= D["depth"]]
        n = len(group)
        if n < D["min_nuclei"]:
            continue
        lib = group.library.to_numpy()
        panel = features.loc[group.index]
        if (
            not np.isfinite(lib).all()
            or (lib <= 0).any()
            or (lib % 1).any()
            or not np.isfinite(panel).all().all()
            or (panel < 0).any().any()
            or (panel % 1 != 0).any().any()
            or (panel.sum(axis=1) > lib).any()
        ):
            raise ValueError("counts")
        lib = lib.astype(int)
        depth = np.full(n, D["depth"]) if thin else lib
        q = np.percentile(depth, [25, 50, 75])
        for gene in genes:
            if gene not in panel:
                continue
            counts = panel[gene].to_numpy(dtype=int)
            if thin:
                counts = rng.hypergeometric(counts, lib - counts, D["depth"])
            result.append(
                [
                    *key,
                    gene,
                    n,
                    group.available.iloc[0],
                    depth.sum(),
                    *q,
                    counts.sum(),
                    np.mean(counts > 0),
                    1e4 * np.mean(counts / depth),
                    1e6 * counts.sum() / depth.sum(),
                ]
            )
    return pd.DataFrame(
        result,
        columns=keys
        + [
            "gene",
            "n",
            "available",
            "library",
            "q25",
            "depth",
            "q75",
            "count",
            "detection",
            "cp10k",
            "cpm",
        ],
    )


def supported(frame):
    return frame[frame.groupby(pop + ["gene"]).n.transform("size") >= D["min_donors"]]


def ratio(a, b):
    return a / b if b else np.nan


def tau(x):
    return (
        sum(1 - i / max(x) for i in x) / (len(x) - 1)
        if len(x) > 1 and max(x) > 0
        else np.nan
    )


def summarize(frame):
    result = []
    for key, g in frame.groupby(pop + ["gene"]):
        med = g.median(numeric_only=True)
        result.append(
            [
                *key,
                len(g),
                g.n.sum(),
                med.detection,
                med.cp10k,
                med.cpm,
                g.cpm.min(),
                g.cpm.max(),
                g.cpm.std(),
                g.detection.std(),
                med.depth,
                med.q25,
                med.q75,
                g.detection.mean(),
                np.average(g.detection, weights=g.n),
                g.cpm.mean(),
                np.average(g.cpm, weights=g.n),
                1e6 * g["count"].sum() / g.library.sum(),
            ]
        )
    return pd.DataFrame(
        result,
        columns=pop
        + [
            "gene",
            "donors",
            "n",
            "detection",
            "cp10k",
            "cpm",
            "min_cpm",
            "max_cpm",
            "sd_cpm",
            "sd_detection",
            "depth",
            "q25",
            "q75",
            "mean_detection",
            "weighted_detection",
            "mean_cpm",
            "weighted_cpm",
            "pooled_cpm",
        ],
    )


def effects(a, b, paired):
    common = a.index.intersection(b.index)
    if paired:
        a, b = a.loc[common], b.loc[common]
    diff = a.cpm.median() - b.cpm.median()
    loo = []
    for donor in a.index.union(b.index):
        loo.append(a.cpm[a.index != donor].median() - b.cpm[b.index != donor].median())
    delta = (a.loc[common].cpm - b.loc[common].cpm).sort_values()
    return dict(
        donors_a=len(a),
        donors_b=len(b),
        n_a=a.n.sum(),
        n_b=b.n.sum(),
        pairs=len(common),
        cpm_a=a.cpm.median(),
        cpm_b=b.cpm.median(),
        sd_a=a.cpm.std(),
        sd_b=b.cpm.std(),
        delta_cpm=diff,
        ratio=ratio(a.cpm.median(), b.cpm.median()),
        delta_detection=a.detection.median() - b.detection.median(),
        delta_weighted=np.average(a.cpm, weights=a.n) - np.average(b.cpm, weights=b.n),
        loo_min=min(loo),
        loo_max=max(loo),
        paired_median=delta.median() if len(delta) else np.nan,
        pairs_agree=int((delta * diff > 0).sum()),
        paired_ratios=" | ".join(
            f"{a.at[j, 'cpm'] / b.at[j, 'cpm']:.4f}" if b.at[j, "cpm"] else "NA"
            for j in delta.index
        ),
        paired_differences=" | ".join(f"{x:.2f}" for x in delta),
    )


def comparisons(frame):
    for gene, f in frame.groupby("gene"):
        groups = {k: v.set_index("donor_id") for k, v in f.groupby(pop)}
        for left, right in combinations(groups, 2):
            changed = [i for i in range(3) if left[i] != right[i]]
            if len(changed) != 1:
                continue
            axis = pop[changed[0]]
            a, b = groups[right], groups[left]
            paired = len(a.index.intersection(b.index)) >= D["min_donors"]
            mode = (
                "paired"
                if paired
                else ("cross-sectional" if axis == "week" else "insufficient pairs")
            )
            yield dict(
                gene=gene,
                axis=axis,
                a=" / ".join(map(str, right)),
                b=" / ".join(map(str, left)),
                mode=mode,
                **effects(a, b, paired),
            )


def save(f, name):
    f.to_csv(out / (name + ".csv"), index=False, float_format="%.6g", na_rep="NA")


def run():
    panel = pd.read_pickle(cache / "panel")
    eligible = pd.read_pickle(cache / "eligible")

    def draw(seed):
        return eligible.loc[np.load(cache / f"{seed}.npy")]

    primary = draw(D["seed"])
    base = supported(aggregate(primary, panel))
    base.to_csv(cache / "donors.csv", index=False)
    # No joinable donor labels, unique row counts or exact library totals in public donor distributions.
    public = base.sort_values(pop + ["gene", "cpm", "detection"])
    save(public[pop + ["gene", "detection", "cp10k", "cpm"]].round(4), "donors")
    variants = {
        "primary": base,
        "alternate": supported(aggregate(draw(D["alternate"]), panel)),
        "min50": supported(base[base.available >= D["sensitivity_min"]]),
        "thin": supported(aggregate(primary, panel, True)),
    }
    comparisons_all = []
    summaries = []
    for name, v in variants.items():
        s = summarize(v)
        summaries.append(s.assign(run=name))
        comp = pd.DataFrame(comparisons(v))
        comparisons_all.append(comp.assign(run=name))
        print(
            name,
            len(s) // len(genes),
            len(v) // len(genes),
            v.n.sum() // len(genes),
            len(comp) // len(genes),
        )
    save(pd.concat(comparisons_all), "comparisons")
    save(pd.concat(summaries), "populations")
    breadth = []
    for gene, g in summaries[0].groupby("gene"):
        r = base[base.gene == gene]
        breadth.append(
            [
                gene,
                len(g),
                *[(g.detection >= t).sum() for t in D["breadth"]],
                g.detection.median(),
                g.detection.min(),
                g.detection.max(),
                g.cpm.median(),
                r.depth.corr(r.detection, method="spearman"),
                r.detection.corr(r.cpm, method="spearman"),
                (g.mean_detection - g.weighted_detection).abs().max(),
            ]
        )
    save(
        pd.DataFrame(
            breadth,
            columns=[
                "gene",
                "populations",
                "ge05",
                "ge10",
                "ge20",
                "median_detection",
                "min_detection",
                "max_detection",
                "median_cpm",
                "rho_depth_detection",
                "rho_detection_cpm",
                "max_weight_shift",
            ],
        ),
        "breadth",
    )
    specificity = []
    for k, g in summaries[0].groupby(["gene", "week", "cell_type"]):
        if len(g) >= 2:
            specificity.append([*k, " / ".join(g.tissue), len(g), tau(g.cpm.tolist())])
    save(
        pd.DataFrame(
            specificity, columns=["gene", "week", "cell_type", "tissues", "n", "tau"]
        ),
        "tau",
    )


if __name__ == "__main__":
    begin()
    run()
