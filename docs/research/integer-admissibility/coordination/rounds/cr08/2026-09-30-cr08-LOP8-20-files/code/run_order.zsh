#!/bin/zsh
set -euo pipefail
cd "${0:A:h}/../../../../../../../.."
run_dir="working_data/cr08-lop8/order20-r1"
if [[ -e "$run_dir" ]]; then
  print -u2 -- "Refusing to overwrite existing output directory: $run_dir"
  exit 1
fi
mkdir -p "$run_dir"
exec .venv/bin/python -u \
  docs/research/integer-admissibility/coordination/rounds/cr08/2026-09-30-cr08-LOP8-20-files/code/order_trace.py \
  --input-file working_data/cr08-lop8/trajectory17/word-groups.jsonl \
  --output-dir "$run_dir" --seconds 120 \
  > "$run_dir/stdout.log" 2> "$run_dir/stderr.log"
