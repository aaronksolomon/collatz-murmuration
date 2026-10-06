#!/bin/zsh
set -eu

cd USER_HOME/Desktop/Projects/collatz
mkdir -p working_data/endpoint-image-tractability

prefix=working_data/endpoint-image-tractability/EIS-smallball-01
for suffix in -profiles.csv -labels.jsonl -rows.jsonl -witnesses.jsonl \
  -events.jsonl -checkpoint.json -summary.md .log; do
  if [[ -e "${prefix}${suffix}" ]]; then
    print -u2 -r -- "refusing to overwrite ${prefix}${suffix}"
    exit 1
  fi
done

command_text="tools/probe_eis_smallballs.py --output-prefix ${prefix} --samples-per-row 4000 --label-count 32 --checkpoint-every 100 --heartbeat-seconds 3 --seed 20260824 --session-name eis_smallball_01"

.venv/bin/python tools/probe_eis_smallballs.py \
  --output-prefix "${prefix}" \
  --samples-per-row 4000 \
  --label-count 32 \
  --checkpoint-every 100 \
  --heartbeat-seconds 3 \
  --seed 20260824 \
  --session-name eis_smallball_01 \
  --log-path "${prefix}.log" \
  --command "${command_text}" \
  > "${prefix}.log" 2>&1

print -r -- '[wrapper-complete] session=eis_smallball_01' >> "${prefix}.log"
