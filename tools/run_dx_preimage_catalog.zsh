#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec .venv/bin/python -m tools.probe_dx_preimage_cover --output working_data/direct_exclusion/DX-P0-01 >> working_data/direct_exclusion/DX-P0-01.log 2>&1
