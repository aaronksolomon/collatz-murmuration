#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
exec .venv/bin/python -m tools.probe_gc_legality \
  --input working_data/geometric_complexity/GC-envelope-02/carriers.csv \
  --output working_data/geometric_complexity/GC-legality-03 --seconds 600 \
  >> working_data/geometric_complexity/GC-legality-03.log 2>&1
