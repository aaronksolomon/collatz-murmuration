#!/bin/zsh
set -euo pipefail
cd USER_HOME/Desktop/Projects/collatz
exec .venv/bin/python tools/probe_dx_family_lab.py --mode controls --rows 100:63,199:125,501:316,997:629,149:94,233:147,317:200,401:253,485:306 --samples 32 --seed 20260912 --seconds 600 --output working_data/direct_exclusion/DX-L1-01 >> working_data/direct_exclusion/DX-L1-01.log 2>&1
