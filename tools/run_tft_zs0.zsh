#!/bin/zsh
set -euo pipefail

SCRIPT_DIR="${0:A:h}"
REPO_ROOT="${SCRIPT_DIR:h}"
cd "$REPO_ROOT"

.venv/bin/python tools/probe_tft_zs0.py \
  --output-prefix working_data/target-fiber-testing/TFT-zs0-01 \
  --ideal-ceiling 2000000 \
  --alpha 0.05 \
  --equivalence-margin 0.3333333333333333 \
  --discovery-rows 4 \
  --validation-rows 4 \
  --checkpoint-interval 50000 \
  --heartbeat-seconds 2 \
  --wall-seconds 300 \
  --output-mib 64 \
  --session-name tft_zs0_01 \
  --log-path working_data/target-fiber-testing/TFT-zs0-01.log \
  >> working_data/target-fiber-testing/TFT-zs0-01.log 2>&1
