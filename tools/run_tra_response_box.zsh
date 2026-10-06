#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec ./.venv/bin/python tools/probe_tra_response_box.py \
  --prefix working_data/tractable-row-atlas/TRA-response-box-01 \
  --wall-seconds 300 \
  >> working_data/tractable-row-atlas/TRA-response-box-01.log 2>&1
