"""Read only requested blocks of a pinned Census H5AD."""
import io
import json
import resource
import signal
from functools import lru_cache
from pathlib import Path
from urllib.request import Request, urlopen

C = json.loads(Path(__file__).with_name('config.json').read_text())
URL = ('https://cellxgene-census-public-us-west-2.s3.us-west-2.amazonaws.com/'
       f"cell-census/{C['release']}/h5ads/{C['dataset']}.h5ad")


def limits():
    signal.alarm(min(1800, C['seconds']))
    limit = min(3900000000, C['memory'])
    resource.setrlimit(resource.RLIMIT_AS, (limit, limit))


class Census(io.RawIOBase):
    pos = reserved = 0
    block = 1048576

    def seek(self, offset, whence=0):
        self.pos = (0, self.pos, C['size'])[whence] + offset
        return self.pos

    def tell(self):
        return self.pos

    @lru_cache(maxsize=256)
    def fetch(self, start):
        end = min(start + self.block, C['size']) - 1
        size = end - start + 1
        if self.reserved + size > min(C['bytes'], 1900000000):
            raise OSError('download budget exhausted')
        self.reserved += size
        req = Request(URL, headers={'Range': f'bytes={start}-{end}'})
        with urlopen(req, timeout=20) as r:
            if (r.status != 206 or r.headers.get('Content-Range') !=
                    f"bytes {start}-{end}/{C['size']}" or
                    r.headers.get('ETag') != '"'+C['etag']+'"'):
                raise OSError('unexpected range or version')
            data = r.read(size)
            if len(data) != size:
                raise OSError('short read')
            return data

    def readinto(self, buf):
        n = 0
        while n < len(buf) and self.pos < C['size']:
            off = self.pos % self.block
            data = self.fetch(self.pos-off)[off:off+len(buf)-n]
            buf[n:n+len(data)] = data
            self.pos += len(data)
            n += len(data)
        return n
