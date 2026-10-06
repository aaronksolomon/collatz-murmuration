#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec ./.venv/bin/python tools/audit_tra_join.py \
  >> working_data/tractable-row-atlas/TRA-join-core.log 2>&1
