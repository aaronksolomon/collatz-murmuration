#!/bin/zsh
set +x
set -euo pipefail
unsetopt BG_NICE
script_dir=${0:A:h}
repo_dir=${script_dir:h}
output_dir="$repo_dir/working_data/descent-completion/ce01-head-01"
cd "$repo_dir"
mkdir -p "$output_dir"
if [[ -e "$output_dir/config.json" ]]; then
  print -u2 -- "Refusing to overwrite prior CE-01 probe: $output_dir"
  exit 2
fi
exec >> "$output_dir/probe.log" 2>&1
finish_ce01() {
  local probe_exit=$?
  trap - EXIT
  print -r -- "$probe_exit" > "$output_dir/exit-code.txt"
  print -r -- "[finish] timestamp=$(date -Iseconds) process_exit_code=$probe_exit"
  exit "$probe_exit"
}
trap finish_ce01 EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
trap 'exit 129' HUP
export PYTHONUNBUFFERED=1
export PYTHONDONTWRITEBYTECODE=1
print -r -- "[start] timestamp=$(date -Iseconds) pid=$$ output=$output_dir"
.venv/bin/python -u -m tools.probe_ce01_head --output "$output_dir"
