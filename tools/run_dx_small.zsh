#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec .venv/bin/python -m tools.probe_dx_small_atlas --rows 8:5,13:8,18:11,21:13,22:13,23:14,27:17 --max-length 16 --seconds 1200 --output working_data/direct_exclusion/DX-S01-01 >> working_data/direct_exclusion/DX-S01-01.log 2>&1
