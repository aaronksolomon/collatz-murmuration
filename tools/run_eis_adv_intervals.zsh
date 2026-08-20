#!/bin/zsh
set -euo pipefail

project_root=USER_HOME/Desktop/Projects/collatz
output_dir="$project_root/working_data/endpoint-image-tractability"
log_path="$output_dir/EIS-adv-02.log"
command_text="uv run python tools/probe_eis_adversarial_intervals.py --bands 31,47,63,95,127,191,255,383,511,767,1023,1535,2047,4095,9999,19999 --output-prefix working_data/endpoint-image-tractability/EIS-adv-02 --uniform-per-row 500 --adversarial-per-row 100000 --stress-at-n 4000 --stress-uniform 2 --stress-adversarial 20000 --analysis-every 1000 --stress-analysis-every 5000 --restart-every 10000 --random-acceptance 0.02 --component-cap 128 --checkpoint-every 1000 --heartbeat-seconds 2 --seed 20260817 --session-name eis_adv_02 --log-path working_data/endpoint-image-tractability/EIS-adv-02.log"

mkdir -p "$output_dir"
if [[ -e "$log_path" ]]; then
  print -u2 "refusing to overwrite existing log: $log_path"
  exit 1
fi

cd "$project_root"
exec >>"$log_path" 2>&1

print "[wrapper-start] session=eis_adv_02"
print "[wrapper-command] $command_text"
uv run python tools/probe_eis_adversarial_intervals.py \
  --bands 31,47,63,95,127,191,255,383,511,767,1023,1535,2047,4095,9999,19999 \
  --output-prefix working_data/endpoint-image-tractability/EIS-adv-02 \
  --uniform-per-row 500 \
  --adversarial-per-row 100000 \
  --stress-at-n 4000 \
  --stress-uniform 2 \
  --stress-adversarial 20000 \
  --analysis-every 1000 \
  --stress-analysis-every 5000 \
  --restart-every 10000 \
  --random-acceptance 0.02 \
  --component-cap 128 \
  --checkpoint-every 1000 \
  --heartbeat-seconds 2 \
  --seed 20260817 \
  --session-name eis_adv_02 \
  --log-path working_data/endpoint-image-tractability/EIS-adv-02.log \
  --command "$command_text"
print "[wrapper-complete] session=eis_adv_02"
