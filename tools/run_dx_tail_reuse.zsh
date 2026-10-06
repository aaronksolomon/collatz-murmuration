#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec .venv/bin/python -m tools.probe_dx_tail_reuse --output working_data/direct_exclusion/DX-H5-02 >> working_data/direct_exclusion/DX-H5-02.log 2>&1
