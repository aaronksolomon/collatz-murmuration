#!/bin/zsh
set -eu

cd USER_HOME/Desktop/Projects/collatz

.venv/bin/python tools/probe_eis_conditional_information.py \
  --atlas working_data/endpoint-image-tractability/EIS-atlas-01-necklaces.jsonl \
  --frontier working_data/endpoint-image-tractability/EIS-frontier-01-frontier.jsonl \
  --population working_data/endpoint-image-tractability/EIS-replica-01-population.jsonl \
  --replica-pairs working_data/endpoint-image-tractability/EIS-replica-01-pairs.jsonl \
  --anchor-roots working_data/endpoint-image-tractability/EIS-anchor-01-roots.jsonl \
  --anchor-pairs working_data/endpoint-image-tractability/EIS-anchor-01-pairs.jsonl \
  --moduli working_data/endpoint-image-tractability/EIS-relax-01-moduli.csv \
  --output-prefix working_data/endpoint-image-tractability/EIS-condinfo-01 \
  --session-name eis_condinfo_01 \
  > working_data/endpoint-image-tractability/EIS-condinfo-01.log 2>&1

print -r -- '[wrapper-complete] session=eis_condinfo_01' >> \
  working_data/endpoint-image-tractability/EIS-condinfo-01.log
