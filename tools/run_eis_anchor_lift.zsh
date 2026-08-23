#!/bin/zsh
set -eu

cd USER_HOME/Desktop/Projects/collatz

.venv/bin/python tools/probe_eis_anchor_lift.py \
  --population working_data/endpoint-image-tractability/EIS-replica-01-population.jsonl \
  --pairs working_data/endpoint-image-tractability/EIS-replica-01-pairs.jsonl \
  --output-prefix working_data/endpoint-image-tractability/EIS-anchor-01 \
  --checkpoint-records 250 \
  --heartbeat-seconds 2 \
  --session-name eis_anchor_01 \
  > working_data/endpoint-image-tractability/EIS-anchor-01.log 2>&1

print -r -- '[wrapper-complete] session=eis_anchor_01' >> \
  working_data/endpoint-image-tractability/EIS-anchor-01.log
