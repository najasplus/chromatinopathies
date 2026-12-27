# 003B · Mouse cortical perturbation audit

[Findings](findings.md) · [Protocol](protocol.md) · [Evidence and run log](provenance.md)

Executed conditionally on 27 December 2026 under [amendment v0.3](protocol.md#13-amendment-v03--27-december-2026--before-genotype-outcomes). AI-assisted, awaiting human review. The strict v0.2 sample audit remains blocked. Only the normalized analysis assumes one fetus per prefix.

Run from this directory on Linux with [these versions](environment.txt), one invocation at a time. Allow 300 MB free. Acquisition is explicit. The audit runs offline and verifies its inputs against both the local ledger and [recorded hashes](snapshot.tsv).

```sh
python3 src/fetch.py --fetch series samples runs files sra pmc methods sheet2 sheet3 sheet4 matrix
python3 src/normalized.py
python3 src/figure.py
PYTHONPATH=src python3 -m unittest discover -s tests
git diff --exit-code -- results/
```

The cache, transfer reservations, local candidate map and cell counts by original prefix stay under ignored `data/`. Retain the ledger between attempts. Rerunning acquisition verifies completed downloads and reserves a new allowance for each missing file. If an endpoint changes bytes (including metadata ordering), inspect the partial file and reassess the evidence before updating the snapshot. Do not assign units from file order.

The script joins structured records and checks the matrix. The assessment of absent animal identifiers in the methods and supplements is manual. The aliases W1, W2, H1 and H2 identify samples within genotype. They encode no litter pairing. The original Stage A audit can be reproduced separately with `python3 src/audit.py`.
