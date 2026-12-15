import access

access.begin()
with access.select("1") as f:
    for k in ["data", "indices"]:
        a = f["raw/X/" + k]
        print(k, a.shape, a.chunks, a.dtype)
    v = f["raw/var"]
    print(list(v), v["_index"].shape)
    ids = v["_index"].asstr()[:].tolist()
    print({k: ids.index(g) if g in ids else None for k, g in access.C["genes"].items()})
    orig = access.Reader.fetch

    def trace(self, start):
        print(start, end=" ")
        return orig(self, start)

    access.Reader.fetch = trace
    for i in [512597049, 600000000, 700000000, 800000000, 858353931]:
        for k in ["data", "indices"]:
            f["raw/X/" + k][i]
            print(k, i)
