"""Exact marginal expectation for equal-depth thinning without simulation."""

import numpy as np
import pandas as pd

from analyze import OUT, load


def detection(n, k, depth=200):
    if np.any(n < depth) or np.any(k < 0) or np.any(k > n):
        raise ValueError("Invalid library or counts")
    missed = np.ones(len(n))
    for j in range(int(k.max())):
        take = k > j
        missed[take] *= np.maximum(0, 1 - depth / (n[take] - j))
    return 1 - missed


def run():
    obs, meta = load("brain")
    x, source = load("counts")
    if source["query"]["metadata"] != meta["sha256"]:
        raise ValueError("Input mismatch")
    obs = obs.loc[obs.is_primary_data & obs.disease.eq("normal")].copy()
    fid, = [f["soma_joinid"] for f in source["query"]["features"] if f["feature_name"] == "SETD5"]
    values = x.loc[x.soma_dim_1 == fid].set_index("soma_dim_0").soma_data
    n = obs.raw_sum.to_numpy(dtype=float)
    k = obs.soma_joinid.map(values).fillna(0).to_numpy(dtype=float)
    obs["expected"] = detection(n,k) * 100
    obs["norm"] = 1e6 * k / n
    obs["hits"] = k
    obs["library"] = n
    groups = obs.groupby(["tissue","cell_type","donor_id"], observed=True).agg(
        size=("hits","size"), expected=("expected","mean"), norm=("norm","mean"),
        hits=("hits","sum"), library=("library","sum")).reset_index()
    groups["native"] = 1e6 * groups.hits / groups.library
    records = []
    for tissue, frame in groups.loc[groups["size"] >= 100].groupby("tissue", observed=True):
        types = {label: sub.set_index("donor_id")[["native","norm","expected"]]
                 for label, sub in frame.groupby("cell_type", observed=True)}
        oligo = types.pop("oligodendrocyte")
        for label, other in types.items():
            diff = (oligo - other).dropna()
            if len(diff) >= 3:
                row = dict(tissue=tissue, comparator=label, donors=len(diff))
                for metric in diff:
                    row[metric] = diff[metric].median()
                    row[metric+"_positive"] = int((diff[metric] > 0).sum())
                records.append(row)
    result = pd.DataFrame(records)
    OUT.mkdir(exist_ok=True)
    result.to_csv(OUT / "paired.csv", index=False)
    print(result.round(3).to_string(index=False))


if __name__ == "__main__":
    run()
