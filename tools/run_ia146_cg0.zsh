#!/bin/zsh
set -euo pipefail

SCRIPT_DIR="${0:A:h}"
REPO_ROOT="${SCRIPT_DIR:h}"
cd "$REPO_ROOT"

.venv/bin/python tools/probe_ia146_cg0.py \
  --row 27:17 \
  --input-path working_data/endpoint-image-tractability/IA14.2-ap2a-01-profiles.csv \
  --output-prefix working_data/cross-row-structure/IA14.6-cg0-01 \
  --sg-nodes-path working_data/cross-row-structure/IA14.5-sg1-01-nodes.csv \
  --sg-edges-path working_data/cross-row-structure/IA14.5-sg1-01-edges.csv \
  --checkpoint-every 250 \
  --heartbeat-seconds 2 \
  --wall-seconds 7200 \
  --max-nodes 500000 \
  --max-edges 2000000 \
  --session-name ia146_cg0_01 \
  --log-path working_data/cross-row-structure/IA14.6-cg0-01.log \
  >> working_data/cross-row-structure/IA14.6-cg0-01.log 2>&1
