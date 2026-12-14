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
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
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
    if n <= 0 or used() + n > (210000000 if cache.name == "soma" else 1690000000):
        raise OSError("transfer budget")
    with (cache / "ledger").open("a") as out:
        print(n, file=out, flush=True)
        os.fsync(out.fileno())


class Reader(source.Census):
    def fetch(self, start):
        path = cache / str(start)
        size = min(self.block, C["size"] - start)
        if not path.exists():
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
                tmp.write_bytes(data)
                tmp.replace(path)
        data = path.read_bytes()
        if len(data) != size:
            raise OSError("cache length")
        return data


if __name__ == "__main__":
    begin()
    import h5py

    with h5py.File(Reader(), "r") as f:
        print(list(f["obs"]), list(f["raw/var"]), list(f["uns"]))
        for key in ["data", "indices", "indptr"]:
            x = f["raw/X/" + key]
            print(key, x.shape, x.dtype, x.chunks, x.compression)
        for key in "development_stage development_stage_ontology_term_id assay suspension_type disease".split():
            print(key, f["obs/" + key + "/categories"].asstr()[:])
