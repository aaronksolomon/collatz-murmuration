#!/bin/zsh
set -euo pipefail

cd USER_HOME/Desktop/Projects/collatz
run_log=working_data/sparse_zero_avoidance/sza_rank_three_holonomy_20260809.log
exec >> "$run_log" 2>&1

.venv/bin/python tools/probe_sza_rank_three_holonomy.py \
  --bridges working_data/sparse_zero_avoidance/sza_crt_amplitude_calibration_20260808_bridges.csv \
  --bridges working_data/sparse_zero_avoidance/sza_crt_amplitude_extension_20260808_bridges.csv \
  --candidates working_data/sparse_zero_avoidance/sza_adaptive_window_calibration_20260809_triangle_candidates.csv \
  --candidates working_data/sparse_zero_avoidance/sza_adaptive_window_extension_20260809_triangle_candidates.csv \
  --output-prefix working_data/sparse_zero_avoidance/sza_rank_three_holonomy_20260809 \
  --session-name sza_rank3_holonomy_20260809 --log-path "$run_log"
