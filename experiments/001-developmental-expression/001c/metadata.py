import access

access.begin()
import pandas as pd
import numpy as np


def column(x):
    if hasattr(x, "shape"):
        return x.asstr()[:] if x.dtype.kind in "OS" else x[:]
    return pd.Categorical.from_codes(x["codes"][:], x["categories"].asstr()[:])


with access.select("1") as f:
    fields = "donor_id dataset region development_stage disease suspension_type assay tissue cell_type is_primary_data".split()
    df = pd.DataFrame({k: column(f["obs/" + k]) for k in fields})
    assert df.shape[0] == 709372 and df.is_primary_data.all()
    df.to_pickle("private/obs")
    np.save("private/ptr", f["raw/X/indptr"][:])
    for k in fields[1:]:
        print(k, df[k].unique().tolist()[:45])
