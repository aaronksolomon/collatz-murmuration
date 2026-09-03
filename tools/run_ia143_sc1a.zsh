#!/bin/zsh
set -eu

cd USER_HOME/Desktop/Projects/collatz

exec uv run python tools/probe_ia143_sc1a.py \
  --rows 89:56,233:147,997:629 \
  --seed 14311 \
  --output-prefix working_data/root-word-zero-exclusion/IA14.3-sc1a-01 \
  --checkpoint-every 64 \
  --heartbeat-seconds 2 \
  --wall-seconds 60 \
  --session-name ia143_sc1a_01 \
  --log-path working_data/root-word-zero-exclusion/IA14.3-sc1a-01.log \
  >> working_data/root-word-zero-exclusion/IA14.3-sc1a-01.log 2>&1
