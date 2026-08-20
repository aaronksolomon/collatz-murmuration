#!/bin/zsh
set -euo pipefail
setopt noclobber

RWZ_TOOL_DIR=${0:A:h}
RWZ_REPO_ROOT=${RWZ_TOOL_DIR:h}
RWZ_RUN_ID=${1:-01}
if [[ ${RWZ_RUN_ID} != [0-9][0-9] ]]; then
  print -u2 "run id must be exactly two digits"
  exit 2
fi
RWZ_OUTPUT_PREFIX="working_data/root-word-zero-exclusion/RWZ-r22-cert-${RWZ_RUN_ID}"
RWZ_LOG_PATH="${RWZ_OUTPUT_PREFIX}.log"
RWZ_SESSION_NAME="rwz_r22_cert_${RWZ_RUN_ID}"
RWZ_COMMAND=".venv/bin/python tools/probe_rwz_r22_cert.py --output-prefix ${RWZ_OUTPUT_PREFIX} --heartbeat-seconds 2 --session-name ${RWZ_SESSION_NAME} --log-path ${RWZ_LOG_PATH}"

cd "${RWZ_REPO_ROOT}"
exec .venv/bin/python tools/probe_rwz_r22_cert.py \
  --output-prefix "${RWZ_OUTPUT_PREFIX}" \
  --heartbeat-seconds 2 \
  --session-name "${RWZ_SESSION_NAME}" \
  --log-path "${RWZ_LOG_PATH}" \
  --command "${RWZ_COMMAND}" >"${RWZ_LOG_PATH}" 2>&1
