#!/bin/zsh
set -eu

cd USER_HOME/Desktop/Projects/collatz
mkdir -p working_data/cross-row-structure

exec uv run python tools/probe_ia15_prime_rows.py \
  --min-n 100 \
  --max-n 1000 \
  --per-n 3 \
  --output-prefix working_data/cross-row-structure/IA15-pl0-01 \
  >> working_data/cross-row-structure/IA15-pl0-01.log 2>&1
