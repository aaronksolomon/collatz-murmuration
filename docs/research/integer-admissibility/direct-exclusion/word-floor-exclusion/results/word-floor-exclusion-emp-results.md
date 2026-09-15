# Word-Floor Exclusion — Empirical Results

Date: 2026-07-16  
Status: active promoted empirical-results file

This file contains only empirical findings judged durable enough to shape the
word-floor exclusion program over the long term. Routine probes and
direction-finding runs remain in `working_data/` and the active
[work ledger](../work/word-floor-exclusion-work.md). Proved deterministic statements
are kept separately in the
[theory results](word-floor-exclusion-results.md).

For a positive-denominator row $(n,u)$, write

```math
r(w)=\frac{m(w)}{m_A(n,u)},
\qquad
Q_2(L)=\sum_p2^{-L_p}.
```

## E0 — Historical supplied-window quantile signal

**Status: reviewed legacy sample; data-supported, not population-complete.**

**Finite domain and method.**  The promoted table contains six heterogeneous
integer-trajectory-window cohorts on rows $(65,41)$, $(149,94)$, $(233,147)$,
$(317,200)$, $(400,251)$, and $(402,253)$.  Their scanned, eligible, and
matched counts, return-quality class, and source filename are retained in the
tracked table.  `tools/run_adversarial_trace_grid.py` generates exact integer
accelerated trajectories, extracts windows with the declared row counts and
run-specific return gates, and evaluates the AB-normalized floor through
floating-point reciprocal-prefix weights.  Quantiles are nearest-rank
statistics within each matched cohort.

**Artifacts and reproduction.**

- reviewed table:
  [`../../../../data/ia_supplied_floor_quantiles_20260613.csv`](../../../../../../data/ia_supplied_floor_quantiles_20260613.csv);
- raw cohort CSVs: `working_data/adversarial_trace/`, using the `source_file`
  column of the reviewed table;
- exact high-budget commands for rows 233, 317, 400, and 402:
  `docs/research/archive/integer-supply/supplied-floor-bound-scenarios.md`;
- generating tool: `tools/run_adversarial_trace_grid.py`.

Because the six legacy panels used different scans and gates, there is no
single statistically homogeneous rerun command.  Reproduction means rerunning
the saved per-panel command with its recorded seed and comparing its streamed
CSV with the named source artifact.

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

**Sampled domain and arithmetic model.**  The domain is seven declared
positive-denominator rows, with 10,000 independent uniform fixed-weight words
per row and master seed `2026071601`.  Python's seeded `random.sample` selects
the one-bit positions exactly uniformly without replacement.  Floors are
evaluated by floating-point reciprocal-prefix weights and normalized by the
same-row AB word; canonical bridge heights are integral and $Q_2$ is summed
in binary floating point.  The displayed DKW band is distribution-free and
applies separately to each row's empirical CDF.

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
  [`../../../../data/ia_random_word_floor_baseline_20260716.csv`](../../../../../../data/ia_random_word_floor_baseline_20260716.csv)

The exact reproduction command is preserved in
`working_data/run_random_word_floor_baseline_20260716.zsh`; it invokes
`tools/probe_random_word_floor_distribution.py` with the seven lengths,
10,000 samples, seed `2026071601`, and the recorded streaming output paths.

The result concerns uniform fixed-row words, not integer-supplied or
cycle-admissible words. The sample maximum has no DKW envelope interpretation.

## E2 — Uniform large-row log-floor extension

**Status: reviewed reproducible sample.**

**Sampled domain and arithmetic model.**  The three cohorts contain 4,000,
800, and 200 independent uniform fixed-weight words at the displayed rows,
all from NumPy generator seed `2026071601`.  The sampler chooses one-bit
positions uniformly without replacement.  `collatz.rho_int` composes packed
byte summaries and scans the cyclic floor recurrence in log coordinates; the
saved closure error audits the floating-point recurrence.  The $n=10^4$
replay against an exact 10,024-bit numerator is the independent arithmetic
cross-check.

A fixed-width integer-word engine extended the same AB-normalized cyclic-floor
statistic to near-critical rows $n=10^4,10^5,10^6$.  Sample budgets were
4,000, 800, and 200 independent uniform fixed-weight words.  The observed
row-scaled bulk was

| $n$ | samples | $nr_{0.10}$ | $nr_{0.50}$ | $nr_{0.90}$ | 99% DKW |
|---:|---:|---:|---:|---:|---:|
| $10^4$ | 4,000 | 13.38 | 25.55 | 48.36 | 0.0257 |
| $10^5$ | 800 | 11.52 | 23.42 | 49.15 | 0.0575 |
| $10^6$ | 200 | 12.60 | 22.91 | 43.61 | 0.1151 |

This is strong empirical confirmation that the *bulk* floor ratio remains on
the $C/n$ scale through $n=10^6$.  It is not evidence for a uniform ceiling:
the sample maxima are budget-dependent, and the million-row CDF band is too
wide for precise tail comparison.

The engine computes $\log_2\rho$ by balanced byte-summary composition and then
scans the exact cyclic-coordinate recurrence in log space.  Maximum full-word
closure error was $1.49\times10^{-8}$ at $n=10^6$.  A replayed $n=10^4$ word
also matched an exact 10,024-bit numerator recurrence to
$2.94\times10^{-13}$ in the reported log floor.

On the local validation machine, one random million-bit row took 0.17 seconds
for $\log_2\rho$, 0.26 seconds for the full 1,000,343-bit exact numerator, and
0.31 seconds for $\rho\bmod D$.  These are performance calibrations, not
portable guarantees; they show that large integers are no longer the limiting
factor for modest-sample panels at this scale.

### Stable-constant assessment

The data support a statistic-specific stable constant, not one universal
constant for all words. For the median, the four rows
$n=1024,10^4,10^5,10^6$ have a common simultaneous 99% Bonferroni–DKW
compatibility interval

```math
C_{0.50}\in[24.87,25.21].
```

The constituent simultaneous bands are

| $n$ | simultaneous 99% median-constant band |
|---:|---:|
| $1024$ | $[24.87,26.00]$ |
| $10^4$ | $[24.61,26.48]$ |
| $10^5$ | $[21.22,25.21]$ |
| $10^6$ | $[20.21,27.64]$ |

For four rows, each band uses
$\epsilon_n=\sqrt{\log(800)/(2N_n)}$, giving family-wise coverage at least
99% by DKW plus Bonferroni. The displayed common interval is their
intersection.

The reviewed band table is
[`../../../../data/ia_uniform_median_constant_20260716.csv`](../../../../../../data/ia_uniform_median_constant_20260716.csv).

Thus $C_{0.50}\approx25$ is a plausible stable value in
$r_{0.50}(n)\sim C_{0.50}/n$. The large-row sample means of $nr$ are $28.71$,
$27.12$, and $26.33$, consistent with a separate mean constant around
$27$–$29$. The $90$th-percentile values support another separate constant on
the rough scale $45$–$50$, but the $n=10^6$ sample is too small to estimate
that tail constant precisely.

This compatibility calculation is evidence for a stable bulk law; it neither
proves convergence nor supplies a deterministic ceiling. In particular, it
does not control the adversarial near-AB classes that the constrained-$\rho$
program retains.

- compact data:
  [`../../../../data/ia_uniform_large_row_log_floor_20260716.csv`](../../../../../../data/ia_uniform_large_row_log_floor_20260716.csv)
- raw records:
  `working_data/average_word_floor/large_row_log_floor_20260716_20260717T002244Z.csv`
- run summary:
  `working_data/average_word_floor/large_row_log_floor_20260716_20260717T002244Z_summary.md`
- probe: `tools/probe_large_row_log_floor.py`
- reusable engine: `collatz/rho_int.py`

The panel is reproduced by

```bash
uv run python tools/probe_large_row_log_floor.py \
  --row 10000:4000 \
  --row 100000:800 \
  --row 1000000:200 \
  --seed 2026071601 \
  --heartbeat-seconds 3 \
  --output-prefix working_data/average_word_floor/large_row_log_floor_20260716
```

### Interpretation boundary

The finding concerns independently sampled uniform fixed-row words.  It does
not describe integer-supplied or cycle-admissible populations, and neither
DKW nor the sample maximum gives a worst-case word ceiling.

## E3 — Clumped-family basin evaluation on the row catalog

**Status: reviewed finite-catalog evaluation.**

**Finite domain and method.**  The domain is all 101 rows marked `D_positive`
in the tracked continued-fraction and semiconvergent catalog
[`../../../../data/convergents_log2_3.csv`](../../../../../../data/convergents_log2_3.csv).
For the exact WFE-W7 clumped floor, the evaluation uses

```math
\log_2m(1^u0^z)
=-\varepsilon+\log_2\!\left(1-(2/3)^u\right)
-\log_2\!\left(1-2^{-\varepsilon}\right),
\qquad
\varepsilon=n-u\log_2 3,
```

with the catalog's saved floating-point $\varepsilon$ and `expm1` for the final
near-zero logarithm.  Against $X_{\mathrm{IA}}=2^{71}$, 96 rows put the
clumped family inside the basin.  The five rows outside are:

| Type | $k$ | $j$ | $n$ | $u$ | $\log_2m$ |
|---|---:|---:|---:|---:|---:|
| convergent | 43 | 0 | 325919355854421968365 | 205632218873398596256 | 73.2504 |
| semiconvergent | 44 | 1 | 12587715785705330118969 | 7941964418702608664581 | 73.6633 |
| semiconvergent | 44 | 2 | 24849512215556238269573 | 15678296618531818732906 | 74.2440 |
| semiconvergent | 44 | 3 | 37111308645407146420177 | 23414628818361028801231 | 75.2311 |
| convergent | 45 | 0 | 49373105075258054570781 | 31150961018190238869556 | 81.0514 |

**Reproduction.**  The calculation is reproduced directly from the tracked
catalog by:

```bash
uv run python - <<'PY'
import csv
import math

with open("data/convergents_log2_3.csv") as handle:
    for row in csv.DictReader(handle):
        if row["D_positive"] != "True":
            continue
        epsilon = float(row["epsilon"])
        odd_steps = int(row["u"])
        numerator_correction = (
            math.log2(1 - (2 / 3) ** odd_steps) if odd_steps < 1000 else 0.0
        )
        denominator_correction = math.log2(
            -math.expm1(-epsilon * math.log(2))
        )
        log_floor = -epsilon + numerator_correction - denominator_correction
        if log_floor >= 71:
            print(row["row_type"], row["k"], row["j"], row["n"], row["u"], log_floor)
PY
```

### Interpretation boundary

The symbolic WFE-W7 predicate is exact, but these 101 classifications use the
catalog's stored floating-point approximation to $\varepsilon$ and are not a new
Diophantine certificate.  The result establishes that even the absolute
fixed-row minimum is not discharged uniformly by the present finite basin on
the reviewed row catalog.

## E4 — Two-Knight-interval Mahler screen and the floor-only boundary

**Status: reviewed finite numerical census plus reproducible samples.**

**Finite domain and method.** For the legal coprime CRF-R51 class

```math
L_t=\mathbf1_J(r_t),
\qquad
J=[c_1,d_1)\sqcup[c_2,B),
```

the exact structural compression is

```math
Q_J(X)=X^B-X^{B-c_1}+X^{B-d_1}-X^{B-c_2}+1.
```

The screen exhausts all `4,845` endpoint triples through $B=20$ and samples
`1,000` distinct uniformly selected triples without replacement at each of
$B=64,128,256$, using seed `20260717`. It evaluates log Mahler measure by a
shifted `4,096`-point unit-circle quadrature, refines the leading candidates
at `8,192` and `16,384` points, and uses independent numerical root products
through degree `128` where conditioned well enough for the declared witness
checks. All computations use IEEE-754 binary64; no interval-arithmetic
certificate is claimed.

The two diagnostic cap-edge targets are

```math
\mathcal M(Q_J)<1.577671605
```

for making CRF-R54's coarse bound sub-$2^n$, and

```math
\mathcal M(Q_J)<1.494985962
```

for fitting the proved CRF-R44 $0.951n$ envelope asymptotically. Both fail already
for

```math
Q_J(X)=X^6-X^5+X^4-X^2+1,
\qquad
\mathcal M(Q_J)=1.65377127020514\ldots .
```

The failure is not confined to finitely many degrees. The endpoint tuple
$(B,c_1,d_1,c_2)=(16,6,10,11)$ gives

```math
Q(X)=X^{16}-X^{10}+X^6-X^5+1,
\qquad
\mathcal M(Q)=1.90179579265795\ldots .
```

For every integer $s\ge1$, $Q(X^s)$ is again a two-interval CRF-R51 polynomial,
with endpoints $(6s,10s,11s)$ and the same Mahler measure. Numerically, the
uniform target therefore fails along an arbitrarily large legal polynomial
family, not merely on the finite census front.

The sampled large-degree panels reinforce that this is broad rather than a
rare small-degree anomaly:

| $B$ | samples | $M\ge1.494985962$ | $M\ge1.577671605$ |
|---:|---:|---:|---:|
| 64 | 1,000 | 997 | 985 |
| 128 | 1,000 | 999 | 998 |
| 256 | 1,000 | 1,000 | 1,000 |

**Artifacts and reproduction.**

- reviewed compact table:
  [`../../../../data/ia_two_interval_mahler_screen_20260717.csv`](../../../../../../data/ia_two_interval_mahler_screen_20260717.csv);
- full result summary:
  `working_data/word_floor_exclusion/two_interval_mahler_20260717_summary.md`;
- streamed candidates, refinements, metadata, and logs:
  `working_data/word_floor_exclusion/two_interval_mahler_calibration_v2_20260717_*`;
- launch script:
  `working_data/run_two_interval_mahler_calibration_v2_20260717.zsh`;
- probe and focused tests:
  `tools/probe_two_interval_mahler.py` and
  `tests/test_probe_two_interval_mahler.py`.

### Program-level interpretation

Together, E0--E3, WFE-W7, and this screen support a durable narrowing:
**AB-normalized floor loss is not the terminal obstruction in integer
admissibility.** The random and supplied bulk exhibit a $C/n$ relative-floor
scale, but WFE-W7 proves that even the exact fixed-row minimum cannot gain the
extra critical-row factor needed for uniform finite-basin entry. The present
screen further shows that the first uniform Mahler-size continuation beyond
one Knight interval also fails.

Repository-wide ER1 supplies the complementary residue statement. Under its
random-residue null model, zero has the same approximate occupancy probability
as any other residue,

```math
1-\exp\!\left(-\frac{\binom{n}{u}}D\right).
```

Thus the tested $\rho\bmod D$ distributions reveal no special modular
fingerprint separating zero from other residues and no scale-dependent row
discriminator. This does **not** say divisibility is probabilistically easy:
when $\binom{n}{u}/D$ is small, the same formula predicts zero occupancy with
high probability. It says that generic equidistribution does not prove the
required exact nonattainment or identify the arithmetic mechanism behind it.
It also gives no tractable conditional population: conditioning on
$D\mid\rho$ is precisely the zero-fiber problem. Divisibility becomes an
effective proof coordinate only after another mechanism compresses the fiber,
for example a sparse resultant, geometric cofactor, integer-cylinder
restriction, or deterministic return structure.

This return formulation also explains why structurally remote words cannot be
discarded merely because they look unlike AB. Every finite parity word is
realized by an integer cylinder modulo $2^n$, hence by infinitely many finite
integer trajectories. What is special about a cycle is exact return within
that cylinder. A far-from-AB exclusion therefore needs a quantitative
return-loss theorem, not a local word-realizability argument.

The surviving cycle-facing question is exact integer return. Near-AB words may
retain high Archimedean return potential and therefore require a structured
modular, divisibility, resultant, or cylinder incompatibility that goes beyond
the null residue law. Words far from AB may instead be excluded by a proved
return-loss mechanism. This is a research classification, not a proved
exhaustive dichotomy: primitivity, positivity, root competition, and other
structural conditions may participate, but none currently restores floor-only
exclusion in the terminal critical rows.

### Interpretation boundary

The screen does not show that a displayed polynomial is cycle-admissible, that
its row-specific resultant is divisible by $D$, or that every arithmetic
obstruction for two Knight intervals fails. It closes the coarse **uniform
Mahler-measure** continuation of CRF-R54. A row-specific complementary/reversal
resultant or a different modular mechanism remains possible.

## Source map

- Theory results:
  [`word-floor-exclusion-results.md`](word-floor-exclusion-results.md)
- Active work ledger:
  [`word-floor-exclusion-work.md`](../work/word-floor-exclusion-work.md)
- Repository-wide empirical index:
  [`../../empirical-result-index.md`](../../../../empirical-result-index.md)
