#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec ./.venv/bin/python tools/probe_tra_realize.py \
  >> working_data/tractable-row-atlas/TRA-realize-02.log 2>&1
