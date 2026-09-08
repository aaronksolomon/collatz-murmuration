#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec ./.venv/bin/python tools/audit_tra_c3_edges.py \
  >> working_data/tractable-row-atlas/TRA-c3-edges.log 2>&1
