#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec ./.venv/bin/python tools/audit_tra_c3_edges.py --core \
  >> working_data/tractable-row-atlas/TRA-c3-core.log 2>&1
