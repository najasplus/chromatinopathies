"""Sparse extraction in bounded windows. Keep only the panel and row totals."""

import hashlib
import os

from access import C, Reader, begin, cache, used
from design import D, out


def acquire(f):
    import numpy as np
    import pandas as pd

    lib = pd.read_pickle(cache / "soma/sums").raw_sum.to_numpy()
    ptr = np.load(cache / "ptr.npy")
    x = f["raw/X"]
    ids = list(f["raw/var/_index"].asstr()[:])
    panel = np.full(len(ids), -1, dtype="int16")
    for j, g in enumerate(C["genes"].values()):
        panel[ids.index(g)] = j
    frozen = (out / "design.log").read_text().splitlines()
    draws = []
    for seed in (D["seed"], D["alternate"]):
        draw = np.load(cache / f"{seed}.npy")
        digest = hashlib.sha256(draw.tobytes()).hexdigest()
        if f"{seed} {len(draw)} {digest}" not in frozen:
            raise ValueError("sample differs from frozen design")
        draws.append(draw)
    rows = np.union1d(*draws)
    result = np.zeros((len(rows), len(C["genes"])), dtype=np.int64)
    windows = np.unique(rows // 1000)
    for i, w in enumerate(windows):
        select = np.flatnonzero(rows // 1000 == w)
        r = rows[select]
        lo, hi = r[0], r[-1] + 1
        p = x["indptr"][lo : hi + 1]
        if not np.array_equal(p, ptr[lo : hi + 1]):
            raise ValueError("SOMA order")
        data = x["data"][p[0] : p[-1]]
        idx = x["indices"][p[0] : p[-1]]
        if (
            idx.min() < 0
            or idx.max() >= len(ids)
            or not np.isfinite(data).all()
            or (data < 0).any()
            or (data != np.floor(data)).any()
        ):
            raise ValueError("invalid sparse row")
        sums = np.add.reduceat(data.astype("int64"), p[:-1] - p[0])
        if not np.array_equal(sums, lib[lo:hi]):
            raise ValueError("denominator")
        for j, k in zip(select, r):
            sl = slice(ptr[k] - p[0], ptr[k + 1] - p[0])
            col = panel[idx[sl]]
            mask = col >= 0
            np.add.at(result[j], col[mask], data[sl][mask].astype("int64"))
        if i % 10 == 0:
            print(i, len(windows), used())
        if "BENCH" in os.environ:
            return
    pd.DataFrame(result, index=rows, columns=C["genes"]).to_pickle(cache / "panel")
    print("verified", len(rows))


if __name__ == "__main__":
    begin()
    import h5py

    with h5py.File(Reader(), "r") as f:
        acquire(f)
