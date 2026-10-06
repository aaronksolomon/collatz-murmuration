#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec .venv/bin/python -m tools.probe_dx_capacity_audit --input working_data/direct_exclusion/DX-R1-01/states.csv --output working_data/direct_exclusion/DX-R2-01 >> working_data/direct_exclusion/DX-R2-01.log 2>&1
