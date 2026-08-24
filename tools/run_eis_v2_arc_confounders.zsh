#!/bin/zsh
set -eu

cd USER_HOME/Desktop/Projects/collatz

.venv/bin/python tools/probe_eis_v2_arc_confounders.py \
  --triples working_data/endpoint-image-tractability/EIS-valtop-01-triples.jsonl \
  --pairs working_data/endpoint-image-tractability/EIS-replica-01-pairs.jsonl \
  --output-prefix working_data/endpoint-image-tractability/EIS-v2arc-01 \
  --session-name eis_v2arc_01 \
  > working_data/endpoint-image-tractability/EIS-v2arc-01.log 2>&1

print -r -- '[wrapper-complete] session=eis_v2arc_01' >> \
  working_data/endpoint-image-tractability/EIS-v2arc-01.log
