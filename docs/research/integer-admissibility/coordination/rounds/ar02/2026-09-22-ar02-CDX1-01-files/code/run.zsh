#!/bin/zsh
set -eu

RUN_ROOT=${0:A:h}
REPO_ROOT=${RUN_ROOT:h:h:h}
SOURCE_ROOT=${REPO_ROOT}/docs/research/integer-admissibility/tmp/collatz_ar02
SOURCE=${SOURCE_ROOT}/verify_head48.cpp
BINARY=${RUN_ROOT}/verify_head48
LOG=${RUN_ROOT}/run.log
STATUS=${RUN_ROOT}/status.jsonl

timestamp() { date '+%Y-%m-%dT%H:%M:%S%z' }

print -r -- "[start] $(timestamp) compile=$SOURCE" >> "$LOG"
clang++ -O3 -std=c++17 "$SOURCE" -o "$BINARY" >> "$LOG" 2>&1
print -r -- "{\"event\":\"compiled\",\"time\":\"$(timestamp)\"}" >> "$STATUS"

run_mode() {
  local mode=$1
  local output=${RUN_ROOT}/reproduced-${mode}.txt
  local errors=${RUN_ROOT}/reproduced-${mode}.err
  local started=$(date +%s)
  print -r -- "[mode-start] $(timestamp) mode=$mode" >> "$LOG"
  print -r -- "{\"event\":\"mode_start\",\"mode\":\"$mode\",\"time\":\"$(timestamp)\"}" >> "$STATUS"
  if [[ "$mode" == "affine" ]]; then
    "$BINARY" affine > "$output" 2> "$errors" &
  else
    "$BINARY" > "$output" 2> "$errors" &
  fi
  local child=$!
  while kill -0 "$child" 2>/dev/null; do
    print -r -- "[heartbeat] $(timestamp) mode=$mode elapsed=$(( $(date +%s) - started ))s pid=$child" >> "$LOG"
    sleep 5
  done
  set +e
  wait "$child"
  local rc=$?
  set -e
  print -r -- "[mode-end] $(timestamp) mode=$mode rc=$rc elapsed=$(( $(date +%s) - started ))s" >> "$LOG"
  print -r -- "{\"event\":\"mode_end\",\"mode\":\"$mode\",\"exit_code\":$rc,\"elapsed_seconds\":$(( $(date +%s) - started )),\"time\":\"$(timestamp)\"}" >> "$STATUS"
  if (( rc != 0 )); then
    return "$rc"
  fi
}

run_mode affine
run_mode direct
print -r -- "[complete] $(timestamp)" >> "$LOG"
print -r -- "{\"event\":\"complete\",\"time\":\"$(timestamp)\"}" >> "$STATUS"
