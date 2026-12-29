# 003B · Mouse cortical perturbation audit

[Findings](findings.md) · [Protocol](protocol.md) · [Evidence and run log](provenance.md) · [Result status](results/README.md)

**Current status: STOP — unverified biological units.** The 27 December 2026 conditional run followed the published sample grouping under amendment v0.3. Its released tables are historical prefix-level calculations, not validated fetal-sample results. The 30 December v0.4 review correction makes the strict biological-unit gate mandatory for any downstream run.

Run from this directory on Linux with [these versions](environment.txt), one invocation at a time. Allow 300 MB free. Acquisition is explicit; the audit verifies source hashes against the local ledger and [snapshot](snapshot.tsv).

```sh
python3 src/fetch.py --fetch series samples runs files sra pmc methods sheet2 sheet3 sheet4 matrix
python3 src/audit.py
PYTHONPATH=src python3 -m unittest discover -s tests
```

With the currently documented evidence, the audit writes STOP and `python3 src/normalized.py` must exit nonzero before composition, module or expression calculations. The historical result tables are retained unchanged; their checks are arithmetic checks, not approval of biological independence.

Only after independent source evidence establishes the exact prefix-to-GSM-to-fetus crosswalk and independence, a human reviewer may create ignored `data/unit_review.json` using [the example schema](unit_review.example.json). Retain the source documents locally; fill the evidence paths relative to `data/`, their SHA-256 digests and precise references, the matrix digest, actual mapping and approval/verification provenance. Do not copy example values into an approval, infer mapping from prefix order or expression, or attest to independence based only on the publication's count of fetuses. The code checks the recorded evidence and mapping structure; humans assess biological truth. No approval file currently exists in the repository.

After a fresh audit passes, `python3 src/normalized.py` can write new results under `results/verified/`; `python3 src/figure.py` renders only those new results. These commands do not overwrite historical tables. A passing gate is necessary, not sufficient, for biological inference; the normalized-only estimator remains descriptive.

The cache, transfer reservations, local review, candidate map and original prefix counts stay under ignored `data/`. Retain the ledger between attempts. If source bytes change, inspect and reassess before updating the snapshot or review. W1/W2/H1/H2 are aliases ordered within genotype; the historical aliases establish no animal identity or litter pairing.
