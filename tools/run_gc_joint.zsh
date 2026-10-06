#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
mkdir -p working_data/geometric_complexity
exec .venv/bin/python -m tools.probe_gc_joint \
  --input working_data/geometric_complexity/GC-histogram-01/rows.csv \
  --output working_data/geometric_complexity/GC-joint-02 --seconds 600 \
  >> working_data/geometric_complexity/GC-joint-02.log 2>&1
