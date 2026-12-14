from access import Reader, begin, cache


def check(f):
    import numpy as np
    import pandas as pd

    d = pd.read_pickle(cache / "obs")
    ptr = np.load(cache / "ptr.npy")
    x = f["raw/X"]
    rows = np.load(cache / "1002.npy")
    for start in [rows[0], rows[len(rows) // 2], rows[-1]]:
        stop = start + 5
        p = x["indptr"][start : stop + 1]
        if not np.array_equal(p, ptr[start : stop + 1]):
            raise ValueError("pointers")
        data = x["data"][p[0] : p[-1]]
        sums = np.add.reduceat(data, p[:-1] - p[0])
        frame = d.iloc[start:stop]
        print(
            "rows",
            len(frame),
            "max absolute difference",
            abs(sums - frame.library).max(),
            "n_counts mismatches",
            (sums != frame.n_counts).sum(),
        )
        if not np.array_equal(sums, frame.library):
            raise ValueError("library mismatch")


if __name__ == "__main__":
    begin()
    import h5py

    with h5py.File(Reader(), "r") as f:
        check(f)
