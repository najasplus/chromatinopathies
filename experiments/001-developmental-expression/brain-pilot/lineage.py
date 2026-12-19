"""Cross-tabulate deposited labels without assigning new cell identities."""
import sys
from pathlib import Path

import h5py
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from source import C, Census

C["bytes"] = 96 * 1024**2
remote = Census()
with h5py.File(remote, "r") as f:
    obs = f["obs"]
    print(list(obs), flush=True)
    def labels(key):
        group = obs[key]
        return pd.Categorical.from_codes(group["codes"][:], group["categories"].asstr()[:])
    df = pd.DataFrame({key: labels(key) for key in
                      ["tissue","cell_type","disease","Main_cluster_name","sub_cluster_name"]})
    brain = df.loc[df.tissue.isin(["telencephalon","cerebellum"]) & df.disease.eq("normal")]
    if len(brain) != 2826346:
        raise ValueError("Unexpected brain coverage")
    selected = brain.cell_type.eq("oligodendrocyte")
    for col in ["Main_cluster_name","sub_cluster_name"]:
        selected |= brain[col].str.contains("oligodend|\\bOPC\\b|myelin", case=False, na=False)
    print(brain.loc[selected].groupby(["tissue","cell_type","Main_cluster_name",
                                      "sub_cluster_name"], observed=True, dropna=False).size().to_string())
    print("bytes", remote.reserved)
