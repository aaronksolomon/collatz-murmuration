#!/bin/zsh
set -euo pipefail

project_root=USER_HOME/Desktop/Projects/collatz
output_dir="$project_root/working_data/endpoint-image-tractability"
python_path="$project_root/.venv/bin/python"
profiles_path="$output_dir/EIS-circuits-01-profiles.csv"
collisions_path="$output_dir/EIS-circuits-01-collisions.csv"
log_path="$output_dir/EIS-D12-01.log"
command_text=".venv/bin/python tools/probe_eis_d12_audits.py --profiles working_data/endpoint-image-tractability/EIS-circuits-01-profiles.csv --collisions working_data/endpoint-image-tractability/EIS-circuits-01-collisions.csv --output-prefix working_data/endpoint-image-tractability/EIS-D12-01 --crt-max-n 18 --component-u 13 --component-z 8 --checkpoint-every 1000 --component-checkpoint-every 25 --heartbeat-seconds 2 --session-name eis_d12_01 --log-path working_data/endpoint-image-tractability/EIS-D12-01.log"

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

print "[wrapper-start] session=eis_d12_01"
print "[wrapper-command] $command_text"
"$python_path" tools/probe_eis_d12_audits.py \
  --profiles "$profiles_path" \
  --collisions "$collisions_path" \
  --output-prefix working_data/endpoint-image-tractability/EIS-D12-01 \
  --crt-max-n 18 \
  --component-u 13 \
  --component-z 8 \
  --checkpoint-every 1000 \
  --component-checkpoint-every 25 \
  --heartbeat-seconds 2 \
  --session-name eis_d12_01 \
  --log-path working_data/endpoint-image-tractability/EIS-D12-01.log \
  --command "$command_text"
print "[wrapper-complete] session=eis_d12_01"
