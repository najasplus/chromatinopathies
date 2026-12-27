#!/bin/bash
set -eu
ulimit -v 3808593
export OPENBLAS_NUM_THREADS=1
python -c "from src.analyze import verify; verify()"
python src/schema.py
python src/extract.py
python src/analyze.py
python src/figure.py
python -m unittest discover -s tests -v
