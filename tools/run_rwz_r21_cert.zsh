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

RWZ_DATA_DIR=working_data/root-word-zero-exclusion
RWZ_OUTPUT_PREFIX=${RWZ_DATA_DIR}/RWZ-r21-cert-${RWZ_RUN_ID}
RWZ_LOG_PATH=${RWZ_OUTPUT_PREFIX}.log
RWZ_SESSION_NAME=rwz_r21_cert_${RWZ_RUN_ID}
RWZ_TOP_TUPLES=${RWZ_DATA_DIR}/RWZ-k2-env-01-top-tuples.csv
RWZ_EDGES=${RWZ_DATA_DIR}/RWZ-k2-env-01-edges.csv
RWZ_Q20_DEPTHS=${RWZ_DATA_DIR}/RWZ-k2-prefix-01-depths.csv
RWZ_Q20_TUPLES=${RWZ_DATA_DIR}/RWZ-k2-prefix-01-tuples.csv
RWZ_Q20_CHECKPOINT=${RWZ_DATA_DIR}/RWZ-k2-prefix-01-checkpoint.json
RWZ_Q24_TUPLES=${RWZ_DATA_DIR}/RWZ-k2-bdry-01-tuples.csv
RWZ_Q24_SLICES=${RWZ_DATA_DIR}/RWZ-k2-bdry-01-slices.csv
RWZ_Q24_CHECKPOINT=${RWZ_DATA_DIR}/RWZ-k2-bdry-01-checkpoint.json
RWZ_Q24_WITNESSES=${RWZ_DATA_DIR}/RWZ-k2-bdry-01-witnesses.jsonl
RWZ_COMMAND=".venv/bin/python tools/probe_rwz_r21_cert.py --top-tuples ${RWZ_TOP_TUPLES} --edges ${RWZ_EDGES} --q20-depths ${RWZ_Q20_DEPTHS} --q20-tuples ${RWZ_Q20_TUPLES} --q20-checkpoint ${RWZ_Q20_CHECKPOINT} --q24-tuples ${RWZ_Q24_TUPLES} --q24-slices ${RWZ_Q24_SLICES} --q24-checkpoint ${RWZ_Q24_CHECKPOINT} --q24-witnesses ${RWZ_Q24_WITNESSES} --output-prefix ${RWZ_OUTPUT_PREFIX} --heartbeat-seconds 2 --session-name ${RWZ_SESSION_NAME} --log-path ${RWZ_LOG_PATH}"

cd "${RWZ_REPO_ROOT}"
exec .venv/bin/python tools/probe_rwz_r21_cert.py \
  --top-tuples "${RWZ_TOP_TUPLES}" \
  --edges "${RWZ_EDGES}" \
  --q20-depths "${RWZ_Q20_DEPTHS}" \
  --q20-tuples "${RWZ_Q20_TUPLES}" \
  --q20-checkpoint "${RWZ_Q20_CHECKPOINT}" \
  --q24-tuples "${RWZ_Q24_TUPLES}" \
  --q24-slices "${RWZ_Q24_SLICES}" \
  --q24-checkpoint "${RWZ_Q24_CHECKPOINT}" \
  --q24-witnesses "${RWZ_Q24_WITNESSES}" \
  --output-prefix "${RWZ_OUTPUT_PREFIX}" \
  --heartbeat-seconds 2 \
  --session-name "${RWZ_SESSION_NAME}" \
  --log-path "${RWZ_LOG_PATH}" \
  --command "${RWZ_COMMAND}" >"${RWZ_LOG_PATH}" 2>&1
