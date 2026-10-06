#!/bin/zsh
set -euo pipefail

project_root=USER_HOME/Desktop/Projects/collatz
output_dir="$project_root/working_data/endpoint-image-tractability"
python_path="$project_root/.venv/bin/python"
log_path="$output_dir/EIS-atlas-01.log"
prior_rows="$output_dir/EIS-crit-01-rows.csv"
command_text=".venv/bin/python tools/probe_eis_cyclic_atlas.py --rows 17:10,18:11,19:11,21:13,22:13,23:13,23:14 --output-prefix working_data/endpoint-image-tractability/EIS-atlas-01 --prior-rows working_data/endpoint-image-tractability/EIS-crit-01-rows.csv --checkpoint-words 10000 --heartbeat-seconds 2 --session-name eis_atlas_01"

mkdir -p "$output_dir"
if [[ ! -x "$python_path" ]]; then
  print -u2 "missing project interpreter: $python_path (run uv sync --dev)"
  exit 1
fi
if [[ ! -f "$prior_rows" ]]; then
  print -u2 "missing retained cross-check input: $prior_rows"
  exit 1
fi
if [[ -e "$log_path" ]]; then
  print -u2 "refusing to overwrite existing log: $log_path"
  exit 1
fi

cd "$project_root"
exec >>"$log_path" 2>&1

print "[wrapper-start] session=eis_atlas_01"
print "[wrapper-command] $command_text"
"$python_path" tools/probe_eis_cyclic_atlas.py \
  --rows 17:10,18:11,19:11,21:13,22:13,23:13,23:14 \
  --output-prefix working_data/endpoint-image-tractability/EIS-atlas-01 \
  --prior-rows working_data/endpoint-image-tractability/EIS-crit-01-rows.csv \
  --checkpoint-words 10000 \
  --heartbeat-seconds 2 \
  --session-name eis_atlas_01 \
  --command "$command_text"
print "[wrapper-complete] session=eis_atlas_01"
