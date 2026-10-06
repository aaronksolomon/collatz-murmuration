#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
.venv/bin/python -m tools.probe_dx_window_automaton --pairs 100:63:15 --cyclic --max-states 250000 --max-transitions 6000000 --seconds 180 --output working_data/direct_exclusion/DX-R3-coarse-01 >> working_data/direct_exclusion/DX-R3-coarse-01.log 2>&1
exec .venv/bin/python -m tools.probe_dx_window_automaton --pairs 27:17:10,100:63:14 --cyclic --phase-caps --max-states 250000 --max-transitions 6000000 --seconds 180 --output working_data/direct_exclusion/DX-R3-phase-01 >> working_data/direct_exclusion/DX-R3-phase-01.log 2>&1
