import access

access.begin()
from inventory_c import audit, config, pd, np

with access.select("2") as f:
    s = f["shoji"]
    d = pd.DataFrame()
    for col, name in zip(
        "development_stage donor_id assay region tissue cell_type".split(),
        "Age Donor Chemistry Region Tissue CellClass".split(),
    ):
        path = access.cache / (name + ".pkl")
        if not path.exists():
            x = s[name]
            series = pd.Series(
                x.asstr()[:] if x.dtype.kind == "O" else x[:], dtype="category"
            )
            series.to_pickle(path)
        d[col] = pd.read_pickle(path)
        print(
            name,
            d[col].nunique(),
            d[col].isna().sum(),
            d[col].unique().tolist()[:35] if name != "Donor" else "",
            access.used(),
            flush=True,
        )
    d["dataset"] = "Braun"
    d["suspension_type"] = "cell"
    age = d.development_stage.astype(float)
    d["week"] = np.floor(age.where(age.between(5, 14))).astype("Int64").astype("string")
    d["band"] = pd.cut(
        age, config["pcw_edges_left_inclusive"], right=False, labels=["5-9", "10-14"]
    )
    audit(d, "ref2_")
