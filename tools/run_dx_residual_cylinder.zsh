#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec .venv/bin/python -m tools.probe_dx_residual_cylinder --output working_data/direct_exclusion/DX-Q2-01 >> working_data/direct_exclusion/DX-Q2-01.log 2>&1
