#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec .venv/bin/python tools/probe_dx_family_lab.py --output working_data/direct_exclusion/DX-L0-01 --n-min 100 --n-max 1000 --seconds 600 >> working_data/direct_exclusion/DX-L0-01.log 2>&1
