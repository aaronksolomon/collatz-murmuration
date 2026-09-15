#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec .venv/bin/python -m tools.probe_dx_window_automaton --pairs 27:17:8,27:17:10,27:17:11,100:63:12,100:63:14,100:63:16,149:94:20 --cyclic --max-states 250000 --max-transitions 6000000 --seconds 300 --output working_data/direct_exclusion/DX-R1-01 >> working_data/direct_exclusion/DX-R1-01.log 2>&1
