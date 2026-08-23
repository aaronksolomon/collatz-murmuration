#!/bin/zsh
set -euo pipefail

project_root=USER_HOME/Desktop/Projects/collatz
output_dir="$project_root/working_data/endpoint-image-tractability"
python_path="$project_root/.venv/bin/python"
log_path="$output_dir/EIS-gap-01.log"
command_text=".venv/bin/python tools/probe_eis_two_step_gap.py --output-prefix working_data/endpoint-image-tractability/EIS-gap-01 --moduli 5,7,17,31,65,127,257,511,1025,2047,4097,8191 --null-seeds 0,1,2,3 --heartbeat-seconds 2 --max-orbits 4096 --session-name eis_gap_01"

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

print "[wrapper-start] session=eis_gap_01"
print "[wrapper-command] $command_text"
"$python_path" tools/probe_eis_two_step_gap.py \
  --output-prefix working_data/endpoint-image-tractability/EIS-gap-01 \
  --moduli 5,7,17,31,65,127,257,511,1025,2047,4097,8191 \
  --null-seeds 0,1,2,3 \
  --heartbeat-seconds 2 \
  --max-orbits 4096 \
  --session-name eis_gap_01 \
  --command "$command_text"
print "[wrapper-complete] session=eis_gap_01"
