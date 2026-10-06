#!/bin/zsh
set -euo pipefail

SCRIPT_DIR="${0:A:h}"
REPO_ROOT="${SCRIPT_DIR:h}"
cd "$REPO_ROOT"

mkdir -p working_data/cross-row-structure

exec uv run python tools/probe_ia15_pl1.py \
  --max-radius 3 \
  --max-nodes 200000 \
  --checkpoint-every 100 \
  --heartbeat-seconds 2 \
  --wall-seconds 7200 \
  --session-name ia15_pl1_01 \
  --log-path working_data/cross-row-structure/IA15-pl1-01.log \
  --output-prefix working_data/cross-row-structure/IA15-pl1-01 \
  >> working_data/cross-row-structure/IA15-pl1-01.log 2>&1
