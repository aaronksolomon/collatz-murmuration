#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec ./.venv/bin/python tools/probe_tra_sync_prefix.py \
  >> working_data/tractable-row-atlas/TRA-sync-prefix.log 2>&1
