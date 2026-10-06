# AB-Sturmian `n<=1024` Baseline

Date: 2026-06-29  
Status: exact active-phase baseline for the current Layer 1.5 probe

## Slice

This baseline uses:

- report family: `ab-active-phase-support` and `ab-active-phase-summary`
- catalog filter: positive `D` rows only
- nominal cutoff: `n <= 1024`
- actual positive-`D` catalog rows in this slice: `11`
- largest catalog row in the slice: `(485,306)`

The nominal `1024` cutoff does not currently reach a positive-`D` catalog row
near `n=1024`; in the present catalog the slice tops out at `n=485`.

## Artifacts

- active support baseline CSV:
  [`working_data/ab_sturmian_n1024_baseline_active_phase_support_n1024_e8.csv`](../../../working_data/ab_sturmian_n1024_baseline_active_phase_support_n1024_e8.csv)
- active support stderr log:
  [`working_data/ab_sturmian_n1024_baseline_active_phase_support.stderr.log`](../../../working_data/ab_sturmian_n1024_baseline_active_phase_support.stderr.log)
- active summary CSV:
  [`working_data/ab_sturmian_n1024_baseline_active_phase_summary_n1024_e8.csv`](../../../working_data/ab_sturmian_n1024_baseline_active_phase_summary_n1024_e8.csv)
- active summary stderr log:
  [`working_data/ab_sturmian_n1024_baseline_active_phase_summary.stderr.log`](../../../working_data/ab_sturmian_n1024_baseline_active_phase_summary.stderr.log)
- stride comparison CSV:
  [`working_data/ab_sturmian_n1024_stride_comparison.csv`](../../../working_data/ab_sturmian_n1024_stride_comparison.csv)
- stride comparison log:
  [`working_data/ab_sturmian_n1024_stride_comparison.stderr.log`](../../../working_data/ab_sturmian_n1024_stride_comparison.stderr.log)

## Active Summary (`stride=8`)

Top-line counts from `ab-active-phase-summary`:

- sampled entrances: `223`
- summary rows: `223`
- exact active cells represented: `225`
- harmful-middle-nonempty cells: `2`

Extrema:

- worst selector gap: `-1670` at row `(485,306)`, entrance `88`, worst phase `86`
- smallest selector ratio: `0.0` at row `(2,1)`, entrance `0`, worst phase `0`
- largest active width `W_p`: `2194` at row `(485,306)`, entrance `384`

Aggregate histograms over exact active cells:

- window type:
  - `center-to-cap`: `221`
  - `point-cell`: `3`
  - `floor+order-to-cap`: `1`
- corridor type:
  - `singleton-residue`: `214`
  - `sparse-residue-corridor`: `9`
  - `dyadic-trivial`: `2`

The dominant empirical picture on this slice is therefore:

- almost every exact active cell is `center-to-cap`
- almost every corridor is `singleton-residue`
- harmful-middle occupancy is rare on this slice

## Stride Comparison

Measured on `ab-active-phase-support` over the same positive-`D` slice:

| stride | sampled entrances | detail rows | elapsed seconds | entrances/sec |
|---|---:|---:|---:|---:|
| 8 | 223 | 225 | 2.077077 | 107.362407 |
| 4 | 441 | 443 | 3.939894 | 111.931949 |
| 2 | 873 | 876 | 7.518543 | 116.112928 |
| 1 | 1738 | 1742 | 14.990273 | 115.941849 |

Observed scaling:

- elapsed time is close to linear in the number of sampled entrances
- throughput stays roughly flat near `108` to `116` entrances/sec
- after the integer-kernel rewrite, the current runtime is consistent with the
  coarse `O(\sum n^2 / \text{entrance_stride})` model with a much smaller
  constant factor than before

## Immediate Takeaway

`entrance_stride=8` is a reasonable exploratory baseline for the current
positive-`D` catalog slice.  It preserves the same qualitative active-phase
picture seen at denser strides while keeping runtime low enough for routine
streaming and detached sweeps.
