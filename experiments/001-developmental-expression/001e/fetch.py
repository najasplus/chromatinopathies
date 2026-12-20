"""Bounded, single-attempt, identity-encoded metadata fetches. Single writer."""

import hashlib
import json
import resource
import signal
import subprocess
import time
from pathlib import Path

resource.setrlimit(resource.RLIMIT_AS, (3900000000, 3900000000))
signal.alarm(1800)
cache = Path("private")
cache.mkdir(exist_ok=True)
ledger = cache / "ledger.jsonl"


def get(name, url, limit=1000000, offset=None):
    pins = [
        json.loads(line)
        for line in Path("results/transfer.jsonl").read_text().splitlines()
    ]
    expected = next(r for r in pins if r.get("name") == name and "sha256" in r)
    assert expected["url"] == url and expected["offset"] == offset
    path = cache / name
    rows = (
        [json.loads(s) for s in ledger.read_text().splitlines()]
        if ledger.exists()
        else []
    )
    if path.exists():
        row = next(r for r in reversed(rows) if r.get("name") == name and "sha256" in r)
        assert row["url"] == url and row["offset"] == offset
        assert (
            hashlib.sha256(path.read_bytes()).hexdigest()
            == row["sha256"]
            == expected["sha256"]
        )
        return path
    reserve = limit + 100000
    if sum(r.get("reserve", 0) for r in rows) + reserve > 99000000:
        raise RuntimeError("Stage A reservation exceeded")

    def record(data):
        with ledger.open("a") as out:
            print(json.dumps(data), file=out)

    record({"reserve": reserve, "request": name})
    start = time.monotonic()
    tmp = cache / "partial"
    args = [
        "curl",
        "-sS",
        "--max-time",
        "50",
        "--max-filesize",
        str(limit),
        "-H",
        "Accept-Encoding: identity",
        "-D",
        str(cache / "headers"),
        "-o",
        str(tmp),
        "-w",
        "%{http_code} %{size_download}",
    ]
    if offset is not None:
        args += ["-r", f"{offset}-{offset + limit - 1}"]
    p = subprocess.run(args + [url], check=False, stdout=subprocess.PIPE, text=True)
    row = {
        "name": name,
        "url": url,
        "offset": offset,
        "status_bytes": p.stdout,
        "exit": p.returncode,
        "seconds": round(time.monotonic() - start, 3),
        "utc": time.strftime("%FT%TZ", time.gmtime()),
    }
    print(name, p.stdout)
    if not p.returncode and p.stdout.split()[0] == ("200" if offset is None else "206"):
        if offset is not None:
            headers = (cache / "headers").read_text().lower().splitlines()
            row["etag"] = next(s for s in headers if s.startswith("etag:"))
            row["range"] = next(s for s in headers if s.startswith("content-range:"))
            assert row["range"].startswith(
                f"content-range: bytes {offset}-{offset + limit - 1}/"
            )
            assert all(
                r["etag"] == row["etag"]
                for r in rows
                if r.get("url") == url and "etag" in r
            )
        row["sha256"] = hashlib.sha256(tmp.read_bytes()).hexdigest()
        if row["sha256"] != expected["sha256"]:
            record(row)
            raise RuntimeError(f"Source changed: {name}")
        tmp.replace(path)
    record(row)
    return path
