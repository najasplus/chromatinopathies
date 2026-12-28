#!/bin/bash
set -eu
ulimit -v 3808593
export OPENBLAS_NUM_THREADS=1
for stage in E14 P4 P14; do
    python slices.py "$stage" >/dev/null
done
python analyze.py
python plot.py
python -m unittest -v test_followup
