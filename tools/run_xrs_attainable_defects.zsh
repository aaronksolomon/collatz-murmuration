#!/bin/zsh
set -eu

cd USER_HOME/Desktop/Projects/collatz
mkdir -p working_data/cross-row-structure

.venv/bin/python tools/probe_xrs_attainable_defects.py \
  --profiles working_data/endpoint-image-tractability/EIS-circuits-01-profiles.csv \
  --output-prefix working_data/cross-row-structure/XRS-attdef-01 \
  --session-name xrs_attdef_01 \
  > working_data/cross-row-structure/XRS-attdef-01.log 2>&1

print -r -- '[wrapper-complete] session=xrs_attdef_01' >> \
  working_data/cross-row-structure/XRS-attdef-01.log
