#!/bin/zsh
set -eu
cd USER_HOME/Desktop/Projects/collatz
run_dir=working_data/LOP8/cr09-two-excursions-20261001
mkdir "$run_dir"
source_file=docs/research/integer-admissibility/coordination/rounds/cr09/2026-10-01-cr09-LOP8-13-files/results/roots.jsonl
exec .venv/bin/python -u docs/research/integer-admissibility/coordination/rounds/cr09/2026-10-01-cr09-LOP8-14-files/code/run_guard.py "$source_file" "$run_dir" > "$run_dir/run.log" 2>&1
