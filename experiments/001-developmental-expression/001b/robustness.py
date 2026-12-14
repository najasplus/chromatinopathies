"""Summarize directional agreement. These are exploratory diagnostics."""

import numpy as np
import pandas as pd

from access import begin, cache
from design import out, pop


def checks():
    c = pd.read_csv(out / "comparisons.csv")
    f = c[c.run == "primary"].copy()
    f["stable_loo"] = (f.loo_min * f.delta_cpm > 0) & (f.loo_max * f.delta_cpm > 0)
    f["detection_agrees"] = f.delta_detection * f.delta_cpm > 0
    f["weight_agrees"] = f.delta_weighted * f.delta_cpm > 0
    for run in ["alternate", "thin", "min50"]:
        f = f.merge(
            c[c.run == run][["gene", "a", "b", "delta_cpm", "mode"]].rename(
                columns={"delta_cpm": run, "mode": run + "_mode"}
            ),
            on=["gene", "a", "b"],
            how="left",
            validate="one_to_one",
        )
        f[run + "_agrees"] = (f[run] * f.delta_cpm > 0) & (
            f["mode"] == f[run + "_mode"]
        )
    f["concordant"] = f[
        [
            "stable_loo",
            "detection_agrees",
            "weight_agrees",
            "alternate_agrees",
            "thin_agrees",
            "min50_agrees",
        ]
    ].all(axis=1)
    cols = [
        "gene",
        "a",
        "b",
        "axis",
        "mode",
        "delta_cpm",
        "stable_loo",
        "detection_agrees",
        "weight_agrees",
        "alternate",
        "thin",
        "min50",
        "alternate_agrees",
        "thin_agrees",
        "min50_agrees",
        "concordant",
    ]
    f[cols].to_csv(out / "robustness.csv", index=False, na_rep="NA")
    print(f[f.gene == "SETD5"].groupby("axis")[cols[6:9] + cols[-4:]].sum().to_string())
    hits = f[(f.gene == "SETD5") & (f.axis == "cell_type") & f.concordant]
    print("All pairs agree among concordant", sum(hits.pairs_agree == hits.pairs))
    p = pd.read_csv(out / "populations.csv")
    for run, g in p[p.gene == "SETD5"].groupby("run"):
        print(
            run, len(g), [(g.detection >= t).sum().item() for t in [0.05, 0.10, 0.20]]
        )
    d = pd.read_csv(cache / "donors.csv")
    g = d[d.gene == "SETD5"]
    print(
        "donor rows",
        len(g),
        "detected",
        sum(np.rint(g.n * g.detection)),
        "zero strata",
        sum(g["count"] == 0),
    )
    print("depth", g.depth.describe())
    print("pooled check", int(g["count"].sum()), int(g.library.sum()))
    assert np.allclose(d.cpm, 1e6 * d["count"] / d.library)
    assert d.detection.between(0, 1).all()
    assert d.groupby(pop + ["gene"]).size().min() >= 3


if __name__ == "__main__":
    begin()
    checks()
