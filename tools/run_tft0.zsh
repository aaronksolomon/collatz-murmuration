#!/bin/zsh
set -euo pipefail

SCRIPT_DIR="${0:A:h}"
REPO_ROOT="${SCRIPT_DIR:h}"
cd "$REPO_ROOT"

.venv/bin/python tools/probe_tft0.py \
  --small-rows-path working_data/endpoint-image-tractability/EIS-rowtrans-01-rows.csv \
  --large-profiles-path working_data/endpoint-image-tractability/IA14.2-ap2a-01-profiles.csv \
  --large-image-path working_data/endpoint-image-tractability/IA14.2-ap2a-01-image.csv \
  --output-prefix working_data/target-fiber-testing/TFT-t0-01 \
  --expected-small-hash 80e585717a76709c1db74f129af2bcc2fc44a1ad4a93502e4501696c5d530682 \
  --expected-large-profiles-hash 221a05bf6314590b58d1a2c71f8122c06fc9b67ac6bee86f5a633509075e8744 \
  --expected-large-image-hash 2cdbb5cc078901c751e06ed521813cc130306d810ff3fb21fcf18fa6d6a70473 \
  --expected-small-profiles 216245 \
  --heartbeat-seconds 2 \
  --wall-seconds 3600 \
  --session-name tft_t0_01 \
  --log-path working_data/target-fiber-testing/TFT-t0-01.log \
  >> working_data/target-fiber-testing/TFT-t0-01.log 2>&1
