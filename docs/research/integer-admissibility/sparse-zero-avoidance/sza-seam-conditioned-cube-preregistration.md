# SZA Seam-Conditioned Canonical-Cube Aggregation Preregistration

Date: 2026-08-09

Status: adapted active Spike H; no cube-aggregation output inspected at registration

Spike G found weak compression of full dual words but six longest-corridor
seams among the sixteen largest height-stratified contributions on each row.
For each exact row, freeze those sixteen $(k,H)$ strata before evaluating any
canonical cube statistic.

For every frozen stratum, enumerate the `SZA-R7` canonical cube of every base
bridge of height $H$. Record cube dimension, exact product-cosine magnitude,
$1/16$ phase-exception count, vertex coverage multiplicity, and the longest
dual-corridor seam inherited from Spike G. Evaluate separately:

1. the raw overlapping cube sum and square function;
2. the exact inverse-multiplicity partition of unity on the covered vertices;
3. deterministic first-base ownership blocks; and
4. the direct Fourier sum on the distinct covered vertices.

The inverse-multiplicity sum must reproduce the direct covered-vertex sum
numerically to tolerance. The probe reports ratios and seam strata only; it
does not assert an analytic inequality. Concentration of bounded aggregation
ratios within repeated seams supports a seam-conditioned theorem target.
Unbounded or row-specific budgets falsify this finite formulation of the
globalization mechanism.

## Detached Run

- session: `sza_seam_cubes_20260809`
- launcher: `tools/run_sza_seam_conditioned_cubes_20260809.zsh`
- log: `working_data/sparse_zero_avoidance/sza_seam_conditioned_cubes_20260809.log`
- outputs: `working_data/sparse_zero_avoidance/sza_seam_cubes_*_20260809_*`
