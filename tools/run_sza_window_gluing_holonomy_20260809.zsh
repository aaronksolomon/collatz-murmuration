#!/bin/zsh
set -euo pipefail

cd USER_HOME/Desktop/Projects/collatz
run_log=working_data/sparse_zero_avoidance/sza_window_gluing_holonomy_20260809.log
exec >> "$run_log" 2>&1

.venv/bin/python tools/probe_sza_window_gluing_holonomy.py \
  --input working_data/sparse_zero_avoidance/sza_crt_amplitude_extension_20260808_bridges.csv \
  --ordinal 19468 --entrance 11 \
  --output-prefix working_data/sparse_zero_avoidance/sza_window_gluing_holonomy_20260809 \
  --session-name sza_window_glue_20260809 --log-path "$run_log"
