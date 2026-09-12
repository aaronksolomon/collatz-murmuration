#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec ./.venv/bin/python tools/probe_tra_c55_ceil.py >> working_data/tractable-row-atlas/TRA-c55-ceil-01.log 2>&1
