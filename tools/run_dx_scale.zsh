#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec .venv/bin/python tools/probe_dx_family_lab.py --mode controls --record-comparisons --with-local --n-min 1000 --n-max 5000 --samples 32 --seed 20260912 --seconds 600 --output working_data/direct_exclusion/DX-L2-scale-01 >> working_data/direct_exclusion/DX-L2-scale-01.log 2>&1
