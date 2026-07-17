# Empirical Result Index

Date: 2026-07-16  
Status: active index of reviewed computational evidence

This index complements `theory-result-index.md`.  It contains empirical
findings only when their population, method, domain, uncertainty, provenance,
and interpretation boundary are explicit.

New workspace-level promotions are governed by
[`results-file-standard.md`](./results-file-standard.md) and live in a file
named `<workspace-folder-name>-emp-results.md`. Routine probe summaries remain
in `working_data/` and the active work ledger. Some entries below predate this
file convention and retain their existing canonical synthesis link until that
workspace is deliberately migrated; the evidence threshold is unchanged.

## Evidence classes

| Label | Meaning |
|---|---|
| **Exact census** | Exhaustive enumeration on the stated finite domain, with exact arithmetic or independently checked tolerances. |
| **Reviewed sample** | Reproducible sampling design, seed and population definition, durable raw output, uncertainty or coverage statement, and reviewed compact summary. |
| **Legacy reviewed sample** | Valuable reproducible historical data whose design is heterogeneous or lacks one current standard; limitations are explicit. |
| **Exploratory** | Useful probe output not yet suitable for a canonical empirical claim. It is not indexed as a result. |

Promotion to `data/` is reserved for small reviewed summaries or regression
datasets.  Large records and logs remain in `working_data/` and are linked by
their result files.

## ER1 — Fixed-row $\rho\bmod D$ random-residue null model

**Class: exact census plus reviewed samples.**

On the declared exact small rows, characteristic-function and occupancy
calculations are consistent with the uniform-residue model; sampled larger-row
occupancy and collision panels track the corresponding Poisson predictions.
The higher-sample panel through row $(160,100)$ has maximum final-row occupancy
error about 0.30 percentage points.  No tested family exhibits a reliable
residue-zero concentration signal.

- canonical synthesis:
  [`rho-cascade/rho-cf-spectrum-probe-survey.md`](./rho-cascade/rho-cf-spectrum-probe-survey.md)
- reviewed exact anchors:
  [`../../data/rho_divisibility_exact_anchors_20260705.csv`](../../data/rho_divisibility_exact_anchors_20260705.csv)
- reviewed final checkpoints from the long-range and higher-sample panels:
  [`../../data/rho_divisibility_sampled_panels_20260712.csv`](../../data/rho_divisibility_sampled_panels_20260712.csv)
- reviewed compact convergence trace for the row-$(10000,6309)$ gcd panel:
  [`../../data/rho_high_epoch_gcd_panel_20260712.csv`](../../data/rho_high_epoch_gcd_panel_20260712.csv)
- public explanation:
  [`../explanations/integer-admissibility-explainer.md`](../explanations/integer-admissibility-explainer.md)
- large-run summaries: `working_data/rho_divisibility/*summary.md`
- boundary: the high-epoch gcd panels test factor absorption in selected word
  families; they are not a whole-row equidistribution theorem.

The explainer figures read these tracked tables directly. Their generator no
longer chooses the newest untracked file from `working_data/`.

## ER2 — Supplied-window row-scaled floor quantiles

**Class: legacy reviewed sample.**

Across six reviewed supplied-window panels from $n=65$ through $402$, the
median AB-normalized floor obeys

```math
n\,r_{0.50}\in[19.60,23.80],
```

and the $90$th percentile obeys

```math
n\,r_{0.90}\in[28.65,40.73].
```

- result file:
  [`integer-admissibility/word-floor-exclusion/word-floor-exclusion-emp-results.md`](./integer-admissibility/word-floor-exclusion/word-floor-exclusion-emp-results.md)
- reviewed data:
  [`../../data/ia_supplied_floor_quantiles_20260613.csv`](../../data/ia_supplied_floor_quantiles_20260613.csv)
- boundary: heterogeneous search designs; quantile evidence within matched
  cohorts, not a cycle-word envelope.

## ER3 — Uniform fixed-row word-floor and dyadic-mass baseline

**Class: reviewed sample.**

On seven positive-denominator near-critical rows from $n=65$ through $1024$,
10,000 independent uniform fixed-weight words per row give

```math
n r_{0.50}\in[18.30,25.43],
\qquad
n r_{0.90}\in[27.25,46.27].
```

Each empirical CDF has a 99% DKW error band of `0.0162763`. The bridge dyadic
mass $Q_2(L)=\sum_p2^{-L_p}$ has correlation `0.99922`–`0.99970` with the floor
ratio, and the median $u r/Q_2$ lies in `0.98314`–`0.99547`.

- program:
  [`integer-admissibility/word-floor-exclusion/`](./integer-admissibility/word-floor-exclusion/)
- probe: `tools/probe_random_word_floor_distribution.py`
- result file:
  [`integer-admissibility/word-floor-exclusion/word-floor-exclusion-emp-results.md`](./integer-admissibility/word-floor-exclusion/word-floor-exclusion-emp-results.md)
- reviewed data:
  [`../../data/ia_random_word_floor_baseline_20260716.csv`](../../data/ia_random_word_floor_baseline_20260716.csv)
- boundary: uniform fixed-row words only; DKW controls distribution error, not
  the maximum or any cycle-candidate envelope.

## ER4 — Large-row uniform fixed-row floor scaling

**Class: reviewed sample.**

At near-critical rows $n=10^4,10^5,10^6$, a log-coordinate integer-word
engine evaluated 4,000, 800, and 200 independent uniform fixed-weight words.
The median of $n$ times the AB-normalized cyclic floor was respectively

```math
25.55,\qquad 23.42,\qquad 22.91,
```

and the $90$th percentiles were $48.36$, $49.15$, and $43.61$.  This extends
the finite-panel bulk $C/n$ signal by three orders of magnitude in row length.
The 99% DKW CDF-error bounds are `0.0257`, `0.0575`, and `0.1151`; the
million-row cohort therefore establishes scale, not a precise tail quantile.
Combining $n=1024,10^4,10^5,10^6$ with simultaneous 99%
Bonferroni–DKW median bands leaves the common compatibility interval
$C_{0.50}\in[24.87,25.21]$. Thus a stable median constant near $25$ is
supported, while convergence and any worst-case ceiling remain open.

- engine: `collatz.rho_int`
- probe: `tools/probe_large_row_log_floor.py`
- result file:
  [`integer-admissibility/word-floor-exclusion/word-floor-exclusion-emp-results.md`](./integer-admissibility/word-floor-exclusion/word-floor-exclusion-emp-results.md)
- reviewed compact data:
  [`../../data/ia_uniform_large_row_log_floor_20260716.csv`](../../data/ia_uniform_large_row_log_floor_20260716.csv)
- stable-median band table:
  [`../../data/ia_uniform_median_constant_20260716.csv`](../../data/ia_uniform_median_constant_20260716.csv)
- raw word-level records:
  `working_data/average_word_floor/large_row_log_floor_20260716_20260717T002244Z.csv`
- boundary: random fixed-row words, not integer-supplied or cycle-admissible
  words; sample maxima have no envelope interpretation.

## ER5 — Primitive small $3x+q$ fiber census

**Class: exact census.**

The tracked table enumerates all 8,032 primitive word rotations through length
$12$ and records their least absolute offset
$q_0=|D|/\gcd(|D|,\rho)$.  After repetitions are removed, positive-cycle
$q_0=1$ words occur only in the known $3x-1$ cycles at lengths $1$, $3$, and
$11$, and the ordinary $3x+1$ cycle at length $2$.

- result file:
  [`generalized-cycles/3xq-cycle-fiber-map-primitive-small.md`](./generalized-cycles/3xq-cycle-fiber-map-primitive-small.md)
- exact table:
  [`../../data/3xq_cycle_fiber_map_primitive_n_le_12.csv`](../../data/3xq_cycle_fiber_map_primitive_n_le_12.csv)
- boundary: an exact finite generalized-cycle calibration, not an asymptotic
  low-offset theorem.

## ER6 — Integer-cylinder supply program synthesis

**Class: legacy reviewed sample.**

The compact synthesis collates the historical same-cylinder integer-bias,
entry-scale, correction-budget, and supplied-floor panels.  It records strong
finite entry-scale separation and heterogeneous supplied-floor decline, but
its samples and gates differ across panels.  ER2 supersedes its six-row floor
table for quantitative floor-scaling use.

- compact synthesis:
  [`../../data/integer_cylinder_program_summary.json`](../../data/integer_cylinder_program_summary.json)
- provenance ledger:
  [`archive/integer-supply/integer-tree-cylinder-program.md`](./archive/integer-supply/integer-tree-cylinder-program.md)
- boundary: use as a historical program synthesis, not as one homogeneous
  statistical experiment.

## ER7 — Clumped-family basin evaluation on the row catalog

**Class: reviewed finite-catalog evaluation.**

The exact clumped-family floor formula was evaluated on all 101
positive-denominator rows in the tracked continued-fraction and
semiconvergent catalog. Against the current basin threshold
$X_{\mathrm{IA}}=2^{71}$, 96 rows lie inside the basin. Five high-order rows
remain outside, with $\log_2 m$ ranging from `73.2504` to `81.0514`.

- result file:
  [`integer-admissibility/word-floor-exclusion/word-floor-exclusion-emp-results.md`](./integer-admissibility/word-floor-exclusion/word-floor-exclusion-emp-results.md)
- evaluated catalog:
  [`../../data/convergents_log2_3.csv`](../../data/convergents_log2_3.csv)
- boundary: the floor formula is exact, but the classifications use the
  catalog's stored floating-point approximation to
  $\epsilon=n-u\log_2 3$; this is a finite catalog evaluation, not a new
  Diophantine certificate or an all-row basin theorem.

## ER8 — Coprime singleton Knight census through $n=1000$

**Class: exact census.**

Every legal singleton remainder in all 39,826 positive-denominator coprime
AB-strip rows through $n=1000$ was checked by exact modular arithmetic:
11,501,261 phases and zero Knight-polynomial congruence hits.

- result file:
  [`constrained-rho-families-emp-results.md`](./integer-admissibility/constrained-rho-families/constrained-rho-families-emp-results.md)
- reviewed compact row:
  [`singleton_knight_census_summary_20260716.csv`](../../data/singleton_knight_census_summary_20260716.csv)
- raw summary and artifacts:
  `working_data/constrained_rho_families/singleton_knight_census_n1000_20260716_summary.md`
- boundary: bounded regression evidence only; R45 uses the explicit resultant
  onset and CB-R8, not this census.

## Other tracked research assets

The continued-fraction row catalogs in `data/convergents_log2_3*.csv` are
deterministic arithmetic catalogs rather than empirical results.  The tracked
HTML fiber maps and the $mx+q$ PNG raster are presentation artifacts; their
underlying claims are indexed only where a reviewed exact table or result file
exists.
