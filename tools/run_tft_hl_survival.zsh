#!/bin/zsh
set -eu

cd USER_HOME/Desktop/Projects/collatz

uv run python tools/probe_tft_hl_survival.py \
  --output-prefix working_data/target-fiber-testing/TFT-hl1s-01 \
  --max-depth 6 \
  --checkpoint-interval 250 \
  --heartbeat-seconds 2 \
  --wall-seconds 1800 \
  --output-gib 1 \
  --session-name tft_hl1s_01 \
  --log-path working_data/target-fiber-testing/TFT-hl1s-01.log \
  > working_data/target-fiber-testing/TFT-hl1s-01.log 2>&1
