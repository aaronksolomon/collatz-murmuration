#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec .venv/bin/python -m tools.probe_dx_root_cover --rows 8:5,13:8,18:11,21:13,22:13,23:14,27:17,1539:971,4701:2966 --n-min 100 --n-max 1000 --seconds 300 --max-nodes 1000000 --output working_data/direct_exclusion/DX-R0-01 >> working_data/direct_exclusion/DX-R0-01.log 2>&1
