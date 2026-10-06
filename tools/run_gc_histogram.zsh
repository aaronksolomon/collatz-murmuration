#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
mkdir -p working_data/geometric_complexity
exec .venv/bin/python -m tools.probe_gc_histogram \
  --rows 27:17,100:63,149:94,485:306,997:629 \
  --exhaustive 13:8,18:11,22:13 --samples 128 --capped 16 \
  --lengths 4,8,12,16,20 --seed 20260914 --seconds 600 \
  --output working_data/geometric_complexity/GC-histogram-01 \
  >> working_data/geometric_complexity/GC-histogram-01.log 2>&1
