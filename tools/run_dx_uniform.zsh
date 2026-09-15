#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec .venv/bin/python tools/probe_dx_family_lab.py --mode controls --uniform-only --with-local --rows 149:94,485:306,997:629,1539:971,4701:2966 --samples 128 --seed 20260912 --seconds 600 --output working_data/direct_exclusion/DX-L2-uniform-01 >> working_data/direct_exclusion/DX-L2-uniform-01.log 2>&1
