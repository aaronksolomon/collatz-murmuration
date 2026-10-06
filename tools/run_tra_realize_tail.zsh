#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec ./.venv/bin/python tools/probe_tra_realize_tail.py \
  >> working_data/tractable-row-atlas/TRA-realize-tail.log 2>&1
