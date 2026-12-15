import access

access.begin()
with access.select("2") as f:
    for (
        k
    ) in "Age Donor Chemistry Region Tissue Class CellClass AnnotationName Clusters Expression".split():
        x = f["shoji/" + k]
        print(k, x.shape, x.dtype, x.chunks)
        if k not in ("Donor", "Expression"):
            print(x[:3])
