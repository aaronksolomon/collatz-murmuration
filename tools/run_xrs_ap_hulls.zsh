#!/bin/zsh
set -eu

cd USER_HOME/Desktop/Projects/collatz
mkdir -p working_data/cross-row-structure

prefix=working_data/cross-row-structure/XRS-aphull-01
for suffix in -cuts.csv -targets.jsonl -witnesses.jsonl -events.jsonl \
  -checkpoint.json -summary.md .log; do
  if [[ -e "${prefix}${suffix}" ]]; then
    print -u2 -r -- "refusing to overwrite ${prefix}${suffix}"
    exit 1
  fi
done

.venv/bin/python tools/probe_xrs_ap_hulls.py \
  --profiles working_data/endpoint-image-tractability/EIS-circuits-01-profiles.csv \
  --output-prefix "${prefix}" \
  --session-name xrs_aphull_01 \
  > "${prefix}.log" 2>&1

print -r -- '[wrapper-complete] session=xrs_aphull_01' >> "${prefix}.log"
