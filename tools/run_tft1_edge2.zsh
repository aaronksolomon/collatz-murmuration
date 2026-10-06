#!/bin/zsh
set -euo pipefail

SCRIPT_DIR="${0:A:h}"
REPO_ROOT="${SCRIPT_DIR:h}"
cd "$REPO_ROOT"

.venv/bin/python tools/probe_tft1_edge2.py \
  --pinned-profiles-path working_data/endpoint-image-tractability/IA14.2-fs3a-01-profiles.csv \
  --pinned-rows-path working_data/endpoint-image-tractability/IA14.2-fs3a-01-rows.csv \
  --output-prefix working_data/target-fiber-testing/TFT-t1e-02 \
  --expected-profile-hash 369f4715c58a6981904cc5765a7d28b9a4f07af7f726f46fe712009fee9fb636 \
  --expected-row-hash 3e57c9459477ac167ce61c00060748b258edce7a8321dddfe29c4641978cd9ee \
  --expected-cells 78 \
  --expected-gap-length 177 \
  --checkpoint-interval 10000 \
  --heartbeat-seconds 2 \
  --wall-seconds 3600 \
  --memory-gib 8 \
  --output-gib 8 \
  --session-name tft_t1e_02 \
  --log-path working_data/target-fiber-testing/TFT-t1e-02.log \
  >> working_data/target-fiber-testing/TFT-t1e-02.log 2>&1
