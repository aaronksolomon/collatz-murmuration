#!/bin/zsh
set -eu
cd USER_HOME/Desktop/Projects/collatz
mkdir -p working_data/lop8-cr08/l23-seam-lift
exec .venv/bin/python -u docs/research/integer-admissibility/coordination/rounds/cr08/2026-09-30-cr08-LOP8-23-files/seam_lift.py > working_data/lop8-cr08/l23-seam-lift/run.log 2>&1
