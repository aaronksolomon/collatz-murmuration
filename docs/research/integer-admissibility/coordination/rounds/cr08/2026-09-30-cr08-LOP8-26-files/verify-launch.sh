#!/bin/zsh
set -eu
cd USER_HOME/Desktop/Projects/collatz
mkdir -p working_data/lop8-cr08/l26-integers
set -o noclobber
exec .venv/bin/python -u docs/research/integer-admissibility/coordination/rounds/cr08/2026-09-30-cr08-LOP8-26-files/verify.py --input docs/research/integer-admissibility/coordination/rounds/cr08/2026-09-30-cr08-LOP8-26-files/certificates.json --output working_data/lop8-cr08/l26-integers/verify.json --checkpoint working_data/lop8-cr08/l26-integers/verify-checkpoint.jsonl > working_data/lop8-cr08/l26-integers/verify.log 2>&1
