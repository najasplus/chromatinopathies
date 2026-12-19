"""Offline donor summaries from the pinned Census extraction."""
import json

import pandas as pd

from acquire import DATA, ROOT, RELEASE, DATASET, digest
from summaries import summarize

OUT = ROOT / "results"
KEY = ["tissue", "cell_type", "donor_id"]


def load(name):
    path = DATA / (name + ".parquet")
    info = json.loads(path.with_suffix(".json").read_text())
    if (digest(path), RELEASE, DATASET) != (info["sha256"], info["release"], info["dataset"]):
        raise ValueError("Unverified input")
    return pd.read_parquet(path), info


def analyze(other=False):
    out = OUT / "organs" if other else OUT
    out.mkdir(parents=True, exist_ok=True)
    obs, meta = load("organs" if other else "brain")
    x, source = load("other_counts" if other else "counts")
    if source["query"]["metadata"] != meta["sha256"]:
        raise ValueError("Different metadata")
    genes = {f["soma_joinid"]: f["feature_name"] for f in source["query"]["features"]}
    if (obs.isna().any().any() or not obs.observation_joinid.is_unique
            or not obs.soma_joinid.is_unique or not obs.raw_sum.gt(0).all()
            or not obs.assay.eq("sci-RNA-seq3").all() or not obs.suspension_type.isin(["cell", "nucleus"] if other else ["nucleus"]).all()
            or not obs.dataset_id.eq(DATASET).all() or (obs.tissue_general.eq("brain") == other).any()):
        raise ValueError("Unexpected coverage")
    if obs.groupby("tissue", observed=True).suspension_type.nunique().max() != 1:
        raise ValueError("Mixed preparations require separate grouping")
    prep = obs.groupby("tissue", observed=True).suspension_type.first().to_dict()
    obs["raw_sum"] = obs.raw_sum.astype("float64")
    obs = obs.set_index("soma_joinid")
    if (x.duplicated(["soma_dim_0","soma_dim_1"]).any() or not x.soma_dim_0.isin(obs.index).all()
            or not x.soma_dim_1.isin(genes).all() or not x.soma_data.gt(0).all()
            or not x.soma_data.mod(1).eq(0).all()
            or (x.groupby("soma_dim_0").soma_data.sum() > obs.raw_sum.reindex(
                x.soma_dim_0.unique()).sort_index()).any()):
        raise ValueError("Invalid sparse counts")
    coverage = obs.groupby(KEY + ["disease","sex","development_stage","is_primary_data"],
                           observed=True).size().rename("n").reset_index()
    coverage.to_csv(out / "coverage.csv", index=False)
    obs = obs.loc[obs.is_primary_data & obs.disease.eq("normal") & obs.cell_type.ne("unknown")].copy()
    frames = []
    for fid, gene in genes.items():
        values = x.loc[x.soma_dim_1 == fid].set_index("soma_dim_0").soma_data
        obs["value"] = values.reindex(obs.index, fill_value=0).astype("int64")
        obs["positive"] = obs.value.gt(0)
        frame = obs.groupby(KEY, observed=True).agg(n=("value","size"), positive=("positive","sum"),
            counts=("value","sum"), library=("raw_sum","sum")).reset_index()
        frame["gene"] = gene
        frames.append(frame)
    donors = pd.concat(frames, ignore_index=True)
    donors.to_csv(out / "donors.csv", index=False)
    results = []
    for (tissue, label, gene), frame in donors.groupby(["tissue","cell_type","gene"], observed=True):
        for minimum in (100, 500):
            stats = summarize(frame.to_dict("records"), minimum)
            if stats:
                results.append(dict(tissue=tissue, cell_type=label, gene=gene, **stats))
    table = pd.DataFrame(results)
    table["preparation"] = table.tissue.map(prep)
    table.to_csv(out / "summary.csv", index=False)
    print(len(obs), obs.donor_id.nunique(), len(x))
    print(table.loc[(table.gene == "SETD5") & (table.minimum == 100),
                    ["tissue","cell_type","donors","percent_median","cpm_median","depth_median"]].to_string(index=False))
    print(table.groupby(["minimum","gene"]).percent_median.agg(["size","min","max"]))


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--organs", action="store_true")
    analyze(parser.parse_args().organs)
