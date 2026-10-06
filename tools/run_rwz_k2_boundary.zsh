#!/bin/zsh
set -euo pipefail

project_root=USER_HOME/Desktop/Projects/collatz
output_dir="$project_root/working_data/root-word-zero-exclusion"
python_path="$project_root/.venv/bin/python"
log_path="$output_dir/RWZ-k2-bdry-01.log"
command_text=".venv/bin/python tools/probe_rwz_k2_boundary.py --top-tuples working_data/root-word-zero-exclusion/RWZ-k2-env-01-top-tuples.csv --edges working_data/root-word-zero-exclusion/RWZ-k2-env-01-edges.csv --prior-depths working_data/root-word-zero-exclusion/RWZ-k2-prefix-01-depths.csv --prior-tuples working_data/root-word-zero-exclusion/RWZ-k2-prefix-01-tuples.csv --prior-checkpoint working_data/root-word-zero-exclusion/RWZ-k2-prefix-01-checkpoint.json --output-prefix working_data/root-word-zero-exclusion/RWZ-k2-bdry-01 --heartbeat-seconds 2 --session-name rwz_k2_bdry_01 --log-path working_data/root-word-zero-exclusion/RWZ-k2-bdry-01.log"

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

print "[wrapper-start] session=rwz_k2_bdry_01"
print "[wrapper-command] $command_text"
"$python_path" tools/probe_rwz_k2_boundary.py \
  --top-tuples working_data/root-word-zero-exclusion/RWZ-k2-env-01-top-tuples.csv \
  --edges working_data/root-word-zero-exclusion/RWZ-k2-env-01-edges.csv \
  --prior-depths working_data/root-word-zero-exclusion/RWZ-k2-prefix-01-depths.csv \
  --prior-tuples working_data/root-word-zero-exclusion/RWZ-k2-prefix-01-tuples.csv \
  --prior-checkpoint working_data/root-word-zero-exclusion/RWZ-k2-prefix-01-checkpoint.json \
  --output-prefix working_data/root-word-zero-exclusion/RWZ-k2-bdry-01 \
  --heartbeat-seconds 2 \
  --session-name rwz_k2_bdry_01 \
  --log-path working_data/root-word-zero-exclusion/RWZ-k2-bdry-01.log \
  --command "$command_text"
print "[wrapper-complete] session=rwz_k2_bdry_01"
