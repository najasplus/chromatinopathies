"""Public Census pilot. Run metadata first, inspect coverage, then counts."""
import hashlib
import json
import resource
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import cellxgene_census as cc
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
RELEASE = "2025-11-08"
DATASET = "f7c1c579-2dc0-47e2-ba19-8165c5a0e353"
FILTER = f"dataset_id == '{DATASET}' and tissue_general == 'brain'"
COLUMNS = ("soma_joinid observation_joinid donor_id tissue cell_type assay suspension_type "
           "disease sex development_stage is_primary_data raw_sum").split()


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(name, table, query):
    path = DATA / (name + ".parquet")
    pq.write_table(table, path)
    info = dict(release=RELEASE, dataset=DATASET, query=query, rows=len(table),
                sha256=digest(path), bytes=path.stat().st_size,
                utc=datetime.now(timezone.utc).isoformat(),
                revision=subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
                script=digest(Path(__file__)), peak_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    path.with_suffix(".json").write_text(json.dumps(info, indent=2) + "\n")
    print(info, flush=True)


def metadata(census):
    obs = census["census_data"]["homo_sapiens"].obs
    table = obs.read(value_filter=FILTER, column_names=COLUMNS).concat()
    if not len(table):
        raise ValueError("No brain rows")
    save("brain", table, dict(filter=FILTER, columns=COLUMNS))
    frame = table.to_pandas()
    for col in COLUMNS[2:-1]:
        print(frame[col].value_counts().loc[lambda s: s > 0].to_string())
    print(frame.raw_sum.describe(), frame.isna().sum())


def counts(census):
    import numpy as np
    path = DATA / "brain.parquet"
    meta = json.loads(path.with_suffix(".json").read_text())
    if meta["sha256"] != digest(path) or meta["query"]["filter"] != FILTER or meta["release"] != RELEASE:
        raise ValueError("metadata mismatch")
    rows = pq.read_table(path, columns=["soma_joinid"]).column(0).to_numpy()
    if not np.all(np.diff(np.sort(rows)) == 1):
        raise ValueError("Expected contiguous brain rows for this pinned release")
    rna = census["census_data"]["homo_sapiens"].ms["RNA"]
    symbols = ["SETD5","CHD8","ARID1B","KMT2D","KDM6A","EHMT1","NSD1","CREBBP"]
    features = rna.var.read(value_filter=f"feature_name in {symbols!r}",
                            column_names=["soma_joinid","feature_id","feature_name"]).concat().to_pylist()
    genes = {f["soma_joinid"]: f["feature_name"] for f in features}
    if set(genes.values()) != set(symbols) or len(genes) != len(symbols):
        raise ValueError("Ambiguous panel")
    present = rna["feature_dataset_presence_matrix"].read(coords=([1826], sorted(genes))).tables().concat()
    if {r["soma_dim_1"] for r in present.to_pylist() if r["soma_data"]} != set(genes):
        raise ValueError("Incomplete panel")
    lo, hi = int(rows.min()), int(rows.max())
    table = rna.X["raw"].read(coords=(slice(lo, hi), sorted(genes))).tables().concat()
    save("counts", table, dict(layer="human RNA raw", inclusive=[lo, hi], features=features,
                               metadata=meta["sha256"]))


if __name__ == "__main__":
    DATA.mkdir(exist_ok=True)
    with cc.open_soma(census_version=RELEASE) as census:
        {"metadata": metadata, "counts": counts}[sys.argv[1]](census)
