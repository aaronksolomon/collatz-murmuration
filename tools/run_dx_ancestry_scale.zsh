#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec .venv/bin/python -m tools.probe_dx_ancestry_bank --scale --output working_data/direct_exclusion/DX-Q0-02 >> working_data/direct_exclusion/DX-Q0-02.log 2>&1
