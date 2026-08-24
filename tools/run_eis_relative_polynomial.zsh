#!/bin/zsh
set -eu

cd USER_HOME/Desktop/Projects/collatz

.venv/bin/python tools/probe_eis_relative_polynomial.py \
  --masses working_data/endpoint-image-tractability/EIS-D12-01-masses.csv \
  --wraps working_data/endpoint-image-tractability/EIS-D12-01-wraps.csv \
  --output-prefix working_data/endpoint-image-tractability/EIS-relpoly-01 \
  --session-name eis_relpoly_01 \
  > working_data/endpoint-image-tractability/EIS-relpoly-01.log 2>&1

print -r -- '[wrapper-complete] session=eis_relpoly_01' >> \
  working_data/endpoint-image-tractability/EIS-relpoly-01.log
