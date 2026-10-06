#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec ./.venv/bin/python tools/probe_tra_hall_lp.py \
  >> working_data/tractable-row-atlas/TRA-hall-lp.log 2>&1
