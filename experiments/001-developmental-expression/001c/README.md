# 001C | Developmental neural reference

See [protocol](protocol.md), [results](findings.md) and [sources](provenance.md). Run from this directory in the project checkout (Python 3.12.14, Linux CPU). The parent 001A source supplies bounded HDF5 seeks and the original panel. Keep the same ignored private cache and ledger for all steps including retries. Run sequentially, with assertions enabled.

```sh
export OPENBLAS_NUM_THREADS=1 MPLCONFIGDIR=/tmp/plot001c
python -m pip install -r requirements.txt
python access.py 1
python access.py 2
python inspect2.py
python metadata.py
python inventory_c.py
python sample.py > private/freeze.log
diff results/freeze.log private/freeze.log
python layout.py
python prefetch.py
python braun.py
python extract.py
python analyze.py
python -m unittest test_study
```

Check the sample hash diff before proceeding. The cache is specific to these two immutable objects. The layout probe reads single matrix elements to locate the sampled section after freezing. Prefetch coalesces neighboring blocks. Re-run a failed stage only if the ledger permits. Do not remove the ledger. An offline replay of extraction uses `python extract.py --offline`. No source IDs, keys or per-nucleus data belong in the repository.

Coverage files give label counts, supported labels, minimum and maximum observations per label and the three-label gate. Each row of donors.csv represents one label in one population for one gene and analysis. Sort order is metric-specific to prevent longitudinal linkage. Expression bounds are extrema and leave-one-out ranges, not confidence intervals. Comparisons are within windows only.
