#!/bin/zsh
set -eu

cd USER_HOME/Desktop/Projects/collatz

.venv/bin/python tools/probe_eis_valuation_topology.py \
  --pairs working_data/endpoint-image-tractability/EIS-replica-01-pairs.jsonl \
  --triples working_data/endpoint-image-tractability/EIS-replica-01-triples.jsonl \
  --output-prefix working_data/endpoint-image-tractability/EIS-valtop-01 \
  --session-name eis_valtop_01 \
  > working_data/endpoint-image-tractability/EIS-valtop-01.log 2>&1

print -r -- '[wrapper-complete] session=eis_valtop_01' >> \
  working_data/endpoint-image-tractability/EIS-valtop-01.log
