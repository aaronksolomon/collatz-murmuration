#!/bin/zsh
set -euo pipefail

SCRIPT_DIR="${0:A:h}"
REPO_ROOT="${SCRIPT_DIR:h}"
cd "$REPO_ROOT"

uv run python tools/probe_ia145_sg1.py \
  --row 27:17 \
  --input-path working_data/endpoint-image-tractability/IA14.2-ap2a-01-profiles.csv \
  --output-prefix working_data/cross-row-structure/IA14.5-sg1-01 \
  --checkpoint-every 1000 \
  --heartbeat-seconds 2 \
  --wall-seconds 7200 \
  --session-name ia145_sg1_01 \
  --log-path working_data/cross-row-structure/IA14.5-sg1-01.log \
  >> working_data/cross-row-structure/IA14.5-sg1-01.log 2>&1
