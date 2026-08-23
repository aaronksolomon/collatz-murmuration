#!/bin/zsh
set -euo pipefail

project_root=USER_HOME/Desktop/Projects/collatz
output_dir="$project_root/working_data/endpoint-image-tractability"
python_path="$project_root/.venv/bin/python"
atlas_path="$output_dir/EIS-atlas-01-necklaces.jsonl"
frontier_path="$output_dir/EIS-frontier-01-frontier.jsonl"
log_path="$output_dir/EIS-replica-01.log"
command_text=".venv/bin/python tools/probe_eis_replica_sync.py --atlas working_data/endpoint-image-tractability/EIS-atlas-01-necklaces.jsonl --frontier working_data/endpoint-image-tractability/EIS-frontier-01-frontier.jsonl --output-prefix working_data/endpoint-image-tractability/EIS-replica-01 --checkpoint-records 1000 --heartbeat-seconds 2 --session-name eis_replica_01"

mkdir -p "$output_dir"
if [[ ! -x "$python_path" ]]; then
  print -u2 "missing project interpreter: $python_path (run uv sync --dev)"
  exit 1
fi
if [[ ! -f "$atlas_path" || ! -f "$frontier_path" ]]; then
  print -u2 "missing pinned Phase-01 or Phase-02 input"
  exit 1
fi
if [[ -e "$log_path" ]]; then
  print -u2 "refusing to overwrite existing log: $log_path"
  exit 1
fi

cd "$project_root"
exec >>"$log_path" 2>&1

print "[wrapper-start] session=eis_replica_01"
print "[wrapper-command] $command_text"
"$python_path" tools/probe_eis_replica_sync.py \
  --atlas working_data/endpoint-image-tractability/EIS-atlas-01-necklaces.jsonl \
  --frontier working_data/endpoint-image-tractability/EIS-frontier-01-frontier.jsonl \
  --output-prefix working_data/endpoint-image-tractability/EIS-replica-01 \
  --checkpoint-records 1000 \
  --heartbeat-seconds 2 \
  --session-name eis_replica_01 \
  --command "$command_text"
print "[wrapper-complete] session=eis_replica_01"
