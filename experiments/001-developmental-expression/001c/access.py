"""Persistent payload reservations, including failures. Run one process at a time."""

import atexit
import fcntl
import os
import resource
import sys
import time
from pathlib import Path
from urllib.request import Request, urlopen

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import source

C = source.C
cache = Path("private")
start = time.monotonic()


def begin():
    global lock
    source.limits()
    os.umask(0o077)
    cache.mkdir(exist_ok=True)
    lock = (cache / "lock").open("a")
    fcntl.flock(lock, fcntl.LOCK_EX)
    atexit.register(
        lambda: print(
            "seconds",
            round(time.monotonic() - start, 2),
            "peak_KiB",
            resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            "cumulative_reserved",
            used(),
        )
    )


def used():
    # Allow for initial release index and preflight probes.
    return (
        10000000 + sum(int(x) for x in (cache / "ledger").read_text().splitlines())
        if (cache / "ledger").exists()
        else 10000000
    )


def reserve(n):
    if n <= 0 or used() + n > 1980000000:
        raise OSError("transfer budget")
    with (cache / "ledger").open("a") as out:
        print(n, file=out, flush=True)
        os.fsync(out.fileno())


class Reader(source.Census):
    def fetch(self, start):
        path = cache / (tag + str(start))
        size = min(self.block, C["size"] - start)
        if not path.exists():
            expected = size
            if tag == "2_" and (cache / (tag + str(start - self.block))).exists():
                size = min(8 * self.block, C["size"] - start)
            reserve(size)
            end = start + size - 1
            req = Request(source.URL, headers={"Range": f"bytes={start}-{end}"})
            with urlopen(req, timeout=30) as r:
                if (
                    r.status != 206
                    or r.headers.get("Content-Range")
                    != f"bytes {start}-{end}/{C['size']}"
                    or r.headers.get("ETag") != '"' + C["etag"] + '"'
                ):
                    raise OSError("range/version mismatch")
                data = r.read(size)
                if len(data) != size:
                    raise OSError("short read")
                tmp = cache / "partial"
                for offset in range(0, size, self.block):
                    tmp.write_bytes(data[offset : offset + self.block])
                    tmp.replace(cache / (tag + str(start + offset)))
                size = expected
        data = path.read_bytes()
        if len(data) != size:
            raise OSError("cache length")
        return data


def select(i):
    global tag
    tag = i + "_"
    source.URL, C["size"], C["etag"] = {
        "1": (
            "https://datasets.cellxgene.cziscience.com/44aa77ee-b420-4aaf-9d8c-4874b558faa7.h5ad",
            5976101599,
            "c6555d89258d7668fc4a12da05d88e09-713",
        ),
        "2": (
            "https://humancellatlas.s3.amazonaws.com/file/1b9da5de9d2f95b0554c775c51504d444bed4763080280ccf2afaa7c12afbb32.sha256",
            11560649457,
            "f41fbbcd277ce5f7ef6c572d0529c052-44",
        ),
    }[i]
    import h5py

    return h5py.File(Reader(), "r")


if __name__ == "__main__":
    begin()
    with select(sys.argv[1]) as f:
        print(list(f)[:25])
        for k in [
            "obs",
            "raw",
            "X",
            "col_attrs",
            "row_attrs",
            "matrix",
            "cells",
            "genes",
            "layers",
        ]:
            if k in f:
                x = f[k]
                print(k, list(x)[:100] if hasattr(x, "keys") else (x.shape, x.chunks))
