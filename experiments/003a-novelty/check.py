"""Descriptive audit of the published 003A workbooks. Run from repository root."""
import csv
import hashlib
import itertools
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict
from pathlib import Path
from statistics import mean

with open("literature/003a-2026-12-20.sources.tsv") as manifest:
    files = {r["path"]: r["sha256"] for r in csv.DictReader(manifest, delimiter="\t")}


def rows(book, sheet):
    path, = [p for p in files if f"MOESM{book}_" in p]
    assert hashlib.sha256(Path(path).read_bytes()).hexdigest() == files[path]
    with zipfile.ZipFile(path) as z:
        strings = ["".join(s.itertext()) for s in ET.fromstring(z.read("xl/sharedStrings.xml"))]
        with z.open(f"xl/worksheets/sheet{sheet}.xml") as src:
            for _, row in ET.iterparse(src):
                if not row.tag.endswith("}row"):
                    continue
                values = []
                for i, cell in enumerate(row):
                    assert cell.get("r") == chr(65+i) + row.get("r")
                    val = cell.findtext("{*}v")
                    values.append(strings[int(val)] if cell.get("t") == "s" else val)
                if row.get("r") != "1":
                    yield values
                row.clear()


states = ["SNaPs", "DIV7_iGLUTs", "DIV21_iGLUTs", "iGABAs"]
panel = defaultdict(set)
r = {}
for row, source in zip(rows(4, 2), rows(8, 3), strict=True):
    assert row == source[1:]
    a, b, cor, _ = row
    state, gene = a.rsplit("_", 1)
    panel[state].add(gene)
    r[a, b] = float(cor)
assert len(r) == 72 * 71 and all(a != b and r[b, a] == v for (a, b), v in r.items())
genes = sorted(set.intersection(*panel.values()))
assert len(genes) == 9 and set(panel) == set(states)


def within(s, targets):
    return mean(r[s+"_"+g, s+"_"+h] for g, h in itertools.combinations(targets, 2))


def contrast(ss, gg, focus=None):
    profiles = list(itertools.product(ss, focus or gg))
    w = mean(r[s+"_"+g, s+"_"+h] for s, g in profiles for h in gg if g != h)
    t = mean(r[s+"_"+g, u+"_"+g] for s, g in profiles for u in ss if u != s)
    return tuple(round(x, 6) for x in (w, t, w-t))


print("Within-state mean r: common nine, all available")
for s in states:
    print(s, round(within(s, genes), 6), round(within(s, sorted(panel[s])), 6))
print("Within state, same target across states, difference")
for ss in (states, states[:3], states[1:3]):
    print(ss, contrast(ss, genes))
for g in genes:
    print(g, contrast(states, genes, [g]), "omitting", g,
          contrast(states, [h for h in genes if h != g]))

hits = defaultdict(list)
totals = defaultdict(int)
for marker, _, _, _, direction, _, _, _, het, adj, g in rows(4, 3):
    totals[g] += 1
    if direction in ("++++", "----") and float(het) > .05 and float(adj) < .05:
        hits[g].append(marker)
for g in genes:
    print("Data 1-B", g, totals[g], len(hits[g]), "self", g in hits[g])

print("SETD5 passing markers", sorted(hits["SETD5"]))
sets = defaultdict(dict)
counts = defaultdict(int)
numeric = defaultdict(int)
for _, group, gene, z, p in itertools.chain(rows(4, 4), rows(4, 5)):
    state, sign = group.rsplit("_", 1)
    counts[state] += 1
    if gene.isdigit():
        numeric[state] += 1
        continue  # ambiguous spreadsheet identifiers, keep in row totals
    assert gene not in sets[state]
    sets[state][gene] = sign
print("State, rows, numeric labels, retained, shared with day 21, concordant")
for s in states:
    data, ref = sets[s], sets["DIV21_iGLUTs"]
    common = data.keys() & ref.keys()
    print(s, counts[s], numeric[s], len(data), len(common),
          sum(ref[g] == data[g] for g in common))

scores = defaultdict(dict)
for row in rows(8, 5):
    group = frozenset(row[0].split("_"))
    if 2 <= len(group) <= 5 and group.issubset(genes):
        state = row[15]
        assert group not in scores[state]
        scores[state][group] = float(row[16]), float(row[3])/float(row[13])
print("Fig2_C state, combinations, mean prop.converge, mean n_fdr/nDEGs")
for s, values in scores.items():
    assert len(values) == 372
    print(s, len(values), *[round(mean(col), 6) for col in zip(*values.values())])

# Cholesky diagnostic for the 36 x 36 balanced correlation matrix.
labels = [s+"_"+g for s in states for g in genes]
lower = []
for i, a in enumerate(labels):
    line = []
    for j in range(i):
        line.append((r[a, labels[j]] - sum(x*y for x, y in zip(line, lower[j]))) / lower[j][j])
    pivot = 1 - sum(x*x for x in line)
    if pivot <= 1e-10:
        print("Gram check stopped at", a, "pivot", round(pivot, 8))
        break
    lower.append(line + [pivot**0.5])
else:
    print("Positive definite balanced matrix. Common gene universe still unverified.")

if len(lower) == len(labels):
    unit = {name: v + [0.]*(len(labels)-len(v)) for name, v in zip(labels, lower)}
    centered = {}
    for s in states:
        centroid = list(map(mean, zip(*(unit[s+"_"+g] for g in genes))))
        for g in genes:
            v = [x-y for x, y in zip(unit[s+"_"+g], centroid)]
            norm = sum(x*x for x in v)**.5
            centered[s, g] = [x/norm for x in v]
    print("Centered cosines: six-pair mean, iGLUT pair")
    for g in genes:
        pairs = {(s,t): sum(x*y for x,y in zip(centered[s,g], centered[t,g]))
                 for s,t in itertools.combinations(states, 2)}
        print(g, round(mean(pairs.values()), 6), round(pairs[states[1],states[2]], 6))
        if g == "SETD5":
            for pair, val in pairs.items():
                print(*pair, round(val, 6), "original", round(r[tuple(s+"_"+g for s in pair)], 6))
            for s in states:
                print("omit", s, round(mean(v for k,v in pairs.items() if s not in k), 6))

# Post hoc specificity check. Absence from a selected table is not a null.
print("SETD5 candidate, same-sign peers in 1-B, same-sign pooled states in 1-C/D")
reported = list(rows(4, 3))
for gene in sorted(hits["SETD5"]):
    direction, = [v[4] for v in reported if v[0] == gene and v[-1] == "SETD5"]
    peers = sorted(v[-1] for v in reported if v[0] == gene and v[-1] != "SETD5"
                   and v[4] == direction)
    sign = "up" if direction == "++++" else "down"
    print(gene, peers, [s for s in states if sets[s].get(gene) == sign])
