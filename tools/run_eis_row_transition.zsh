#!/bin/zsh
set -eu

cd USER_HOME/Desktop/Projects/collatz
mkdir -p working_data/endpoint-image-tractability

prefix=working_data/endpoint-image-tractability/EIS-rowtrans-01
for suffix in -roots.csv -fibers.csv -channels.csv -cuts.csv \
  -false-zeros.jsonl -failure-channels.jsonl -witnesses.jsonl -rows.csv \
  -events.jsonl -checkpoint.json -summary.md .log; do
  if [[ -e "${prefix}${suffix}" ]]; then
    print -u2 -r -- "refusing to overwrite ${prefix}${suffix}"
    exit 1
  fi
done

.venv/bin/python tools/probe_eis_row_transition.py \
  --profiles working_data/endpoint-image-tractability/EIS-circuits-01-profiles.csv \
  --output-prefix "${prefix}" \
  --session-name eis_rowtrans_01 \
  > "${prefix}.log" 2>&1

print -r -- '[wrapper-complete] session=eis_rowtrans_01' >> "${prefix}.log"
