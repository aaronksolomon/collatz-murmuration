#!/bin/zsh
set -eu

cd USER_HOME/Desktop/Projects/collatz
mkdir -p working_data/cross-row-structure

prefix=working_data/cross-row-structure/XRS-backtrace-01
for suffix in -traces.jsonl -failures.jsonl -cuts.csv -events.jsonl \
  -checkpoint.json -summary.md .log; do
  if [[ -e "${prefix}${suffix}" ]]; then
    print -u2 -r -- "refusing to overwrite ${prefix}${suffix}"
    exit 1
  fi
done

command_text="tools/probe_xrs_backtrace.py --profiles working_data/endpoint-image-tractability/EIS-circuits-01-profiles.csv --output-prefix ${prefix} --session-name xrs_backtrace_01"

.venv/bin/python tools/probe_xrs_backtrace.py \
  --profiles working_data/endpoint-image-tractability/EIS-circuits-01-profiles.csv \
  --output-prefix "${prefix}" \
  --session-name xrs_backtrace_01 \
  --log-path "${prefix}.log" \
  --command "${command_text}" \
  > "${prefix}.log" 2>&1

print -r -- '[wrapper-complete] session=xrs_backtrace_01' >> "${prefix}.log"
