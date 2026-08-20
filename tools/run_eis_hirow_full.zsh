#!/bin/zsh
set -euo pipefail

project_root=USER_HOME/Desktop/Projects/collatz
python_path="$project_root/.venv/bin/python"
output_dir="$project_root/working_data/endpoint-image-tractability"
log_path="$output_dir/EIS-hirow-02.log"
rows="101:59:5,101:58:7,101:54:17,127:77:5,127:74:7,127:75:23,191:113:5,191:112:7,191:116:23,255:149:5,255:146:17,255:157:23,1001:599:5,1001:604:7,1001:564:31,1023:613:5,1023:610:17,1023:619:29,1535:917:5,1535:922:7,1535:914:17,2047:1229:5,2047:1226:7,2047:1234:17"
command_text=".venv/bin/python tools/probe_eis_hirow_closure.py --rows $rows --output-prefix working_data/endpoint-image-tractability/EIS-hirow-02 --uniform-per-row 5000 --pair-budget 10000 --chains-per-row 20 --checkpoint-every 500 --heartbeat-seconds 2 --seed 20260819 --session-name eis_hirow_02 --log-path working_data/endpoint-image-tractability/EIS-hirow-02.log"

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

print "[wrapper-start] session=eis_hirow_02"
print "[wrapper-command] $command_text"
"$python_path" tools/probe_eis_hirow_closure.py \
  --rows "$rows" \
  --output-prefix working_data/endpoint-image-tractability/EIS-hirow-02 \
  --uniform-per-row 5000 \
  --pair-budget 10000 \
  --chains-per-row 20 \
  --checkpoint-every 500 \
  --heartbeat-seconds 2 \
  --seed 20260819 \
  --session-name eis_hirow_02 \
  --log-path working_data/endpoint-image-tractability/EIS-hirow-02.log \
  --command "$command_text"
print "[wrapper-complete] session=eis_hirow_02"
