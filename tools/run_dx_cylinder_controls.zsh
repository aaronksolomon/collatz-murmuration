#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec .venv/bin/python -m tools.probe_dx_cylinder_controls --mode both --input working_data/direct_exclusion/DX-L2-uniform-01/rows.csv --prefix-input working_data/direct_exclusion/DX-S2-scale-02/prefixes.csv --rows 149:94,485:306,997:629 --samples 32 --seed 20260912 --min-completions 256 --max-length 32 --max-dp-cells 2000000 --seconds 900 --output working_data/direct_exclusion/DX-S3-01 >> working_data/direct_exclusion/DX-S3-01.log 2>&1
