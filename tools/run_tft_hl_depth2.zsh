#!/bin/zsh
set -euo pipefail

SCRIPT_DIR="${0:A:h}"
REPO_ROOT="${SCRIPT_DIR:h}"
cd "$REPO_ROOT"

.venv/bin/python tools/probe_tft_hl_depth2.py \
  --output-prefix working_data/target-fiber-testing/TFT-hl1d2-01 \
  --checkpoint-interval 250 \
  --heartbeat-seconds 2 \
  --wall-seconds 900 \
  --output-gib 1 \
  --session-name tft_hl1d2_01 \
  --log-path working_data/target-fiber-testing/TFT-hl1d2-01.log \
  >> working_data/target-fiber-testing/TFT-hl1d2-01.log 2>&1
