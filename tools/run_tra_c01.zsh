#!/bin/zsh
set -euo pipefail

cd USER_HOME/Desktop/Projects/collatz
exec ./.venv/bin/python tools/probe_tra_c01.py \
  --root USER_HOME/Desktop/Projects/collatz \
  --prefix working_data/tractable-row-atlas/TRA-c01-01 \
  --wall-seconds 3600 \
  >> working_data/tractable-row-atlas/TRA-c01-01.log 2>&1
