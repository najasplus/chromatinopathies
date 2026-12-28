#!/bin/bash
set -eu
ulimit -v 3808593
export OPENBLAS_NUM_THREADS=1
timeout 1800 python slices.py "$@" --online
