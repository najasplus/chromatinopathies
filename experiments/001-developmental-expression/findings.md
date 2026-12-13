# Experiment 001A · 13 December 2026

**Technical retrieval succeeded. Coverage failed.** SETD5 had at least one raw count in 712 of 4,000 retained nuclei (17.8% pooled, for sample accounting only). All eight features were present. No eligible matched comparison exists.

| Tissue | Nuclei | Donor labels | Weeks post-fertilization | Median donor detection |
|---|---:|---:|---|---:|
| Cerebellum | 1,000 | 2 | 13, 16 | 14.3% |
| Heart | 1,000 | 2 | 16, 17 | 8.2% |
| Telencephalon | 2,000 | 4 | 12, 15, 17 | 25.4% |

![Sampled donor detection](results/detection.svg)

One donor label occurs in heart and telencephalon, leaving seven distinct labels. Only telencephalon reaches three donors even before matching exact developmental week and cell type. Cell composition, library depth, sampling blocks and age can all explain differences. Zeros may reflect limited detection. These summaries establish neither tissue enrichment nor selective vulnerability.

## Sampling and outputs

Seed 1 selected five nonoverlapping blocks of 1,000 rows starting at zero-based offsets 550000, 2331000, 3128000, 3286000 and 3471000. This keeps sparse reads local. Among primary normal sci-RNA-seq3 observations, 603 failed metadata checks and 397 belonged to the less frequent suspension class. No empty libraries remained. Round-robin selection within the dominant suspension retained all eligible nuclei, so it did not rebalance the clustered sample.

[Summary](results/summary.csv) contains 76 donor × tissue × cell type × stage groups and eight rows per group. Donor aliases are local to this run. Library and cell totals repeat across genes. Detection is the fraction with positive raw counts. Mean CP10K averages per-nucleus counts scaled to 10,000. Pseudobulk CPM scales summed counts by summed full libraries, with natural-log library offset. Missing features use NA. The figure pools cell types within donor and tissue before taking the median across donors.

## Reproduction

Linux cloud, two CPU equivalents, 8 GiB cgroup RAM, 7.5 GiB free disk, HTTPS range access. CPython 3.12.14 and pip 26.2.2. From repository root in a fresh checkout, use the following commands (all exited 0 in the pilot). Environment and scripts were run in separate steps.

```bash
python3 -m venv --without-pip ../env
python3 -m pip --python ../env/bin/python install --only-binary=:all: numpy==2.2.6 h5py==3.14.0
../env/bin/python -m unittest discover -s tests
cd experiments/001-developmental-expression
export OPENBLAS_NUM_THREADS=1
py=../../../env/bin/python
$py -u inspect_source.py
$py -u pilot.py
$py coverage.py
$py -m unittest -v
```

14 existing tests and five synthetic pilot tests passed. The latter use no biological observations. A failed scientific gate prints False while successful report generation exits 0. No GPU or paid compute. Source inspection reserved 22,314,435 bytes and acquisition reserved 86,277,571 bytes. The two steps together took under five minutes. Each reader enforces a 3.9 GB address-space ceiling and 30-minute alarm. The pilot caps requested payload at 1.9 GB, leaving headroom for preflight. Budget limits are per invocation. Do not retry within a run without accounting for prior transfers and elapsed time.

## Next decision

Can the atlas support matched cell types at the same developmental week in two tissues? First tabulate donor coverage from categorical metadata across the full sampling frame, then select prespecified strata before fetching counts. Keep repeated donors paired. A larger run needs an index of eligible rows and measured range locality, since scattered reads could exceed 2 GB. Benchmark a server-filtered Census query before expanding. No independent matched reference was validated. Defer 001B and 001C, including breadth, specificity and control comparisons.

### Check the archived result without downloading data

After the environment setup above, run these commands from the repository root. The fixture tests use synthetic inputs. The coverage command reads the committed CSV and regenerates the SVG. Expect `Coverage gate False` and an unchanged figure.

```bash
cd experiments/001-developmental-expression
export OPENBLAS_NUM_THREADS=1
py=../../../env/bin/python
$py -m unittest -v
$py coverage.py
git diff --exit-code -- results/detection.svg
```
