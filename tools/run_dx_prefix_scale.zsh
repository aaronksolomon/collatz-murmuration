#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec .venv/bin/python -m tools.probe_dx_prefix_cover --rows 8:5,13:8,18:11,21:13,22:13,23:14,27:17 --n-min 100 --n-max 1000 --seconds 1200 --max-nodes 2000000 --max-root-candidates 100000 --max-dp-cells 2000000 --output working_data/direct_exclusion/DX-S2-scale-02 >> working_data/direct_exclusion/DX-S2-scale-02.log 2>&1
