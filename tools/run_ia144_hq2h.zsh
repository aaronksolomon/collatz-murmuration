#!/bin/zsh
set -euo pipefail

SCRIPT_DIR="${0:A:h}"
REPO_ROOT="${SCRIPT_DIR:h}"
cd "$REPO_ROOT"

uv run python tools/probe_ia144_hq2h.py \
  --row 27:17 \
  --input-path working_data/endpoint-image-tractability/IA14.2-ap2a-01-profiles.csv \
  --output-prefix working_data/cross-row-structure/IA14.4-hq2h-01 \
  --profile-checkpoint-every 10000 \
  --heartbeat-seconds 2 \
  --wall-seconds 1800 \
  --session-name ia144_hq2h_01 \
  --log-path working_data/cross-row-structure/IA14.4-hq2h-01.log \
  >> working_data/cross-row-structure/IA14.4-hq2h-01.log 2>&1
