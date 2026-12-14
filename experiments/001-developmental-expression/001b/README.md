# Experiment 001B | Donor-aware fetal expression

AI-assisted, executed exploratory study, 14 December 2026. [Findings](findings.md) · [Frozen protocol](protocol.md) · [Sampling configuration](design.json) · [Source and resources](provenance.md)

## Reproduction on Linux Cloud

Use CPython 3.12.14 from this directory. Use a fresh checkout for a new experiment. Resume interrupted stages in place. Keep both ledgers and all cached blocks together, including after failed transfers. Only load trusted local cache files. The two environments isolate Census dependencies. The parent source reader and gene pins are unchanged.

```bash
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 MALLOC_ARENA_MAX=2 MPLCONFIGDIR=/tmp/mpl
umask 077
python -m venv private/env
python -m venv private/soma-env
py=private/env/bin/python
api=private/soma-env/bin/python
$py -m pip install --only-binary=:all: -r requirements.txt
$api -m pip install --only-binary=:all: -r census-requirements.txt
$py -m unittest -v
$py access.py
$api soma_probe.py
$py inventory.py
ALIGN=1 $api soma_probe.py
$py design.py
# Compare both SHA-256 digests with results/design.log before proceeding.
$py validate.py
BENCH=1 $py acquire.py
$py acquire.py
$py analyze.py
$py robustness.py
$py figures.py
```

The optional diagnostic `PROBE_X=1 $api soma_probe.py` after design exercises the failed five-row SOMA query. Skip it for normal reproduction. If a reader hits the transfer ceiling, stop. The alarm limits each invocation. Repeating the same command after a timeout reuses complete cached blocks. Never reset a budget within a run. Re-run analysis and plots offline from the private checkpoints. Source metadata and individual counts are intentionally absent from Git.

## Reading the outputs

All links below point into [results](results/). CSV missing values or NA denote unavailable quantities. Explicit zeros are observations.

* [Coverage](results/coverage.csv) gives every complete normal primary nucleus population before minimum sizes. Size and median library refer to all such nuclei, with median suppressed below 30. Donor columns give distinct labels before and after thresholds. The unfiltered donor inventory with original terms and library summaries stays in private/inventory.csv.
* [Donor distributions](results/donors.csv) contain one unlinked row per contributing donor, gene and population, sorted separately by CPM. Do not join rows by position. The local private/donors.csv includes original labels, donor sample sizes, library quartiles, totals and gene sums for pairing and verification.
* [Populations](results/populations.csv) uses donor medians for detection, CP10K, CPM and library quartiles. SD is across donors. Weighted means weight by sampled nuclei. Pooled CPM weights by library. [Breadth](results/breadth.csv) counts populations meeting each threshold. Correlations use all primary donor strata. [Tau](results/tau.csv) is conditional on the stated tissues.
* [Comparisons](results/comparisons.csv) give A minus B and A/B using donor medians, with A the later week or lexically later label. Paired differences are individual CPM differences in sorted order. Paired ratios follow the same ordering. LOO omits one label from both sides at a time, retaining subthreshold sets only for this diagnostic. Comparisons absent from a sensitivity run failed coverage. A change of pairing mode precludes a concordance claim.
* [Robustness](results/robustness.csv) compares signs of median CPM differences with leave-one-out, detection, nucleus weighting, alternate draws, thinning and a stricter eligibility threshold. Zero differences do not pass strict directional agreement. The combined flag is a post-protocol descriptive screen. Missing tests fail the screen. These correlated checks cannot establish replication.
