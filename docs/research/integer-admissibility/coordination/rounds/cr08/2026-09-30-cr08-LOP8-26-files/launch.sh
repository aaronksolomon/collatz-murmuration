#!/bin/zsh
set -eu
cd USER_HOME/Desktop/Projects/collatz
mkdir -p working_data/lop8-cr08/l26-integers
exec .venv/bin/python -u docs/research/integer-admissibility/coordination/rounds/cr08/2026-09-30-cr08-LOP8-26-files/construct.py --output-dir working_data/lop8-cr08/l26-integers > working_data/lop8-cr08/l26-integers/run.log 2>&1
