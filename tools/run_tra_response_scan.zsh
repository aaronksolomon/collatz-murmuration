#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec ./.venv/bin/python tools/probe_tra_response_scan.py \
  >> working_data/tractable-row-atlas/TRA-response-scan-01.log 2>&1
