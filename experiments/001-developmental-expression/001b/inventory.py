"""Private observation index. No X values."""

from access import C, Reader, begin, cache

fields = "donor_id tissue tissue_ontology_term_id cell_type cell_type_ontology_term_id development_stage development_stage_ontology_term_id assay suspension_type disease is_primary_data n_counts Development_day".split()


def inventory(f):
    import numpy as np
    import pandas as pd

    for key in ["schema_version", "title", "citation", "organism"]:
        print(key, f["uns/" + key].asstr()[()])
    if (
        f["uns/schema_version"].asstr()[()] != "7.0.0"
        or "dd2564a6-27a0-433a-893c-72475e4a39fe" not in f["uns/citation"].asstr()[()]
    ):
        raise ValueError("unrecognized historical version")
    x = f["raw/X"]
    n, m = x.attrs["shape"]
    if (n, m) != (4062980, 45676) or x.attrs["encoding-type"] != "csr_matrix":
        raise ValueError("unexpected schema")
    ids = list(f["raw/var/_index"].asstr()[:])
    if len(set(ids)) != m:
        raise ValueError("feature index")
    print(
        "panel", {g: ids.index(i) if i in ids else None for g, i in C["genes"].items()}
    )
    columns = {}
    for key in fields:
        v = f["obs/" + key]
        if hasattr(v, "keys"):
            a = pd.Categorical.from_codes(v["codes"][:], v["categories"].asstr()[:])
        else:
            if v.dtype.kind == "O":
                raise ValueError(key)
            a = v[:]
        if len(a) != n:
            raise ValueError("alignment")
        columns[key] = a
        print(key, len(pd.unique(a)), pd.isna(a).sum())
    sums = pd.read_pickle(cache / "soma" / "sums")
    columns["library"] = sums.raw_sum.to_numpy()
    ptr = np.r_[0, sums.nnz.to_numpy().cumsum()]
    print("n_counts mismatches", (columns["n_counts"] != columns["library"]).sum())
    if (
        len(ptr) != n + 1
        or ptr[0]
        or ptr[-1] != len(x["data"])
        or (np.diff(ptr) < 0).any()
    ):
        raise ValueError("CSR")
    columns["nonempty"] = np.diff(ptr) > 0
    df = pd.DataFrame(columns)
    print(df.n_counts.describe(), df.nonempty.sum())
    print(
        pd.crosstab(
            df.Development_day, df.development_stage_ontology_term_id
        ).to_string()
    )
    df.to_pickle(cache / "obs")
    np.save(cache / "ptr.npy", ptr)


if __name__ == "__main__":
    begin()
    import h5py

    with h5py.File(Reader(), "r") as f:
        inventory(f)
