"""Normalized-only analysis; requires verified biological units and human review."""
import csv
import gzip
import json
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import resource
from statistics import fmean

import audit
from audit import RESULTS, table
from fetch import CACHE

SAMPLES = ("W1", "W2", "H1", "H2")
NEURONS = ("excitatory", "inhibitory")
OTHER = ("unknown", "ambiguous")
VERIFIED_RESULTS = RESULTS / "verified"


def prefixes(header):
    keys = [x.partition("_")[0] for x in header[1:]]
    groups = [sorted({k for k in keys if k.startswith(g)}) for g in ("WT", "Het")]
    if len(set(keys)) != 4 or [len(g) for g in groups] != [2, 2]:
        raise ValueError("Require two prefixes per genotype")
    aliases = dict(zip(groups[0] + groups[1], SAMPLES, strict=True))
    return [aliases[k] for k in keys]


def gate(settings, stats, summary):
    if not (summary.get("decision") == "PASS_verified_biological_units"
            and summary.get("candidate_bijections") == 1
            and summary.get("documented_animal_links") == 4
            and summary.get("libraries") == 4
            and summary.get("WT") == summary.get("Het") == 2
            and summary.get("runs") == 48):
        raise ValueError("STOP_unverified_biological_units: downstream analysis prohibited")
    if not (stats.get("lognormalize_compatible") and stats.get("fractional")
            and stats.get("minimum", -1) >= 0
            and stats.get("cells") == settings["cells"]
            and stats.get("features") == settings["features"]):
        raise ValueError("Normalized analysis unsupported")


def marker_hits(values, config):
    settings = config["conditional_normalized"]
    minimum = settings["minimum_positive"]
    return [state for state, genes in config["markers"].items()
             if sum(values[g] > 0 for g in genes) >= minimum.get(state, minimum["default"])]


def annotate(values, config):
    calls = marker_hits(values, config)
    settings = config["conditional_normalized"]
    fine = calls[0] if len(calls) == 1 else ("ambiguous" if calls else "unknown")
    return fine, settings["parents"].get(fine, fine)


def tier(counts, config):
    for level in ("primary", "relaxed"):
        if min(counts) >= config[level]["cells"]:
            return level
    return "insufficient"


def delta(x):
    w1, w2, h1, h2 = x
    return (h1 + h2 - w1 - w2) / 2


def contrasts(values):
    out = dict(zip(SAMPLES, values, strict=True))
    out["Het_minus_WT"] = delta(values)
    for h, w in product(SAMPLES[2:], SAMPLES[:2]):
        out[f"{h}_minus_{w}"] = out[h] - out[w]
    return out


def describe(labels, ids, modules, config):
    parents = config["conditional_normalized"]["parents"]
    coverage, composition, programs = [], [], []
    totals = Counter(ids)
    qc = [dict(sample=s, supplied=totals[s], retained=totals[s],
               cycling=sum(labels[i][2] for i, key in enumerate(ids) if key == s))
          for s in SAMPLES]
    eligible = {}
    for resolution, index in (("broad", 1), ("fine", 0)):
        cells = defaultdict(list)
        for i, (sample, label) in enumerate(zip(ids, labels, strict=True)):
            cells[label[index], sample].append(i)
            cells["all", sample].append(i)
        states = list(config["markers"])
        if resolution == "broad":
            states = list(dict.fromkeys(parents.get(s, s) for s in states))
        for state in [*states, *OTHER, "all"]:
            groups = [cells[state, s] for s in SAMPLES]
            counts = list(map(len, groups))
            level = tier(counts, config) if state not in OTHER else "unassigned"
            if state != "all":
                coverage.append(dict(resolution=resolution, state=state,
                                     **dict(zip(SAMPLES, counts)), coverage=level))
                if resolution == "broad":
                    if level in ("primary", "relaxed"):
                        eligible[state] = (level, groups)
                    for denom in (["all", "neurons"] if state in NEURONS else ["all"]):
                        sizes = [totals[s] if denom == "all" else
                                 sum(len(cells[n, s]) for n in NEURONS) for s in SAMPLES]
                        if min(sizes):
                            pct = [100 * n / d for n, d in zip(counts, sizes)]
                            composition.append(dict(state=state, denominator=denom, **contrasts(pct)))
            if level in ("primary", "relaxed") and (resolution == "broad" or state in parents):
                for module, scores in modules.items():
                    means = [fmean(scores[i] for i in group) for group in groups]
                    programs.append(dict(resolution=resolution, state=state, coverage=level,
                                         module=module, **contrasts(means)))
    for name, rows in [("qc_summary", qc), ("state_coverage", coverage),
                       ("composition", composition), ("modules", programs)]:
        table(VERIFIED_RESULTS / f"{name}.tsv", rows)
    return eligible


def profiles(values, eligible):
    means = {}
    for state, (level, groups) in eligible.items():
        means[state] = [fmean(values[i] for i in group) for group in groups]
        yield level, state, "", means[state]
    for a, b in combinations(means, 2):
        level = "relaxed" if "relaxed" in (eligible[a][0], eligible[b][0]) else "primary"
        yield level, a, b, [x - y for x, y in zip(means[a], means[b])]


def effects(header, eligible):
    with gzip.open(CACHE / "matrix", "rt") as source, (VERIFIED_RESULTS / "effects.tsv").open("w") as out:
        rows = csv.reader(source)
        if next(rows) != header:
            raise ValueError("Column order changed")
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow(["gene", "coverage", "state", "subtract_state", *SAMPLES, "Het_minus_WT"])
        for row in rows:
            values = list(map(float, row[1:]))
            for level, a, b, x in profiles(values, eligible):
                writer.writerow([row[0], level, a, b, *(f"{v:.10g}" for v in [*x, delta(x)])])


def overlap(markers, ids, config):
    """Post hoc diagnostic. Overlapping calls never enter the expression analysis."""
    parents = config["conditional_normalized"]["parents"]
    totals = Counter(ids)
    hits = Counter()
    for i, sample in enumerate(ids):
        calls = marker_hits({g: vals[i] for g, vals in markers.items()}, config)
        for state in {parents.get(c, c) for c in calls}:
            hits[state, sample] += 1
    rows = []
    for state in dict.fromkeys(parents.get(c, c) for c in config["markers"]):
        pct = [100 * hits[state, s] / totals[s] for s in SAMPLES]
        rows.append(dict(state=state, **contrasts(pct)))
    table(VERIFIED_RESULTS / "posthoc_overlap.tsv", rows)


def main():
    config = json.loads(Path("config.yaml").read_text())
    genes = {g for panel in ("markers", "modules") for group in config[panel].values() for g in group}
    markers = {}
    header = []

    def capture(row):
        if not header:
            header.extend(row)
        elif row[0] in genes:
            markers[row[0]] = list(map(float, row[1:]))

    stats, summary = audit.main(capture)
    gate(config["conditional_normalized"], stats, summary)
    if genes - markers.keys():
        raise ValueError(f"Missing features: {sorted(genes - markers.keys())}")
    labels = []
    modules = defaultdict(list)
    for i in range(stats["cells"]):
        values = {g: markers[g][i] for g in genes}
        labels.append((*annotate(values, config), all(values[g] > 0 for g in config["modules"]["cycling"])))
        for module, features in config["modules"].items():
            modules[module].append(fmean(values[g] for g in features))
    ids = prefixes(header)
    VERIFIED_RESULTS.mkdir(parents=True, exist_ok=True)
    eligible = describe(labels, ids, modules, config)
    overlap(markers, ids, config)
    if not eligible:
        raise ValueError("No supported shared states")
    effects(header, eligible)
    print("Verified-unit normalized analysis, peak KiB", resource.getrusage(0).ru_maxrss)


if __name__ == "__main__":
    main()
