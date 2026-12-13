import csv
import math
from collections import defaultdict
from pathlib import Path
from source import C


def summarize(rows):
    groups = defaultdict(list)
    for key, total, counts in rows:
        if total <= 0 or sum(counts.values()) > total:
            raise ValueError('invalid library')
        groups[key].append((total, counts))
    donors = {d: f'D{i:02}' for i,d in enumerate(sorted({k[0] for k in groups}),1)}
    for (d,*meta), cells in sorted(groups.items()):
        n = len(cells)
        lib = sum(t for t,_ in cells)
        for g in C['genes']:
            values = [c[g] for _,c in cells if g in c]
            if values and len(values)!=n:
                raise ValueError('inconsistent features')
            stats = ['NA']*4
            if values:
                stats = [sum(v>0 for v in values)/n,
                         sum(1e4*c[g]/t for t,c in cells)/n,
                         sum(values), 1e6*sum(values)/lib]
            yield [donors[d], *meta, n, lib, math.log(lib), g, *stats]


def save(rows):
    out = Path('results')
    out.mkdir(exist_ok=True)
    with (out/'summary.csv').open('w', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow('donor tissue cell_type stage assay suspension cells library log_offset gene detected_fraction mean_cp10k count cpm'.split())
        writer.writerows(summarize(rows))
