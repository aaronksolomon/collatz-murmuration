# Empirical Result Index

Date: 2026-07-16  
Status: active index of reviewed computational evidence

This index complements `theory-result-index.md`.  It contains empirical
findings only when their population, method, domain, uncertainty, provenance,
and interpretation boundary are explicit.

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
  [`integer-admissibility/word-floor-distribution/word-floor-distribution-results.md`](./integer-admissibility/word-floor-distribution/word-floor-distribution-results.md)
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
  [`integer-admissibility/word-floor-distribution/`](./integer-admissibility/word-floor-distribution/)
- probe: `tools/probe_random_word_floor_distribution.py`
- result file:
  [`integer-admissibility/word-floor-distribution/word-floor-distribution-results.md`](./integer-admissibility/word-floor-distribution/word-floor-distribution-results.md)
- reviewed data:
  [`../../data/ia_random_word_floor_baseline_20260716.csv`](../../data/ia_random_word_floor_baseline_20260716.csv)
- boundary: uniform fixed-row words only; DKW controls distribution error, not
  the maximum or any cycle-candidate envelope.
