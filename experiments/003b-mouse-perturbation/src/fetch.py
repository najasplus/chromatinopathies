"""Bounded acquisition and hash-checked replay. Run from the experiment directory."""
import csv
import hashlib
from pathlib import Path
import resource
import signal
import subprocess
import sys
import time

CACHE = Path("data")
LOG = CACHE / "ledger.tsv"


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def acquire(names, online):
    resource.setrlimit(resource.RLIMIT_AS, (3900000000, 3900000000))
    signal.alarm(1800)
    CACHE.mkdir(exist_ok=True)
    records = list(csv.reader(LOG.read_text().splitlines(), delimiter="\t")) if LOG.exists() else []
    # Reserve the full cap before each transfer, even on failure/interruption.
    reserved = 2000000 + sum(int(row[2]) for row in records)
    start = time.monotonic()
    with open("sources.tsv") as f:
        sources = {r["id"]: r for r in csv.DictReader(f, delimiter="\t")}
    for name in names:
        url = sources[name]["url"]
        cap = int(sources[name]["max_bytes"])
        path = CACHE / name
        if path.exists():
            if not any(r[1] == name and r[3] == url and r[4:] == [digest(path)] for r in records):
                raise ValueError(f"Unverified cache for {name}")
            print(name, "verified", path.stat().st_size)
            continue
        if not online:
            raise FileNotFoundError(path)
        reserved += cap
        if reserved > 2000000000:
            raise ValueError("Transfer budget exhausted")
        stamp = time.strftime("%FT%TZ", time.gmtime())
        with LOG.open("a") as log:
            print(stamp, name, cap, url, sep="\t", file=log)
        tmp = path.with_suffix(".part")
        timeout = min(600, int(1790 - (time.monotonic() - start)))
        if timeout <= 0:
            raise TimeoutError
        proc = subprocess.run(["curl", "-q", "-fsS", "--max-time", str(timeout),
                               "--max-filesize", str(cap), "-o", str(tmp),
                               "-w", "%{http_code} %{size_download}", url],
                              stdout=subprocess.PIPE, text=True)
        sha = digest(tmp) if not proc.returncode else "failed"
        with LOG.open("a") as log:
            print(stamp, name, 0, url, sha, sep="\t", file=log)
        if not proc.returncode:
            tmp.replace(path)
        print(stamp, name, proc.stdout, sha, flush=True)
    print("reserved", reserved, "peak KiB (parent, child)",
          *(resource.getrusage(k).ru_maxrss for k in (0, -1)))


if __name__ == "__main__":
    acquire(sys.argv[2:], sys.argv[1] == "--fetch")
