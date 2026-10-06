#!/bin/zsh
set -euo pipefail

SCRIPT_DIR="${0:A:h}"
REPO_ROOT="${SCRIPT_DIR:h}"
cd "$REPO_ROOT"

.venv/bin/python tools/probe_tft1_edge.py \
  --pinned-profiles-path working_data/target-fiber-testing/TFT-t0-01-profile-endpoints.csv \
  --pinned-targets-path working_data/target-fiber-testing/TFT-t0-01-targets.csv \
  --output-prefix working_data/target-fiber-testing/TFT-t1e-01 \
  --expected-profile-hash db371b47e545fd8098ef5de6323136e91dd03be8dee2a570c32815a0f37f5c60 \
  --expected-target-hash 4bc36b72dca0b2a3536f0b650e6b3629f3bce144d899cecb5a4a71eb520f329f \
  --expected-cells 48 \
  --checkpoint-interval 2000 \
  --heartbeat-seconds 2 \
  --wall-seconds 900 \
  --session-name tft_t1e_01 \
  --log-path working_data/target-fiber-testing/TFT-t1e-01.log \
  >> working_data/target-fiber-testing/TFT-t1e-01.log 2>&1
