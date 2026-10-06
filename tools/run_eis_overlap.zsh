#!/bin/zsh
set -eu

cd USER_HOME/Desktop/Projects/collatz
mkdir -p working_data/endpoint-image-tractability

prefix=working_data/endpoint-image-tractability/EIS-overlap-01
for suffix in -profiles.jsonl -labels.jsonl -rows.jsonl -events.jsonl \
  -checkpoint.json -summary.md .log; do
  if [[ -e "${prefix}${suffix}" ]]; then
    print -u2 -r -- "refusing to overwrite ${prefix}${suffix}"
    exit 1
  fi
done

command_text="tools/probe_eis_overlap.py --input-prefix working_data/endpoint-image-tractability/EIS-smallball-01 --output-prefix ${prefix} --topology-label-count 8 --offset-label-count 4 --checkpoint-every 100 --heartbeat-seconds 3 --session-name eis_overlap_01"

.venv/bin/python tools/probe_eis_overlap.py \
  --input-prefix working_data/endpoint-image-tractability/EIS-smallball-01 \
  --output-prefix "${prefix}" \
  --topology-label-count 8 \
  --offset-label-count 4 \
  --checkpoint-every 100 \
  --heartbeat-seconds 3 \
  --session-name eis_overlap_01 \
  --log-path "${prefix}.log" \
  --command "${command_text}" \
  > "${prefix}.log" 2>&1

print -r -- '[wrapper-complete] session=eis_overlap_01' >> "${prefix}.log"
