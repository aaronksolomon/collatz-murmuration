#!/bin/zsh
set -euo pipefail

project_root=USER_HOME/Desktop/Projects/collatz
output_dir="$project_root/working_data/endpoint-image-tractability"
python_path="$project_root/.venv/bin/python"
log_path="$output_dir/EIS-gap-02.log"
command_text=".venv/bin/python tools/probe_eis_full_gap.py --output-prefix working_data/endpoint-image-tractability/EIS-gap-02 --moduli 5,7,17,31,65,127,257,511,1025,2047,4097,8191,16385,32767,65537,131071 --null-seeds 0,1 --heartbeat-seconds 2 --solver-tolerance 1e-11 --max-iterations 5000 --session-name eis_gap_02"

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

print "[wrapper-start] session=eis_gap_02"
print "[wrapper-command] $command_text"
"$python_path" tools/probe_eis_full_gap.py \
  --output-prefix working_data/endpoint-image-tractability/EIS-gap-02 \
  --moduli 5,7,17,31,65,127,257,511,1025,2047,4097,8191,16385,32767,65537,131071 \
  --null-seeds 0,1 \
  --heartbeat-seconds 2 \
  --solver-tolerance 1e-11 \
  --max-iterations 5000 \
  --session-name eis_gap_02 \
  --command "$command_text"
print "[wrapper-complete] session=eis_gap_02"
