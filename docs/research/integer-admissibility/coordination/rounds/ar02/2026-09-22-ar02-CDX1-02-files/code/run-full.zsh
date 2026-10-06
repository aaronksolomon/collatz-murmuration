#!/bin/zsh
set -euo pipefail
setopt NO_BG_NICE

repo_root="${0:A:h}/../../../../../.."
repo_root="${repo_root:A}"
lane="$repo_root/docs/research/integer-admissibility/coordination/2026-09-22-ar02-CDX1-02-files"
package="$lane/evidence/original-package"
run_dir="$repo_root/working_data/integer-admissibility/ar02-head45-verify"
mkdir -p "$run_dir/flat-chunks"
exec >"$run_dir/run.log" 2>&1

echo "[start] $(date -Iseconds)"
echo "[audit] default arbitrary-precision audit"
python3 "$package/verify.py" >"$run_dir/default-audit.log"
cat "$run_dir/default-audit.log"

echo "[compile] radix and flat implementations"
c++ -O3 -std=c++17 "$package/prefix_tree.cpp" -o "$run_dir/prefix_tree"
c++ -O3 -std=c++17 "$package/screen.cpp" -o "$run_dir/screen"

echo "[radix] start"
"$run_dir/prefix_tree" 45 737824103419 >"$run_dir/tree.json" 2>"$run_dir/tree.stderr" &
pid=$!
while kill -0 "$pid" 2>/dev/null; do
  echo "[heartbeat] phase=radix elapsed_running=true time=$(date -Iseconds)"
  sleep 3
done
wait "$pid"
echo "[radix] complete"

chunk=33554432
for part in {0..31}; do
  first=$((part * chunk))
  label=$(printf '%02d' "$part")
  echo "[flat] start chunk=$label first=$first count=$chunk"
  "$run_dir/screen" 44 737824103419 "$chunk" 10000 "$first" \
    >"$run_dir/flat-chunks/chunk-$label.json" \
    2>"$run_dir/flat-chunks/chunk-$label.stderr" &
  pid=$!
  while kill -0 "$pid" 2>/dev/null; do
    echo "[heartbeat] phase=flat chunk=$label time=$(date -Iseconds)"
    sleep 3
  done
  wait "$pid"
  echo "[flat] complete chunk=$label covered=$(((part + 1) * chunk))"
done

echo "[compare] aggregate and verify"
python3 "$lane/code/aggregate.py" "$run_dir" "$package"
echo "[complete] $(date -Iseconds)"
