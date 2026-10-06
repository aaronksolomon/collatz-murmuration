#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec ./.venv/bin/python tools/probe_tra_odd_sample.py >> working_data/tractable-row-atlas/TRA-odd-sample-01.log 2>&1
