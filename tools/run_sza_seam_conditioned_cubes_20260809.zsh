#!/bin/zsh
set -euo pipefail

cd USER_HOME/Desktop/Projects/collatz
run_log=working_data/sparse_zero_avoidance/sza_seam_conditioned_cubes_20260809.log
exec >> "$run_log" 2>&1

session=sza_seam_cubes_20260809
tool=tools/probe_sza_seam_conditioned_cubes.py
base=working_data/sparse_zero_avoidance

for spec in \
  "12_7:sza_spectral_supply_pilot_20260808" \
  "13_8:sza_spectral_supply_pilot_20260808" \
  "18_11:sza_spectral_supply_heldout_18_11_20260808" \
  "21_13:sza_spectral_supply_heldout_21_13_20260808"
do
  row=${spec%%:*}
  source=${spec#*:}
  .venv/bin/python "$tool" \
    --bridges "$base/${source}_bridges.csv" \
    --strata "$base/sza_height_dual_${row}_20260809_strata.csv" \
    --output-prefix "$base/sza_seam_cubes_${row}_20260809" \
    --session-name "$session" --log-path "$run_log"
done
