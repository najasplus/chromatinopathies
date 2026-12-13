"""Bounded descriptive pilot. No cell-level files."""
import random
from collections import Counter, defaultdict
from source import C, Census, limits


def column(obs, key, sl):
    v = obs[key]
    if not hasattr(v, 'keys'):
        return v[sl]
    labels = v['categories'].asstr()[:]
    return [labels[i] if i >= 0 else '' for i in v['codes'][sl]]


def acquire(f):
    import numpy as np
    x = f['raw/X']
    assert x.attrs['encoding-type'] == 'csr_matrix'
    n, m = x.attrs['shape']
    ids = list(f['raw/var/_index'].asstr()[:])
    assert len(set(ids)) == len(ids) == m
    panel = {ids.index(v): k for k, v in C['genes'].items() if v in ids}
    print('Missing features', sorted(set(C['genes']) - set(panel.values())))
    rng = random.Random(C['seed'])
    fields = 'donor_id tissue cell_type development_stage assay suspension_type disease is_primary_data'
    groups = defaultdict(list)
    exclusions = Counter()
    for start in sorted(rng.sample(range(0, int(n)-999, 1000), 5)):
        print('Window', start)
        sl = slice(start, start+1000)
        cols = [column(f['obs'], k, sl) for k in fields.split()]
        for i, row in enumerate(zip(*cols)):
            if not row[-1] or row[-2] != 'normal' or row[4] != 'sci-RNA-seq3':
                exclusions['source'] += 1
            elif any(v in ('', 'unknown', 'na') for v in row[:6]):
                exclusions['metadata'] += 1
            else:
                groups[row[:6]].append(start+i)
    if not groups:
        raise ValueError('no eligible observations')
    mode = max(('cell','nucleus'), key=lambda t: sum(len(v) for k,v in groups.items() if k[-1]==t))
    strata = {k:v for k,v in groups.items() if k[-1]==mode}
    exclusions['other suspension'] = 5000-sum(exclusions.values())-sum(map(len,strata.values()))
    for v in strata.values():
        rng.shuffle(v)
    selected = {}
    while strata and len(selected) < min(5000, C['cells']):
        for k in list(strata):
            selected[strata[k].pop()] = k
            if not strata[k]:
                del strata[k]
            if len(selected) >= min(5000, C['cells']):
                break
    print('Selected', len(selected), mode, exclusions)
    rows = []
    for i,k in sorted(selected.items()):
        a,b = x['indptr'][i:i+2]
        data = x['data'][a:b]
        if not (np.isfinite(data).all() and (data>=0).all() and (data==np.floor(data)).all()):
            raise ValueError('invalid raw counts')
        total = int(data.sum(dtype=np.float64))
        if not total:
            exclusions['empty'] += 1
            continue
        counts = dict.fromkeys(panel.values(), 0)
        for j,c in zip(x['indices'][a:b],data):
            if j in panel:
                counts[panel[j]] += int(c)
        rows.append((k,total,counts))
    print('Retained', len(rows), exclusions)
    return rows


if __name__ == '__main__':
    limits()
    import h5py
    s = Census()
    try:
        with h5py.File(s,'r') as f:
            rows = acquire(f)
        from report import save
        save(rows)
    finally:
        print('Reserved bytes', s.reserved)
