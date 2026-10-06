#!/bin/zsh
set -eu

cd USER_HOME/Desktop/Projects/collatz

uv run python tools/probe_tft_hl_depth3.py \
  --output-prefix working_data/target-fiber-testing/TFT-hl1d3-01 \
  --checkpoint-interval 250 \
  --heartbeat-seconds 2 \
  --wall-seconds 1800 \
  --output-gib 1 \
  --session-name tft_hl1d3_01 \
  --log-path working_data/target-fiber-testing/TFT-hl1d3-01.log \
  > working_data/target-fiber-testing/TFT-hl1d3-01.log 2>&1
