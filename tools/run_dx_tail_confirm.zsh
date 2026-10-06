#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec .venv/bin/python -m tools.probe_dx_survivor_tails --mode uniform --samples 1000000 --seed 2026091302 --seconds 300 --output working_data/direct_exclusion/DX-H1-02 >> working_data/direct_exclusion/DX-H1-02.log 2>&1
