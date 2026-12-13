"""Summarize feasibility and plot sampled detection, weighting donors equally."""
import csv
from collections import defaultdict
from html import escape
from pathlib import Path
from statistics import median


def coverage(rows):
    eligible = defaultdict(lambda: defaultdict(set))
    totals = defaultdict(lambda: defaultdict(lambda: [0,0]))
    for r in rows:
        if r['gene'] != 'SETD5' or r['count'] == 'NA':
            continue
        d, t, n = r['donor'], r['tissue'], int(r['cells'])
        pair = totals[t][d]
        pair[0] += n
        pair[1] += round(n*float(r['detected_fraction']))
        if n >= 30:
            eligible[r['stage'], r['cell_type']][t].add(d)
    passed = any(sum(len(ds)>=3 for ds in tissues.values())>=2
                 for tissues in eligible.values())
    return totals, passed


def main():
    out = Path('results')
    with (out/'summary.csv').open() as f:
        totals, passed = coverage(csv.DictReader(f))
    print('Coverage gate', passed)
    print('Distinct donor labels',len(set().union(*totals.values())))
    if not totals:
        raise ValueError('no SETD5 data')
    height = 115+34*len(totals)
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="850" height="{height}">',
           '<rect width="100%" height="100%" fill="#f7fafc"/>',
           '<g font-family="sans-serif" fill="#16364b" font-size="15">',
           '<text x="20" y="30" font-size="21">SETD5 detection in sampled tissues</text>',
           '<text x="20" y="56">Median across donors · all sampled cell types and stages combined · bars span 0–100%</text>']
    for i,(t,ds) in enumerate(sorted(totals.items())):
        y = 90+i*34
        p = median(k/n for n,k in ds.values())
        n = sum(v[0] for v in ds.values())
        print(t,len(ds),n,round(p,4))
        svg.extend([f'<text x="20" y="{y}">{escape(t)}</text>',
                    f'<rect x="290" y="{y-13}" width="270" height="14" fill="#dbe7ee"/>',
                    f'<rect x="290" y="{y-13}" width="{270*p}" height="14" fill="#057e78"/>',
                    f'<text x="575" y="{y}">{p:.1%} · {len(ds)} donor(s) · {n} cells</text>'])
    (out/'detection.svg').write_text('\n'.join(svg+['</g></svg>']))


if __name__ == '__main__':
    main()
