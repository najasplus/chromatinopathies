"""Complement the brain interval using 001B's audited dataset boundaries."""
import json
import sys

import cellxgene_census as cc
import pyarrow as pa
import pyarrow.parquet as pq

from acquire import COLUMNS, DATA, DATASET, RELEASE, digest, save

RANGES = [(134911934, 135351540), (138194787, 138974913)]
QUERY = f"dataset_id == '{DATASET}' and tissue_general != 'brain'"


def run(census, action):
    human = census["census_data"]["homo_sapiens"]
    if action == "metadata":
        table = human.obs.read(coords=(slice(134911934,138974913),),
                               value_filter=QUERY, column_names=COLUMNS).concat()
        save("organs", table, dict(filter=QUERY, columns=COLUMNS, inclusive=[134911934,138974913]))
    frame = pq.read_table(DATA / "organs.parquet").to_pandas()
    import numpy as np
    expected = np.concatenate([np.arange(a,b+1) for a,b in RANGES])
    if not np.array_equal(np.sort(frame.soma_joinid), expected):
        raise ValueError("Unexpected atlas intervals")
    print(frame.groupby(["tissue","suspension_type","disease"], observed=True).donor_id.agg(["size","nunique"]))
    print(frame.isna().sum(), frame.is_primary_data.value_counts(), frame.assay.unique())
    if action == "counts":
        source = json.loads((DATA / "counts.json").read_text())
        if source["dataset"] != DATASET or source["release"] != RELEASE:
            raise ValueError("Different source")
        features = source["query"]["features"]
        ids = sorted(f["soma_joinid"] for f in features)
        tables = [human.ms["RNA"].X["raw"].read(coords=(slice(a,b), ids)).tables().concat()
                  for a,b in RANGES]
        save("other_counts", pa.concat_tables(tables), dict(layer="human RNA raw",
             inclusive=RANGES, features=features, metadata=digest(DATA / "organs.parquet")))


if __name__ == "__main__":
    with cc.open_soma(census_version=RELEASE) as census:
        run(census, sys.argv[1])
