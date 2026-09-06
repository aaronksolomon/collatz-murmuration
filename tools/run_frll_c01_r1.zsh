#!/bin/zsh
set -euo pipefail

project_root=USER_HOME/Desktop/Projects/collatz
output_dir="$project_root/working_data/fiberwise-rll"
python_path="$project_root/.venv/bin/python"
log_path="$output_dir/FRLL-c01-01r1.log"
command_text=".venv/bin/python tools/probe_frll_c01.py --profiles-input working_data/endpoint-image-tractability/EIS-circuits-01-profiles.csv --collisions-input working_data/endpoint-image-tractability/EIS-circuits-01-collisions.csv --rows-input working_data/endpoint-image-tractability/EIS-circuits-01-rows.csv --output-prefix working_data/fiberwise-rll/FRLL-c01-01r1 --checkpoint-every 500 --heartbeat-seconds 2 --wall-seconds 600 --output-ceiling-bytes 268435456 --session-name frll_c01_01r1"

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

print "[wrapper-start] session=frll_c01_01r1"
print "[wrapper-command] $command_text"
"$python_path" tools/probe_frll_c01.py \
  --profiles-input working_data/endpoint-image-tractability/EIS-circuits-01-profiles.csv \
  --collisions-input working_data/endpoint-image-tractability/EIS-circuits-01-collisions.csv \
  --rows-input working_data/endpoint-image-tractability/EIS-circuits-01-rows.csv \
  --output-prefix working_data/fiberwise-rll/FRLL-c01-01r1 \
  --checkpoint-every 500 \
  --heartbeat-seconds 2 \
  --wall-seconds 600 \
  --output-ceiling-bytes 268435456 \
  --session-name frll_c01_01r1 \
  --log-path working_data/fiberwise-rll/FRLL-c01-01r1.log \
  --command "$command_text"
print "[wrapper-complete] session=frll_c01_01r1"
