#!/bin/zsh
set -euo pipefail

SCRIPT_DIR="${0:A:h}"
REPO_ROOT="${SCRIPT_DIR:h}"
cd "$REPO_ROOT"

.venv/bin/python tools/probe_tft_hole_landing.py \
  --output-prefix working_data/target-fiber-testing/TFT-hl0-01 \
  --checkpoint-interval 5000 \
  --heartbeat-seconds 2 \
  --wall-seconds 900 \
  --output-gib 1 \
  --session-name tft_hl0_01 \
  --log-path working_data/target-fiber-testing/TFT-hl0-01.log \
  >> working_data/target-fiber-testing/TFT-hl0-01.log 2>&1
