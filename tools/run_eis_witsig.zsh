#!/bin/zsh
set -euo pipefail

project_root=USER_HOME/Desktop/Projects/collatz
python_path="$project_root/.venv/bin/python"
output_dir="$project_root/working_data/endpoint-image-tractability"
log_path="$output_dir/EIS-witsig-01.log"
command_text=".venv/bin/python tools/probe_eis_witness_signatures.py --witness working_data/endpoint-image-tractability/EIS-hirow-01-witnesses.jsonl --witness working_data/endpoint-image-tractability/EIS-hirow-02-witnesses.jsonl --checkpoint-input working_data/endpoint-image-tractability/EIS-hirow-01-checkpoint.json --checkpoint-input working_data/endpoint-image-tractability/EIS-hirow-02-checkpoint.json --output-prefix working_data/endpoint-image-tractability/EIS-witsig-01 --heartbeat-seconds 2 --session-name eis_witsig_01 --log-path working_data/endpoint-image-tractability/EIS-witsig-01.log"

mkdir -p "$output_dir"
if [[ ! -x "$python_path" ]]; then
  print -u2 "missing project interpreter: $python_path (run uv sync --dev)"
  exit 1
fi
if [[ -e "$log_path" ]]; then
  print -u2 "refusing to overwrite existing log: $log_path"
  exit 1
fi

cd "$project_root"
exec >>"$log_path" 2>&1

print "[wrapper-start] session=eis_witsig_01"
print "[wrapper-command] $command_text"
"$python_path" tools/probe_eis_witness_signatures.py \
  --witness working_data/endpoint-image-tractability/EIS-hirow-01-witnesses.jsonl \
  --witness working_data/endpoint-image-tractability/EIS-hirow-02-witnesses.jsonl \
  --checkpoint-input working_data/endpoint-image-tractability/EIS-hirow-01-checkpoint.json \
  --checkpoint-input working_data/endpoint-image-tractability/EIS-hirow-02-checkpoint.json \
  --output-prefix working_data/endpoint-image-tractability/EIS-witsig-01 \
  --heartbeat-seconds 2 \
  --session-name eis_witsig_01 \
  --log-path working_data/endpoint-image-tractability/EIS-witsig-01.log \
  --command "$command_text"
print "[wrapper-complete] session=eis_witsig_01"
