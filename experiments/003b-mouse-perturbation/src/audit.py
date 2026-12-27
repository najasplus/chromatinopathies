"""003B stage A. Never export cell identifiers or calculate genotype effects."""
from collections import Counter, defaultdict
import csv
import gzip
from itertools import permutations
import json
import math
from pathlib import Path
import re
import resource
import time

from fetch import acquire, CACHE

RESULTS = Path("results")


def table(path, rows):
    with path.open("w") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def libraries():
    with (CACHE / "sra").open() as f:
        runs = {r["Run"]: r for r in csv.DictReader(f)}
    with (CACHE / "runs").open() as f:
        ena = list(csv.DictReader(f, delimiter="\t"))
    if set(runs) != {r["run_accession"] for r in ena} or len(runs) != len(ena):
        raise ValueError("Run inventories disagree")
    by_sample = defaultdict(list)
    for record in ena:
        run = runs[record["run_accession"]]
        if (run["Experiment"], run["BioSample"]) != (record["experiment_accession"], record["sample_accession"]):
            raise ValueError("SRA/ENA identity mismatch")
        by_sample[run["SampleName"]].append(run)
    meta = (CACHE / "samples").read_text()
    result = []
    for block in meta.split("^SAMPLE = ")[1:]:
        gsm = block.splitlines()[0]
        group = by_sample[gsm]
        if not group or any(r["Experiment"] not in block or r["BioSample"] not in block for r in group):
            raise ValueError("Unlinked sequencing record")
        fields = dict(re.findall(r"^!Sample_characteristics_ch1 = ([^:]+): (.*)$", block, re.M))
        genotype = {"wild type": "WT", "SetD5 Het": "Het"}[fields["genotype"]]
        result.append(dict(gsm=gsm, experiment=group[0]["Experiment"], biosample=group[0]["BioSample"],
                           runs=len(group), genotype=genotype, strain=fields["strain"], index=fields["10x indices"],
                           prefix="unresolved", animal_or_pool="unknown", litter="unknown", sex="unknown",
                           preparation_batch="unknown"))
    if {r["gsm"] for r in result} != set(by_sample):
        raise ValueError("Unexpected samples")
    return result


def header_counts(header, expected):
    counts = Counter()
    seen = set()
    for cell in header[1:]:
        prefix, sep, barcode = cell.partition("_")
        if not (prefix and sep and barcode) or cell in seen:
            raise ValueError("Missing or duplicate sample_barcode")
        seen.add(cell)
        counts[prefix] += 1
    if len(counts) != expected:
        raise ValueError("Unexpected number of prefixes")
    return counts


def scan(rows, probe, expected, capture=None):
    header = next(rows)
    counts = header_counts(header, expected)
    if capture:
        capture(header)
    sums = [0.] * (len(header) - 1)
    genes = set()
    lo, hi = math.inf, -math.inf
    fractional = 0
    start = time.monotonic()
    for row in rows:
        if len(row) != len(header) or not row[0] or row[0] in genes:
            raise ValueError("Invalid width, duplicate or missing gene")
        genes.add(row[0])
        if capture:
            capture(row)
        for i, value in enumerate(map(float, row[1:])):
            if not math.isfinite(value):
                raise ValueError("Nonfinite value")
            if value < lo:
                lo = value
            if value > hi:
                hi = value
            if not value.is_integer():
                fractional += 1
            if value:
                # Check the documented scale only. No UMI reconstruction.
                sums[i] += math.expm1(value)
        if len(genes) == probe:
            print("probe rows", probe, "seconds", round(time.monotonic() - start, 3), flush=True)
    if not genes:
        raise ValueError("No features")
    scale_ok = all(math.isclose(x, 10000, abs_tol=1e-5, rel_tol=0) for x in sums)
    return counts, dict(features=len(genes), cells=len(sums), prefixes=len(counts),
                        missing=0, minimum=lo, maximum=hi, fractional=fractional,
                        min_scale=min(sums), max_scale=max(sums), lognormalize_compatible=scale_ok,
                        setd5_present="Setd5" in genes)


def candidate_maps(counts, records):
    # Even granting the apparent genotype tokens, suffixes are not a crosswalk.
    return [order for order in permutations(records)
            if all(p.startswith(r["genotype"]) for p, r in zip(counts, order))]


def design_summary(counts, records):
    groups = Counter(r["genotype"] for r in records)
    maps = candidate_maps(counts, records)
    linked = {r["animal_or_pool"] for r in records if r["animal_or_pool"] != "unknown"}
    if len(maps) != 1 or len(linked) != len(records):
        decision = "STOP_unverified_biological_units"
    else:
        decision = "REVIEW_units_and_confounding"
    return dict(libraries=len(records), runs=sum(r["runs"] for r in records),
                WT=groups["WT"], Het=groups["Het"], candidate_bijections=len(maps),
                documented_animal_links=len(linked), decision=decision)


def main(capture=None):
    config = json.loads(Path("config.yaml").read_text())
    acquire("series samples runs files sra pmc methods sheet2 sheet3 sheet4 matrix".split(), False)
    records = libraries()
    if Counter(r["genotype"] for r in records) != dict.fromkeys(["WT", "Het"], config["per_genotype"]):
        raise ValueError("Unexpected design")
    with gzip.open(CACHE / "matrix", "rt", newline="") as f:
        counts, stats = scan(csv.reader(f, strict=True), config["probe_rows"], config["libraries"], capture)
    summary = design_summary(counts, records)
    for record in records:
        record["candidate_prefixes"] = ",".join(sorted(
            p for p in counts if p.startswith(record["genotype"])))
    table(CACHE / "crosswalk.tsv", records)
    table(CACHE / "prefixes.tsv", [dict(prefix=p, cells=n) for p, n in counts.items()])
    RESULTS.mkdir(exist_ok=True)
    table(RESULTS / "matrix_audit.tsv", [stats])
    table(RESULTS / "sample_audit.tsv", [summary])
    print(stats, summary, "peak KiB", resource.getrusage(0).ru_maxrss)
    return stats, summary


if __name__ == "__main__":
    main()
