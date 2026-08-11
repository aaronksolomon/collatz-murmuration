#!/bin/zsh
set -euo pipefail

cd USER_HOME/Desktop/Projects/collatz

run_log=working_data/sparse_zero_avoidance/sza_height_dual_spectrum_20260809.log
exec >> "$run_log" 2>&1

session=sza_height_dual_20260809
python_bin=.venv/bin/python
tool=tools/probe_sza_height_dual_spectrum.py
base=working_data/sparse_zero_avoidance

"$python_bin" "$tool" --input-prefix "$base/sza_spectral_supply_pilot_20260808" \
  --row 12/7 --output-prefix "$base/sza_height_dual_12_7_20260809" \
  --heartbeat-seconds 3 --checkpoint-every 25 \
  --session-name "$session" --log-path "$run_log"

"$python_bin" "$tool" --input-prefix "$base/sza_spectral_supply_pilot_20260808" \
  --row 13/8 --output-prefix "$base/sza_height_dual_13_8_20260809" \
  --heartbeat-seconds 3 --checkpoint-every 25 \
  --session-name "$session" --log-path "$run_log"

"$python_bin" "$tool" --input-prefix "$base/sza_spectral_supply_heldout_18_11_20260808" \
  --row 18/11 --output-prefix "$base/sza_height_dual_18_11_20260809" \
  --heartbeat-seconds 3 --checkpoint-every 100 \
  --session-name "$session" --log-path "$run_log"

"$python_bin" "$tool" --input-prefix "$base/sza_spectral_supply_heldout_21_13_20260808" \
  --row 21/13 --output-prefix "$base/sza_height_dual_21_13_20260809" \
  --heartbeat-seconds 3 --checkpoint-every 250 \
  --session-name "$session" --log-path "$run_log"
