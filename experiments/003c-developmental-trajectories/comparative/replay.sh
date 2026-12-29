#!/bin/bash
set -eu
ulimit -v 3808593
export OPENBLAS_NUM_THREADS=1
python compare.py
python independent.py
python figure.py
python check.py
