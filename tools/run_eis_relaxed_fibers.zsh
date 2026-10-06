#!/bin/zsh
set -euo pipefail

project_root=USER_HOME/Desktop/Projects/collatz
output_dir="$project_root/working_data/endpoint-image-tractability"
python_path="$project_root/.venv/bin/python"
log_path="$output_dir/EIS-relax-01.log"
command_text=".venv/bin/python tools/probe_eis_relaxed_fibers.py --rows 17:10,18:11,19:11,21:13,22:13,23:13,23:14 --output-prefix working_data/endpoint-image-tractability/EIS-relax-01 --checkpoint-evaluations 10000 --heartbeat-seconds 2 --session-name eis_relax_01"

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

print "[wrapper-start] session=eis_relax_01"
print "[wrapper-command] $command_text"
"$python_path" tools/probe_eis_relaxed_fibers.py \
  --rows 17:10,18:11,19:11,21:13,22:13,23:13,23:14 \
  --output-prefix working_data/endpoint-image-tractability/EIS-relax-01 \
  --checkpoint-evaluations 10000 \
  --heartbeat-seconds 2 \
  --session-name eis_relax_01 \
  --command "$command_text"
print "[wrapper-complete] session=eis_relax_01"
