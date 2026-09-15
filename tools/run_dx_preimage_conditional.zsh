#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec .venv/bin/python -m tools.probe_dx_preimage_conditional --output working_data/direct_exclusion/DX-P2-01 >> working_data/direct_exclusion/DX-P2-01.log 2>&1
