#!/bin/zsh
set -euo pipefail

project_root=USER_HOME/Desktop/Projects/collatz
output_dir="$project_root/working_data/endpoint-image-tractability"
log_path="$output_dir/IA11-sync-01.log"
input_path="$project_root/working_data/space-scale-rigidity/ssr_qf01_n18_audit_20260811_bridges.csv"

mkdir -p "$output_dir"
if [[ -e "$log_path" ]]; then
  print -u2 "refusing to overwrite existing log: $log_path"
  exit 1
fi

cd "$project_root"
exec >>"$log_path" 2>&1

print "[wrapper-start] session=ia11_sync_01"
print "[wrapper-stage] direct EIS-R2 dataset"
uv run python tools/probe_eis_collision_circuits.py \
  --max-n 23 \
  --identity-max-n 18 \
  --output-prefix working_data/endpoint-image-tractability/EIS-circuits-01 \
  --heartbeat-seconds 2 \
  --checkpoint-every 250 \
  --session-name ia11_sync_01 \
  --log-path working_data/endpoint-image-tractability/IA11-sync-01.log

print "[wrapper-stage] legacy normalization and CRT coverage"
uv run python tools/probe_ia11_endpoint_audit.py \
  --input "$input_path" \
  --output-prefix working_data/endpoint-image-tractability/IA11-sync-01 \
  --heartbeat-seconds 2 \
  --checkpoint-every 25 \
  --session-name ia11_sync_01 \
  --log-path working_data/endpoint-image-tractability/IA11-sync-01.log

print "[wrapper-complete] session=ia11_sync_01"
