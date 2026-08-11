#!/bin/zsh
set -euo pipefail

cd USER_HOME/Desktop/Projects/collatz

uv run python tools/probe_ssr_quick_fail.py \
  --max-n 18 \
  --output-prefix working_data/space-scale-rigidity/ssr_qf01_n18_20260809 \
  --heartbeat-seconds 2 \
  --checkpoint-every 100 \
  --session-name ssr_qf01_n18 \
  --log-path working_data/space-scale-rigidity/ssr_qf01_n18_20260809.log \
  > working_data/space-scale-rigidity/ssr_qf01_n18_20260809.log 2>&1
