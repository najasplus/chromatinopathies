import access

if "--offline" in access.sys.argv:
    access.source.limits()
    access.Reader.fetch = lambda self, start: (
        access.cache / (access.tag + str(start))
    ).read_bytes()
else:
    access.begin()
import pandas as pd
import numpy as np

rows = np.unique(np.concatenate([r[-1] for r in pd.read_pickle("private/draws")]))
assert len(rows) <= 200000
with access.select("1") as f:
    ids = f["raw/var/_index"].asstr()[:].tolist()
    assert len(set(ids)) == len(ids) == 17631
    panel = {k: ids.index(g) for k, g in access.C["genes"].items() if g in ids}
    x = f["raw/X"]
    assert x.attrs["encoding-type"] == "csr_matrix" and tuple(x.attrs["shape"]) == (
        709372,
        len(ids),
    )
    ptr = x["indptr"][:]
    assert np.array_equal(ptr, np.load("private/ptr.npy"))
    assert (
        ptr[0] == 0
        and ptr[-1] == len(x["data"]) == len(x["indices"])
        and (np.diff(ptr) >= 0).all()
    )
    data, index = x["data"], x["indices"]
    out = []
    lookup = np.zeros(len(ids), int)
    lookup[list(panel.values())] = np.arange(1, len(panel) + 1)
    for row in rows:
        i, j = ptr[row : row + 2]
        v, c = data[i:j], index[i:j]
        assert (
            len(v) == len(c) == j - i
            and len(v) > 0
            and v.min() >= 0
            and np.isfinite(v).all()
            and (v == np.floor(v)).all()
        )
        assert c.min() >= 0 and c.max() < len(ids) and len(np.unique(c)) == len(c)
        counts = np.bincount(lookup[c], weights=v, minlength=len(panel) + 1)
        assert counts.sum() > 0
        out.append([counts.sum(), *counts[1:]])
    frame = pd.DataFrame(out, index=rows, columns=["depth", *panel]).astype(int)
    print(len(frame), frame.depth.describe(), list(panel))
    frame.to_pickle("private/counts")
