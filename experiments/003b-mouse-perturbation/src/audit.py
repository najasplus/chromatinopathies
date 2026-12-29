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

from fetch import acquire, CACHE, digest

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
            if all(p.startswith(r["genotype"]) and r.get("prefix", "unresolved") in
                   ("unresolved", p) for p, r in zip(counts, order))]


def reviewed_records(counts, records, review):
    """Validate an explicit crosswalk, not a permutation inferred from genotype."""
    if not isinstance(review, dict) or review.get("human_approved") is not True or review.get("independence_verified") is not True:
        raise ValueError("Missing human approval or independent unit verification")
    for field in ("approved_by", "approved_on", "independence_verified_by", "independence_verified_on"):
        if not isinstance(review.get(field), str) or not review[field].strip():
            raise ValueError("Missing review provenance")
    rows = review.get("mapping")
    if not isinstance(rows, list) or len(rows) != len(records) or any(not isinstance(r, dict) for r in rows):
        raise ValueError("Incomplete mapping")
    for row in rows:
        for field in ("prefix", "gsm", "fetus_id", "genotype"):
            if not isinstance(row.get(field), str) or not row[field].strip() or row[field].strip().lower() in {"unknown", "unresolved", "ambiguous", "na", "n/a"}:
                raise ValueError("Incomplete or ambiguous mapping")
        if row.get("unit_type") != "individual_fetus":
            raise ValueError("Pooling or unknown unit type")
    if ({r["prefix"] for r in rows} != set(counts) or
            {r["gsm"] for r in rows} != {r["gsm"] for r in records} or
            len({r["fetus_id"] for r in rows}) != len(records)):
        raise ValueError("Mapping must be a bijection of prefixes, libraries and distinct fetuses")
    by_gsm = {r["gsm"]: r for r in rows}
    linked = []
    for record in records:
        row = by_gsm[record["gsm"]]
        if row["genotype"] != record["genotype"] or not row["prefix"].startswith(record["genotype"]):
            raise ValueError("Mapping genotype disagrees with source labels")
        linked.append(dict(record, prefix=row["prefix"], animal_or_pool=row["fetus_id"]))
    return linked


def load_review():
    """Require locally retained, hash-pinned evidence and explicit human attestations.

    Hashes establish evidence identity, not its biological truth. Reviewers must
    independently verify unit independence from source records, not prefix counts.
    """
    path = CACHE / "unit_review.json"
    if not path.exists():
        return None
    review = json.loads(path.read_text())
    if not isinstance(review, dict) or review.get("matrix_sha256") != digest(CACHE / "matrix"):
        raise ValueError("Review does not identify this matrix")
    for field in ("mapping_evidence", "independence_evidence"):
        evidence = review.get(field)
        if not isinstance(evidence, dict) or any(not isinstance(evidence.get(k), str) or not evidence[k].strip() for k in ("path", "sha256", "reference")):
            raise ValueError("Missing review evidence")
        source = (CACHE / evidence["path"]).resolve()
        if not source.is_relative_to(CACHE.resolve()) or source == path.resolve() or source == (CACHE / "matrix").resolve():
            raise ValueError("Evidence must be a separate local source record")
        if digest(source) != evidence["sha256"]:
            raise ValueError("Review evidence hash mismatch")
    return review


def design_summary(counts, records, review=None):
    if review is not None:
        records = reviewed_records(counts, records, review)
    groups = Counter(r["genotype"] for r in records)
    maps = candidate_maps(counts, records)
    linked = {r["animal_or_pool"] for r in records if r["animal_or_pool"] != "unknown"}
    passed = review is not None and len(maps) == 1 and len(linked) == len(records)
    return dict(libraries=len(records), runs=sum(r["runs"] for r in records),
                WT=groups["WT"], Het=groups["Het"], candidate_bijections=len(maps),
                documented_animal_links=len(linked),
                decision="PASS_verified_biological_units" if passed else "STOP_unverified_biological_units")


def main(capture=None):
    config = json.loads(Path("config.yaml").read_text())
    acquire("series samples runs files sra pmc methods sheet2 sheet3 sheet4 matrix".split(), False)
    records = libraries()
    if Counter(r["genotype"] for r in records) != dict.fromkeys(["WT", "Het"], config["per_genotype"]):
        raise ValueError("Unexpected design")
    with gzip.open(CACHE / "matrix", "rt", newline="") as f:
        counts, stats = scan(csv.reader(f, strict=True), config["probe_rows"], config["libraries"], capture)
    try:
        review = load_review()
        summary = design_summary(counts, records, review)
        if review is not None:
            records = reviewed_records(counts, records, review)
    except (ValueError, KeyError, TypeError, OSError):
        # Do not publish identifiers or an invalid review's contents.
        print("Invalid unit review: biological-unit gate remains STOP", flush=True)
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
