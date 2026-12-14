"""Enumerate the complete frame and freeze samples without accessing counts."""

import hashlib
import json
from pathlib import Path

from access import begin, cache

D = json.loads(Path("design.json").read_text())
pop = ["tissue", "week", "cell_type"]
keys = pop + ["donor_id"]
out = Path("results")


def eligible(counts, n):
    a = counts[counts >= n]
    return a[a.groupby(level=pop, observed=True).transform("size") >= D["min_donors"]]


def sample(groups, seed):
    import numpy as np

    rng = np.random.default_rng(seed)
    cap = min(D["cap"], D["total"] // len(groups))
    if cap < D["min_nuclei"]:
        raise ValueError("insufficient budget for replication")
    return np.sort(
        np.concatenate(
            [
                rng.choice(groups[k], min(cap, len(groups[k])), replace=False)
                for k in sorted(groups)
            ]
        )
    )


def frame():
    import numpy as np
    import pandas as pd

    d = pd.read_pickle(cache / "obs")
    d["week"] = d.Development_day // 7
    for name in ["tissue", "cell_type", "development_stage"]:
        oid = name + "_ontology_term_id"
        pairs = d[[name, oid]].drop_duplicates()
        if not pairs[name].is_unique or not pairs[oid].is_unique:
            raise ValueError(name)
    for w, s, i in (
        d[["week", "development_stage", "development_stage_ontology_term_id"]]
        .drop_duplicates()
        .values
    ):
        if s != f"{w}th week post-fertilization stage" or i != f"HsapDv:{w + 37:07}":
            raise ValueError("stage mismatch")
    if d.groupby("donor_id", observed=True).Development_day.nunique().max() != 1:
        raise ValueError("ambiguous donor age")
    if not np.isfinite(d.library).all() or not (d.library > 0).all():
        raise ValueError("library")
    cols = list(d.columns[:11]) + ["Development_day"]
    full = d.groupby(cols, observed=True, dropna=False).library.agg(
        ["size", "min", "median", "max"]
    )
    full.to_csv(cache / "inventory.csv")
    print("n_counts minus library", (d.n_counts - d.library).describe().to_dict())
    print(d.groupby(["disease", "suspension_type"], observed=True).size())
    print("inventory", len(full), full["size"].sum(), d.donor_id.nunique())
    for k, v in D["filters"].items():
        d = d[d[k] == v]
        print(k, len(d))
    for k in cols:
        d = d[~d[k].isin(["unknown", "na", ""]) & d[k].notna()]
    print("complete", len(d), d.donor_id.nunique())
    strata = d.groupby(keys, observed=True).size()
    a = eligible(strata, D["min_nuclei"])
    print(
        "strata",
        len(strata),
        len(a),
        a.sum(),
        a.index.get_level_values("donor_id").nunique(),
    )
    print("sensitivity strata", len(eligible(strata, D["sensitivity_min"])))
    p = d.groupby(pop, observed=True).library.agg(["size", "median"])
    p["donors"] = strata.groupby(level=pop, observed=True).size()
    for n in [30, 50]:
        p[f"donors_ge{n}"] = (strata >= n).groupby(level=pop, observed=True).sum()
    p.loc[p["size"] < 30, "median"] = np.nan
    p = p.reset_index()
    for label in ["tissue", "cell_type", "development_stage"]:
        col = label + "_ontology_term_id"
        join = ["week"] if label == "development_stage" else []
        p = p.merge(d[join + [label, col]].drop_duplicates(), validate="many_to_one")
    p.sort_values(pop).to_csv(out / "coverage.csv", index=False)
    print("populations", len(p), p.donors_ge30.value_counts())
    groups = d.groupby(keys, observed=True).groups
    selected = {k: groups[k].to_numpy() for k in a.index}
    for seed in [D["seed"], D["alternate"]]:
        rows = sample(selected, seed)
        print(seed, len(rows), hashlib.sha256(rows.tobytes()).hexdigest())
        np.save(cache / f"{seed}.npy", rows)
    d.loc[np.concatenate(list(selected.values())), keys + ["library"]].assign(
        available=lambda f: f.groupby(keys, observed=True).library.transform("size")
    ).to_pickle(cache / "eligible")


if __name__ == "__main__":
    begin()
    frame()
