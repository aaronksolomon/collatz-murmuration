#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec ./.venv/bin/python tools/probe_tra_c3_small.py \
  >> working_data/tractable-row-atlas/TRA-c3-small.log 2>&1
