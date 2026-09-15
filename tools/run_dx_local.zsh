#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec .venv/bin/python tools/probe_dx_family_lab.py --mode localized --input working_data/direct_exclusion/DX-L1-01/rows.csv --output working_data/direct_exclusion/DX-L2-local-01 --seconds 600 >> working_data/direct_exclusion/DX-L2-local-01.log 2>&1
