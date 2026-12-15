import json
from pathlib import Path

config = json.loads(Path("design.json").read_text())
import pandas as pd
import numpy as np

keys = "dataset tissue region assay suspension_type stage cell_type".split()


def audit(df, ref):
    assert not df[keys[:-2] + ["donor_id", "cell_type"]].isna().any().any()
    print(
        "rows, labels, labels spanning studies or ages",
        len(df),
        df.donor_id.nunique(),
        (
            df.groupby("donor_id", observed=True)[
                ["dataset", "development_stage"]
            ].nunique()
            > 1
        )
        .sum()
        .to_dict(),
    )
    print(df.groupby("dataset", observed=True).donor_id.nunique())
    df = df.loc[df.cell_type.ne("unknown")]
    for resolution in ("week", "band"):
        a = df.loc[df[resolution].notna()].copy()
        a["stage"] = a[resolution]
        sizes = (
            a.groupby(keys + ["donor_id"], observed=True)
            .size()
            .rename("n")
            .reset_index()
        )
        sizes["eligible"] = sizes.n.ge(config["min_rows"])
        sizes.to_pickle("private/" + ref + resolution)
        summary = (
            sizes.groupby(keys, observed=True)
            .agg(
                observations=("n", "sum"),
                labels=("n", "size"),
                supported=("eligible", "sum"),
                min_n=("n", "min"),
                max_n=("n", "max"),
            )
            .reset_index()
        )
        summary["pass"] = summary.supported.ge(config["min_labels"])
        summary.to_csv("results/" + ref + resolution + ".csv", index=False)
        print(
            resolution,
            len(a),
            a.donor_id.nunique(),
            len(sizes),
            len(summary),
            summary["pass"].sum(),
        )
        print(
            summary[summary["pass"]]
            .groupby(keys[:-1], observed=True)
            .size()
            .sort_values(ascending=False)
            .head(12)
        )


def velmeshev():
    df = pd.read_pickle("private/obs")
    assert df.disease.eq("normal").all() and df.suspension_type.eq("nucleus").all()
    w = df.development_stage.str.extract(
        r"^(\d+)(?:th|st|nd|rd) week post-fertilization stage$", expand=False
    ).astype(float)
    df["week"] = w.astype("Int64").astype("string")
    df["band"] = pd.cut(
        w,
        config["post_fertilization_edges"],
        labels=["15-19", "20-24", "25-29", "30-34", "35-37"],
    )
    return df


if __name__ == "__main__":
    audit(velmeshev(), "ref1_")
