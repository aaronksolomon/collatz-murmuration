#!/bin/zsh
set -eu

cd USER_HOME/Desktop/Projects/collatz

uv run python tools/probe_tft_hl_pivot.py \
  --output-prefix working_data/target-fiber-testing/TFT-hl1p-01 \
  --max-depth 6 \
  --checkpoint-interval 250 \
  --heartbeat-seconds 2 \
  --wall-seconds 900 \
  --output-gib 1 \
  --session-name tft_hl1p_01 \
  --log-path working_data/target-fiber-testing/TFT-hl1p-01.log \
  > working_data/target-fiber-testing/TFT-hl1p-01.log 2>&1
