#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec .venv/bin/python -m tools.probe_dx_window_automaton --pairs 13:8:6,27:17:8,27:17:10,27:17:11,100:63:12,149:94:14,149:94:16,149:94:20 --max-states 50000 --max-transitions 2000000 --chunk-states 1024 --seconds 600 --output working_data/direct_exclusion/DX-S4-01 >> working_data/direct_exclusion/DX-S4-01.log 2>&1
