#!/bin/zsh
set -euo pipefail

SCRIPT_DIR="${0:A:h}"
REPO_ROOT="${SCRIPT_DIR:h}"
cd "$REPO_ROOT"

.venv/bin/python tools/probe_tft_root_phase.py \
  --minimum-n 5 \
  --maximum-n 1000 \
  --high-minimum-n 100 \
  --trial-limit 10000 \
  --output-prefix working_data/target-fiber-testing/TFT-rp0-01 \
  --checkpoint-interval 100 \
  --heartbeat-seconds 2 \
  --wall-seconds 1800 \
  --output-gib 1 \
  --session-name tft_rp0_01 \
  --log-path working_data/target-fiber-testing/TFT-rp0-01.log \
  >> working_data/target-fiber-testing/TFT-rp0-01.log 2>&1
