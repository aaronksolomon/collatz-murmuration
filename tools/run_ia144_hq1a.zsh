#!/bin/zsh
set -euo pipefail

SCRIPT_DIR="${0:A:h}"
REPO_ROOT="${SCRIPT_DIR:h}"
cd "$REPO_ROOT"

uv run python tools/probe_ia144_hq1a.py \
  --row 27:17 \
  --input-path working_data/endpoint-image-tractability/IA14.2-ap2a-01-profiles.csv \
  --output-prefix working_data/cross-row-structure/IA14.4-hq1a-02 \
  --profile-checkpoint-every 10000 \
  --heartbeat-seconds 2 \
  --wall-seconds 600 \
  --session-name ia144_hq1a_02 \
  --log-path working_data/cross-row-structure/IA14.4-hq1a-02.log \
  >> working_data/cross-row-structure/IA14.4-hq1a-02.log 2>&1
