#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec ./.venv/bin/python tools/probe_tra_c55.py >> working_data/tractable-row-atlas/TRA-c55-01.log 2>&1
