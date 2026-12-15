"""Coalesce Ramos ranges identified in layout.log."""

import access as a
from concurrent.futures import ThreadPoolExecutor

a.begin()
a.select("1").close()
block = 1048576


def fetch(pair):
    start, end = pair
    req = a.Request(a.source.URL, headers={"Range": f"bytes={start}-{end}"})
    with a.urlopen(req, timeout=60) as r:
        assert r.status == 206 and r.headers["ETag"] == '"' + a.C["etag"] + '"'
        assert r.headers["Content-Range"] == f"bytes {start}-{end}/{a.C['size']}"
        b = r.read(end - start + 1)
        assert len(b) == end - start + 1
        for offset in range(0, len(b), block):
            path = a.cache / ("1_" + str(start + offset))
            tmp = path.with_suffix(".tmp")
            tmp.write_bytes(b[offset : offset + block])
            tmp.replace(path)


with ThreadPoolExecutor(6) as pool:
    jobs = []
    for i in range(3760, 4584, 8):
        if all((a.cache / ("1_" + str(j * block))).exists() for j in range(i, i + 8)):
            continue
        a.reserve(8 * block)
        jobs.append(pool.submit(fetch, (i * block, (i + 8) * block - 1)))
    for job in jobs:
        job.result()
