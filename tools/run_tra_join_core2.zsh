#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec ./.venv/bin/python tools/audit_tra_join.py --one-split \
  >> working_data/tractable-row-atlas/TRA-join-core-02.log 2>&1
