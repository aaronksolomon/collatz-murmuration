#!/bin/zsh
set -eu
exec >working_data/progress.log 2>&1
ulimit -t 120
ulimit -d 524288
python3 -u compare.py
