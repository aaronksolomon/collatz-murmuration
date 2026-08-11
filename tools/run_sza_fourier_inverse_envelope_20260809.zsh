#!/bin/zsh
set -eu

panel=${1:?usage: run_sza_fourier_inverse_envelope_20260809.zsh calibration|heldout}
log_path=working_data/sparse_zero_avoidance/sza_fourier_inverse_envelope_20260809.log

case "$panel" in
  calibration)
    uv run python tools/probe_sza_fourier_inverse_envelope.py \
      --panel calibration \
      --input-prefix working_data/sparse_zero_avoidance/sza_spectral_supply_pilot_20260808 \
      --output-prefix working_data/sparse_zero_avoidance/sza_fourier_inverse_envelope_calibration_20260809 \
      --heartbeat-seconds 3 \
      --checkpoint-every 1000 \
      --session-name sza_fourier_envelope_cal_20260809 \
      --log-path "$log_path" >>"$log_path" 2>&1
    ;;
  heldout)
    uv run python tools/probe_sza_fourier_inverse_envelope.py \
      --panel heldout \
      --input-prefix working_data/sparse_zero_avoidance/sza_spectral_supply_heldout_18_11_20260808 \
      --input-prefix working_data/sparse_zero_avoidance/sza_spectral_supply_heldout_21_13_20260808 \
      --output-prefix working_data/sparse_zero_avoidance/sza_fourier_inverse_envelope_heldout_20260809 \
      --calibration-selection working_data/sparse_zero_avoidance/sza_fourier_inverse_envelope_calibration_20260809_selection.json \
      --heartbeat-seconds 3 \
      --checkpoint-every 1000 \
      --session-name sza_fourier_envelope_hold_20260809 \
      --log-path "$log_path" >>"$log_path" 2>&1
    ;;
  *)
    print -u2 "unknown panel: $panel"
    exit 2
    ;;
esac
