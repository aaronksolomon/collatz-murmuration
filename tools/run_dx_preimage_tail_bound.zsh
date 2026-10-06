#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec .venv/bin/python -m tools.probe_dx_preimage_bound --output working_data/direct_exclusion/DX-P3-01 >> working_data/direct_exclusion/DX-P3-01.log 2>&1
