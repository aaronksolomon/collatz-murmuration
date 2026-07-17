# Word-Floor Distribution — Empirical Results

Date: 2026-07-16  
Status: active standalone empirical-results file

## E0 — Historical supplied-window quantile signal

**Status: reviewed legacy sample; data-supported, not population-complete.**

Six saved integer-trajectory-window panels show a stable row-scaled median
floor ratio.  In the four panels with positive return quality and substantial
matched counts through row $(317,200)$,

```math
n\,r_{0.50}\in[19.60,23.80].
```

Across all six reviewed panels, including the two high-400 panels with weak
return quality,

```math
n\,r_{0.50}\in[19.60,23.80],
\qquad
n\,r_{0.90}\in[28.65,40.73].
```

The compact reviewed table is
[`../../../../data/ia_supplied_floor_quantiles_20260613.csv`](../../../../data/ia_supplied_floor_quantiles_20260613.csv).
The source CSVs remain under `working_data/adversarial_trace/`.

### Interpretation boundary

The panels use heterogeneous search budgets and filters.  Their quantiles are
evidence for a $C/n$ bulk scale within the matched supplied-window cohorts.
They do not establish:

- a uniform fixed-row random-word law;
- a theorem for all integer-supplied words;
- an upper envelope for cycle candidates;
- exponential decay of the sample maximum.

The observed maxima increased materially when the row-233 and row-317 search
budgets were enlarged.  Maxima are therefore retained as budget-sensitive
tail diagnostics, not fitted as a canonical envelope.

## E1 — Uniform fixed-row baseline

**Status: reviewed reproducible sample.**

The first clean baseline sampled 10,000 independent uniform fixed-weight words
on each of seven positive-denominator near-critical rows from $n=65$ through
$1024$. It recorded every word, floor ratio, $Q_2$ bridge mass, root
multiplicity, and a 99% DKW CDF-error band of `0.0162763` per row.

The row-scaled quantiles were

```math
n r_{0.50}\in[18.30,25.43],
\qquad
n r_{0.90}\in[27.25,46.27].
```

The constants drift upward, so the result supports an order-$1/n$ finite-panel
description rather than a fitted asymptotic constant.

More strongly, $Q_2(L)$ nearly determines the observed floor:

```math
\operatorname{corr}(r,Q_2)\in[0.99922,0.99970],
\qquad
\operatorname{median}\frac{u r}{Q_2}\in[0.98314,0.99547].
```

Thus $r(w)\approx Q_2(L)/u$ on the complete sampled panel. This gives the
parallel program a concrete structural statistic to prove against.

- completed session: `ia_random_floor_20260716`
- launch script:
  `working_data/run_random_word_floor_baseline_20260716.zsh`
- records:
  `working_data/average_word_floor/random_word_floor_records_20260716.csv`
- summary:
  `working_data/average_word_floor/random_word_floor_summary_20260716.csv`
- logs:
  `working_data/average_word_floor/random_word_floor_20260716.stdout.log` and
  `.stderr.log`
- reviewed run summary:
  `working_data/average_word_floor/random_word_floor_20260716_summary.md`
- promoted compact data:
  [`../../../../data/ia_random_word_floor_baseline_20260716.csv`](../../../../data/ia_random_word_floor_baseline_20260716.csv)

The result concerns uniform fixed-row words, not integer-supplied or
cycle-admissible words. The sample maximum has no DKW envelope interpretation.
