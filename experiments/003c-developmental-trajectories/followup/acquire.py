"""Sequential, single-writer metadata acquisition. Run from study directory."""
import csv, datetime, hashlib, pathlib, resource, sys, time, urllib.request, urllib.error

P = pathlib.Path
ledger = P('attempts.tsv')
cache = P('../../cache')
cap = 84_038_048

class Direct(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None

def append(row):
    with ledger.open('a') as f:
        csv.writer(f, delimiter="\t", lineterminator="\n").writerow(row)

def acquire(key, url, limit):
    rows = list(csv.DictReader(ledger.open(),delimiter='\t'))
    if any(r['id']==key for r in rows):
        return
    if sum(int(r['charged']) for r in rows)+limit > cap:
        raise RuntimeError('metadata budget')
    start = time.monotonic()
    stamp = datetime.datetime.now(datetime.UTC).isoformat()
    dest = cache/key
    dest.mkdir()
    status, length, etag, note = 'error','','',''
    data = b''
    charge = limit
    try:
        try:
            response = urllib.request.build_opener(Direct).open(urllib.request.Request(url,headers={'Range':'bytes=0-4095'} if key.startswith('range') else {}), timeout=30)
        except urllib.error.HTTPError as error:
            response = error
        with response as r:
            status = r.status
            length = r.headers.get('Content-Length','')
            etag = r.headers.get('ETag','')
            note = r.headers.get('Location','') or r.headers.get('Content-Range','')
            if not length or int(length)<=limit:
                data = r.read(limit)
                if len(data)<limit and (not length or int(length)==len(data)):
                    charge = len(data)
                else:
                    note = 'partial or at cap'
            else:
                note = 'oversized'
    except Exception as e:
        note = str(e)
    (dest/'body').write_bytes(data)
    row = [key,stamp,status,length,len(data),charge,hashlib.sha256(data).hexdigest(),etag,
           round(time.monotonic()-start,3),resource.getrusage(0).ru_maxrss,note]
    append(row)
    print(key,status,len(data),note,flush=True)

if __name__=='__main__':
    resource.setrlimit(resource.RLIMIT_AS,(3900000000,3900000000))
    cache.mkdir(exist_ok=True)
    if not ledger.exists():
        append('id utc status advertised bytes charged sha256 etag seconds peak_KiB note'.split())
    for line in P('sources.tsv').read_text().splitlines():
        key,url,*size = line.split('\t')
        if not sys.argv[1:] or key in sys.argv[1:]:
            acquire(key,url,int(size[0]) if size else 3000000)
