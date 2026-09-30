#!/bin/zsh
set -eu
cd USER_HOME/Desktop/Projects/collatz
trace_output=working_data/cr08-lop8/trajectory17
mkdir -p "$trace_output"
setopt NOCLOBBER
exec .venv/bin/python -u docs/research/integer-admissibility/coordination/rounds/cr08/2026-09-29-cr08-LOP8-17-files/code/trace_pilot.py --output-dir "$trace_output" --seconds 90 > "$trace_output/stdout.log" 2> "$trace_output/stderr.log"
