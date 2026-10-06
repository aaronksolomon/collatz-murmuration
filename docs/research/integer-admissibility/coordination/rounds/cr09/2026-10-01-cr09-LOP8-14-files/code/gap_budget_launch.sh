#!/bin/zsh
set -eu
cd USER_HOME/Desktop/Projects/collatz
run_dir=working_data/LOP8/cr09-gap3-budget-20261001
mkdir "$run_dir"
artifact_dir=docs/research/integer-admissibility/coordination/rounds/cr09/2026-10-01-cr09-LOP8-14-files
exec .venv/bin/python -u "$artifact_dir/code/gap_budget_guard.py" "$artifact_dir/results/roots.jsonl" "$run_dir" > "$run_dir/run.log" 2>&1
