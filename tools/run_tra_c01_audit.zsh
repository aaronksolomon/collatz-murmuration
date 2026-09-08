#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec ./.venv/bin/python tools/audit_tra_c01.py \
  >> working_data/tractable-row-atlas/TRA-c01-audit.log 2>&1
