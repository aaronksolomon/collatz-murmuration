#!/bin/zsh
set -eu
cd USER_HOME/Desktop/Projects/collatz
run_dir=working_data/LOP8/cr09-j2-preflight-20260930
mkdir -p "$run_dir"
exec .venv/bin/python -u docs/research/integer-admissibility/coordination/rounds/cr09/2026-09-30-cr09-LOP8-10-files/code/run_guard.py "$run_dir" > "$run_dir/run.log" 2>&1
