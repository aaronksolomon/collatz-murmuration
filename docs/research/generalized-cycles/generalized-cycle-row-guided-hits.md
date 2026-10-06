# Row-Guided Generalized Cycle Hits

This note promotes the first reviewed row-guided `mx+d` scan out of `tmp/`.
The theorem-level divisor filter and the motivating cyclic quotient picture stay
in `../cycle-bounds/cyclic-matrix-lattice-program.md`; this note records the experiment result
that now looks worth iterating on.

## Question

For an odd multiplier $m$, fixed length $n$, odd count $u$, and primitive
parity necklace $b$, write

```math
D_m(n,u)=|2^n-m^u|
```

and

```math
d_{\min}(b;m)
  =
  \frac{D_m(n,u)}
       {\gcd(D_m(n,u),\rho_m(b))}.
```

The row-guided scanner ranks positive-denominator rows by exact-hit pressure,
then scans primitive necklaces in promising rows for low $d_{\min}$. This is a
better probe than blind long-word sampling when the rare events are driven by a
small or factor-rich row denominator.

This thread should also be read as a generalized-Collatz project in its own
right.  The ordinary $D\mid\rho$ strategy has repeatedly behaved like a
chaotic residue overlay, but generalized `mx+q` scans and rasters still show
regular finite structures.  Those regular islands are worth recording even
when they do not immediately transfer back to ordinary `3x+1`.

Current tool surface:

- `tools/probe_generalized_cycle_rows.py` ranks and scans fixed rows;
- `tools/search_generalized_cycle_hits.py` verifies low-offset hits;
- `tools/classify_generalized_cycles.py` checks fixed `mx+d` cycle classes.
- `tools/render_mxq_signed_log_raster.py` renders signed-log `mx+q` fiber
  rasters and preserves exact point data;
- `tools/probe_low_q_mxq_random.py` runs row-guided exact/random low-offset
  searches for larger `m,n` boxes;
- `tools/probe_latin_affine_ordering.py` probes the two-adic parameter
  ordering behind symbolic affine branch tables.

## First Reviewed Survey

The first cross-multiplier ranking used odd multipliers
$m \in \{3,5,7,\ldots,29\}$ through length $24$ and excluded the trivial
$D=1$ rows.

The standout row is not in the ordinary `3x+d` family:

| $m$ | $(n,u)$ | $D_m$ | primitive necklaces | expected exact hits | observed point |
|---|---|---:|---:|---:|---|
| $5$ | $(7,3)$ | $3$ | $5$ | $1.667$ | all five necklaces close with $d_{\min}\le3$ |
| $3$ | $(8,5)$ | $13$ | $7$ | $0.538$ | all hits have $d_{\min}=13$ |
| $11$ | $(7,2)$ | $7$ | $3$ | $0.429$ | useful small-denominator comparison row |
| $5$ | $(14,6)$ | $759$ | $212$ | $0.283$ | factor-rich scaled row; 24 low-offset hits |
| $19$ | $(17,4)$ | $751$ | $140$ | $0.186$ | large-prime comparison row |

The $m=5$, $(7,3)$ row is exceptional for a concrete reason:

```math
5^3 = 2^7 - 3.
```

It is the only scanned $D=3$ row with more than one primitive necklace. The
single-necklace $u=1$ cases have $\rho_m=1$, so they cannot absorb the
denominator.

## Structured Small Rows

The first structured hit table makes the absorption mechanism visible.

| $m$ | $(n,u)$ | $D_m$ | observed low-offset behavior |
|---|---|---:|---|
| $5$ | $(7,3)$ | $3$ | two necklaces have $3 \mid \rho_m$ and give `5x+1` cycles; the other three have $d_{\min}=3$ |
| $5$ | $(5,2)$ | $7$ | one necklace has $7 \mid \rho_m$ and gives the short positive `5x+1` cycle |
| $5$ | $(14,6)$ | $3\cdot11\cdot23$ | first detailed scan finds 24 low-offset hits, with smallest offsets $11$ and $23$ |
| $5$ | $(21,9)$ | $3^2\cdot13\cdot1231$ | first scan finds fewer proportional hits, with smallest offset $9$ |
| $3$ | $(8,5)$ | $13$ | every scanned necklace is coprime to $D_m$, so the row only closes at offset $13$ |
| $7$ | $(9,3)$ | $13^2$ | every scanned necklace is coprime to $13$, so the row only closes at offset $169$ |

For `5x+1`, the row-guided hits match the fixed-map classifier. The positive
length-$7$ cycles use canonical parity words `0000111` and `0010011`, with
coordinates beginning

```text
(208, 104, 52, 26, 13, 33, 83)
(108, 54, 27, 68, 34, 17, 43)
```

respectively. The short positive length-$5$ cycle uses `00011` and coordinates

```text
(8, 4, 2, 1, 3).
```

These examples separate two effects:

- a row with small $D_m$ can make every closure cheap;
- a row with factor-rich $D_m$ is more interesting when word structure absorbs
  specific denominator factors through $\gcd(D_m,\rho_m)$.

## Baseline And Interpretation

The promoted scratch run also included a blind baseline: `2000` random primitive
words for $m=5$, lengths through $64$, and `d_min <= 201` produced no hits.
That baseline is small, but it agrees with the larger negative random check
already recorded for `m=3` in `../cycle-bounds/cyclic-matrix-lattice-program.md`.

The useful conclusion is procedural rather than theorem-level:

1. rank rows before scanning words;
2. keep prime and factor-rich comparison rows together;
3. measure absorbed denominator factors, not just whether a low-offset cycle
   exists.

## Low-Offset No-Long-Cycle Conjecture

Working conjecture to formalize:

```text
There exists a threshold q* such that, below q*, no primitive generalized
mx+q cycles occur beyond the known length-11 family.
```

This is intentionally not yet stated as a theorem because the exact quantifiers
need to be fixed:

- fixed multiplier or a bounded set of multipliers?
- positive offsets only, or signed `q`?
- primitive necklace length, rooted cycle period, or map period?
- parity-correct positive cycles only, or all-sign cycles?

The conjecture is still useful operationally.  It gives the generalized thread
a concrete target: for a specified `(m range, q range, sign, primitive
convention)`, search for the first cycle longer than `11`, or certify that no
such cycle appears below the current `q*`.

Calibration in the positive `3x+q` convention:

```bash
uv run python tools/search_generalized_cycle_hits.py \
  --multiplier 3 \
  --max-length 24 \
  --max-offset 9 \
  --sign positive \
  --top 20
```

This exact primitive-necklace scan tested `1,465,020` primitive words and found
only the short low-offset hits at lengths `2`, `3`, `4`, and `5`.  No positive
primitive `3x+q` cycles with odd `q < 11` appeared through length `24`.

The strict inequality matters.  The broader scan with `--max-offset 101`
already finds longer positive primitive cycles, including a length-`14` hit at
`q=11` and a length-`16` hit at `q=25`.  Thus, in this convention, any
threshold statement must currently be read as a low-threshold statement
(`q^* <= 11` unless the quantifiers are different).

Saved raster data also gives a useful bounded-parameter calibration.  The file
`working_data/mxq_signed_log_raster/mxq_signed_log_points_n_le_18_m_le_25.csv.gz`
contains exact signed least-offset points for odd multipliers `m <= 25` and
lengths `n <= 18`.  Filtering to positive `q <= 25` and `n > 11` gives `13`
points; all verify as integral, parity-correct, positive cycles under
`cycle_coordinate_vector`:

| $q$ | $m$ | $n$ | $u$ | word |
|---:|---:|---:|---:|---|
| 9 | 13 | 12 | 3 | `000000011001` |
| 11 | 3 | 14 | 8 | `00100111010111` |
| 11 | 5 | 14 | 6 | `00010110100101` |
| 13 | 9 | 16 | 5 | `0000000010101011` |
| 19 | 7 | 18 | 6 | `000000001100011011` |
| 23 | 5 | 13 | 4 | `0000001011001` |
| 23 | 5 | 14 | 6 | `00000011001111` |
| 23 | 5 | 14 | 6 | `00000111010011` |
| 23 | 5 | 14 | 6 | `00001111001001` |
| 23 | 5 | 14 | 6 | `00010010101011` |
| 23 | 5 | 14 | 6 | `00100101001101` |
| 23 | 25 | 14 | 3 | `00000001000101` |
| 25 | 3 | 16 | 8 | `0000110001111101` |

This corrects a purely visual read of the bitmap: the remembered `q=25` point
is length `16` in the positive `3x+q` slice, not length `14`, and it is not the
only low-offset long-cycle point in the saved `m <= 25` data.  For the broader
bounded scan, the smallest positive low-offset point beyond length `11` is
already `q=9` at `m=13`, `n=12`.  Therefore any all-odd-`m <= 25`, positive
offset statement of the form `q < q*` currently has to use `q* <= 9` in this
saved range.

The recent `mx+q` bitmap/raster view of the general $Q_{\text{odd}}$ fiber
space should be attached to this program.  It shows broad residue-chaotic
texture together with regular islands.  The raster is not proof by itself, but
it is a good guide for which parameter regions deserve exact row-guided scans.

## Row-Guided Random Low-Offset Probe

The first faster length-`<100`, multiplier-`<100` probe is
`tools/probe_low_q_mxq_random.py`.  It does not enumerate all words.  Instead,
it ranks fixed rows `(m,n,u)` by a random-residue pressure estimate

```math
\sum_{\substack{q\le Q\\q\mid |2^n-m^u|}} \frac{q}{|2^n-m^u|},
```

then samples primitive fixed-row words and verifies any candidate using
`cycle_coordinate_vector`.  This makes negative runs evidence, not proof:
the row pressure is a baseline for how much random residue mass was actually
sampled.

The first stricter run used:

```bash
uv run python tools/probe_low_q_mxq_random.py \
  --max-multiplier 99 \
  --max-length 99 \
  --min-length 20 \
  --max-offset 25 \
  --rows 500 \
  --samples-per-row 5000 \
  --exact-max-length 0 \
  --progress 100 \
  --top 20
```

It sampled `2,470,266` primitive words in the `20 <= n <= 99` high-pressure
region and found two positive hits:

| $m$ | $q$ | $n$ | $u$ | word | coordinate range |
|---:|---:|---:|---:|---|---|
| 5 | 9 | 21 | 9 | `000101001000110010111` | `89..2872` |
| 5 | 17 | 20 | 8 | `00001001101001110001` | `9..536` |

Thus, in the current positive-offset `m < 100`, sampled `n < 100`, `q <= 25`
box, the working frontier moves to `q^* = 18` and `n = 21`: `q < 18` no
longer excludes cycles beyond length `11`, and the longest found low-offset
cycle has length `21`.

Both rows are small enough to check exactly.  Exhaustive primitive-necklace
verification gives:

| $m$ | $(n,u)$ | $D$ | primitive necklaces checked | min $q$ | mean $\log_2 q$ | positive hits with $q\le25$ |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | $(21,9)$ | 144027 | 13995 | 9 | 16.14 | 1 |
| 5 | $(20,8)$ | 657951 | 6288 | 17 | 17.75 | 1 |

This extends the saved low-offset picture beyond the `n <= 18` raster table.
The immediate signal is that the strongest longer discoveries still live in
small-denominator or factor-friendly `m=5` rows.  The next useful probe is to
separate "many sampled high-pressure rows had no hit" from "the pressure model
underestimates certain structured rows" by accumulating row-level hit rates.

The first row-stat run supports that read.  Among the top `500` pressure-ranked
rows with `20 <= n <= 99`, the two hit rows had sampled minima exactly at
`q=9` and `q=17`; the next-lowest sampled non-hit row had minimum sampled
`q=61`.  The highest-pressure row, `m=31`, `(n,u)=(20,4)`, had no hit in
`4962` sampled primitive words despite the largest pressure score; its sampled
minimum was `q=397` and its average sampled bit size was
`mean(log2 q)=15.08`.  This suggests that pressure alone finds plausible rows,
but the actual low-`q` tail is still row-structured rather than a pure
small-denominator effect.

The Latin-square affine-ordering table is adjacent but not yet a replacement
search engine.  At depth `6`, its lowest `q0` entries are short periodic-looking
prefixes such as `111111`, `101010`, and `100100`.  These mark regular
two-adic parameter islands and are useful diagnostics for row selection or
seeding.  They do not currently give a lifting rule that predicts the length
`20` or `21` hits above.

### Focused `m=5` Follow-Up

Because the first longer low-offset discoveries both landed at `m=5`, a
focused exact/random pass was run:

```bash
uv run python tools/probe_low_q_mxq_random.py \
  --multiplier 5 \
  --max-length 24 \
  --min-length 1 \
  --max-offset 25 \
  --rows 10000 \
  --samples-per-row 0 \
  --exact-max-length 24 \
  --top 80 \
  --row-stats-top 80
```

This enumerated every `m=5`, `n<=24` row whose denominator has an odd divisor
`q<=25`.  It checked `376471` primitive necklaces and found `23` positive
hits.  The long part of the exact catalogue is:

| $m$ | $q$ | $n$ | $u$ | hits in row | word(s) |
|---:|---:|---:|---:|---:|---|
| 5 | 9 | 21 | 9 | 1 | `000101001000110010111` |
| 5 | 17 | 20 | 8 | 1 | `00001001101001110001` |
| 5 | 11 | 14 | 6 | 1 | `00010110100101` |
| 5 | 23 | 14 | 6 | 5 | see saved exact table |
| 5 | 23 | 13 | 4 | 1 | `0000001011001` |

Rows just beyond the two hits are informative negative controls: exact
`m=5`, `(n,u)=(23,9)` has no `q<=25` positive hit, but its minimum exact `q`
is only `41`; exact `(24,10)` has no hit and minimum exact `q=87`.

A farther random pass was then run over `m=5`, `25<=n<=99`, `q<=25`, using
the top `500` pressure-ranked rows and `20000` samples per row.  It sampled
`9990238` primitive words and found no positive hits.  The lowest sampled
minimum was `q=219` in row `(n,u)=(28,8)`, and the top pressure row
`(28,12)` had minimum sampled `q=32009` despite a relatively high row pressure.

Current read: `m=5` is genuinely the best observed multiplier for low positive
offsets in this box, but the long low-`q` points look isolated by row rather
than forming a dense family.  The exact frontier through `n<=24` is length
`21` at `q=9`; the random `n>=25` evidence did not push it outward.

### Intermediate Offsets For `m=5`

The next exact catalogue raised the offset window to `q < 300`:

```bash
uv run python tools/probe_low_q_mxq_random.py \
  --multiplier 5 \
  --max-length 24 \
  --min-length 1 \
  --max-offset 299 \
  --rows 10000 \
  --samples-per-row 0 \
  --exact-max-length 24 \
  --top 120 \
  --row-stats-top 80
```

This again checked `376471` primitive necklaces, now finding `200` positive
hits in `35` rows.  Intermediate offsets push the exact `m=5` frontier through
`n<=24` from length `21` to length `24`.

Long-row summary:

| $(n,u)$ | total hits | offsets |
|---:|---:|---|
| $(24,10)$ | 5 | `q=87` x 3, `q=249` x 2 |
| $(24,9)$ | 1 | `q=131` |
| $(24,8)$ | 1 | `q=267` |
| $(23,9)$ | 2 | `q=41`, `q=123` |
| $(22,9)$ | 3 | `q=251` x 3 |
| $(21,9)$ | 16 | `q=9`, `q=39` x 6, `q=117` x 9 |
| $(20,8)$ | 8 | `q=17`, `q=97` x 2, `q=119`, `q=133` x 2, `q=291` x 2 |
| $(20,7)$ | 1 | `q=271` |

The global length counts for the exact `q<300`, `n<=24` catalogue are:

| length | hits |
|---:|---:|
| 20 | 9 |
| 21 | 16 |
| 22 | 3 |
| 23 | 2 |
| 24 | 7 |

A follow-up random pass over `m=5`, `25<=n<=99`, `q<300` used the top `500`
pressure-ranked rows and `10000` samples per row:

```bash
uv run python tools/probe_low_q_mxq_random.py \
  --multiplier 5 \
  --max-length 99 \
  --min-length 25 \
  --max-offset 299 \
  --rows 500 \
  --samples-per-row 10000 \
  --exact-max-length 0 \
  --progress 100 \
  --top 80 \
  --row-stats-top 60
```

It sampled `4995259` primitive words and found no positive hits.  The lowest
sampled minimum was `q=643` in row `(29,11)`.  Thus, with intermediate offsets,
the current exact frontier is length `24`; the sampled `n>=25` search has not
yet moved it outward.

### Broad `m=5,7`, `q<=999` Random Scan

A broader random pass raised the offset window again and compared `m=5` with
`m=7`:

```bash
uv run python tools/probe_low_q_mxq_random.py \
  --multiplier 5 \
  --multiplier 7 \
  --max-length 100 \
  --min-length 25 \
  --max-offset 999 \
  --rows 1000 \
  --samples-per-row 10000 \
  --exact-max-length 0 \
  --progress 100 \
  --top 120 \
  --row-stats-top 100
```

The report is retained in
`working_data/low_q_mxq_random/m5_m7_n25_100_q999_rows1000_samples10000_seed20260604.md`.
It sampled `9990082` primitive words across the top `1000` pressure-ranked
rows and found one positive hit:

| $m$ | $q$ | $(n,u)$ | word | coordinate range |
|---:|---:|---:|---|---|
| 5 | 563 | $(26,10)$ | `00100101000010000011111100` | `47..57104` |

Exact verification of that row gives:

| $m$ | $(n,u)$ | $D$ | primitive necklaces checked | min $q$ | mean $\log_2 q$ | hits with $q\le999$ |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | $(26,10)$ | 57343239 | 204248 | 563 | 25.05 | 4 |

The four exact row hits all occur at `q=563`:

```text
00001000100010110001101101
00000111111000010010100001
00000001011111010000011001
00000000110101101000100111
```

So the current sampled frontier for the `m in {5,7}`, `q<=999`, `n<=100`
box is length `26` at `m=5`, `q=563`.

For comparison, exact short catalogues through `n<=24`, `q<=999` give:

| $m$ | primitive necklaces checked | positive hits | longest hit rows |
|---:|---:|---:|---|
| 5 | 376471 | 547 | length `24`: `(24,10)` at `q=87,249,971`, `(24,9)` at `q=131`, `(24,8)` at `q=267`, `(24,6)` at `q=737` |
| 7 | 126719 | 133 | length `24`: `(24,8)` at `q=89,219,365,565` |

The lowest sampled non-hit rows in the broad pass are also informative:

| rank | $m$ | $(n,u)$ | min sampled $q$ | mean $\log_2 q$ |
|---:|---:|---:|---:|---:|
| 1 | 5 | $(26,10)$ | 563 | 25.06 |
| 2 | 7 | $(28,8)$ | 1185 | 26.25 |
| 3 | 7 | $(25,7)$ | 1279 | 24.86 |
| 4 | 7 | $(26,6)$ | 2505 | 24.78 |
| 5 | 5 | $(31,10)$ | 2567 | 30.29 |

This reinforces the previous read: `m=5` continues to produce the outer
frontier in the low/intermediate positive-offset searches.  `m=7` has a rich
short exact catalogue and reaches length `24`, but did not produce a sampled
hit beyond length `24` in this run.

### Equalized $q$-Distribution Survey

The next survey kept every sampled `q_abs` value so the low-tail comparison can
be plotted and re-aggregated without rerunning the random search:

```bash
uv run python tools/survey_mxq_q_distributions.py \
  --multiplier 3 --multiplier 5 --multiplier 7 \
  --max-length 100 \
  --min-length 25 \
  --pressure-offset 999 \
  --rows-per-multiplier 200 \
  --samples-per-row 10000 \
  --thresholds 25,299,999 \
  --q-values-csv working_data/low_q_mxq_random/q_distribution_m3_m5_m7_n25_100_q999_rows200_samples10000_seed20260605.csv.gz \
  --top-rows 20
```

The retained raw table has `5991524` sampled primitive-word rows with exact
`q_abs` and `log2_q` columns.  The summary report is
`working_data/low_q_mxq_random/q_distribution_m3_m5_m7_n25_100_q999_rows200_samples10000_seed20260605.md`,
and the plotting notebook is
`notebooks/nb cycles/q_distribution_m3_m5_m7.ipynb`.

Aggregate sampled distribution over the top `200` pressure-ranked rows for each
multiplier:

| $m$ | rows | sampled words | min $q$ | mean $\log_2 q$ | p01 | p05 | p10 | p25 | p50 | p75 | p90 | p95 | p99 | $q\le25$ | $q\le299$ | $q\le999$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 200 | 1997615 | 355 | 30.41 | 22.19 | 24.84 | 25.00 | 27.00 | 30.00 | 33.00 | 36.00 | 37.00 | 40.00 | 0 | 0 | 4 |
| 5 | 200 | 1997110 | 2767 | 32.64 | 22.60 | 24.91 | 25.96 | 28.12 | 32.00 | 37.00 | 40.00 | 41.00 | 43.00 | 0 | 0 | 0 |
| 7 | 200 | 1996799 | 1279 | 33.92 | 23.09 | 25.00 | 26.18 | 29.00 | 34.00 | 38.00 | 42.00 | 44.00 | 45.08 | 0 | 0 | 0 |

In this equalized run, `m=3` has the lower aggregate sampled tail and the only
sampled `q<=999` values.  The previously found `m=5`, `(n,u,q)=(26,10,563)`
hit is not reproduced by this particular seed and `10000`-sample row budget,
even though `(26,10)` is among the selected `m=5` rows.  That is useful
calibration: the `m=5` advantage seen in exact short catalogues and frontier
hits is not a broad shift of all high-pressure rows toward smaller offsets.  It
looks more like rare row-specific buckets, so exact verification of promising
rows remains more informative than aggregate pressure alone.

## Factor-Absorption Profile: $m=5$, $(14,6)$

The first reproducible profiler for the factor-rich scaled row is:

```bash
uv run python tools/profile_generalized_factor_absorption.py \
  --multiplier 5 \
  --row 14,6 \
  --top 16
```

The retained working report is
`tmp/generalized_factor_absorption_m5_14_6_20260524.md`.

For this row,

```math
D_5(14,6)=2^{14}-5^6=759=3\cdot 11\cdot 23.
```

Across the `212` primitive necklaces, rooted prime-factor absorption is close
to the uniform residue baseline:

| factor | hits $\rho_5=0$ mod factor | rate | random rate |
|---:|---:|---:|---:|
| $3$ | 70 | 0.330 | 0.333 |
| $11$ | 16 | 0.075 | 0.091 |
| $23$ | 8 | 0.038 | 0.043 |

The missing-offset buckets are more structured:

| $d_{\min}$ | count | verified positive hits | absorbed factor |
|---:|---:|---:|---|
| 11 | 1 | 1 | $3\cdot23$ |
| 23 | 5 | 5 | $3\cdot11$ |
| 33 | 7 | 7 | $23$ |
| 69 | 11 | 11 | $11$ |
| 253 | 64 | 0 | $3$ |
| 759 | 124 | 0 | none |

The useful read is mixed.  Factor absorption itself looks mostly random at the
prime level, so there is no immediate sign of a special block law selecting
$\rho_5\equiv0$ modulo `11` or `23`.  But once enough denominator is absorbed
to put $d_{\min}\le101$, every word in those low-offset buckets realizes as a
positive parity-correct `5x+d` cycle in this row.  The row therefore remains a
good generalized comparison object, while also warning that factor-rich
closures may be denominator arithmetic before they are visible block structure.

## One-Swap Neighborhood Check

The next local-stability probe is:

```bash
uv run python tools/profile_generalized_factor_neighborhoods.py \
  --multiplier 5 \
  --row 14,6 \
  --max-offset 101
```

The retained working report is
`tmp/generalized_factor_neighborhoods_m5_14_6_20260524.md`.

It compares the `24` low-offset words against their fixed-row one-swap
neighborhood.  The result is sharp:

| set | count | $d_{\min}\le101$ | verified positive hits | $d_{\min}$ buckets |
|---|---:|---:|---:|---|
| full row | 212 | 24 | 24 | 11, 23, 33, 69, 253, 759 |
| low-offset focus | 24 | 24 | 24 | 11, 23, 33, 69 |
| one-swap neighborhood outside focus | 188 | 0 | 0 | 253, 759 |

The low-offset set is internally connected under some one-swap moves
(`50` undirected focus-focus edges), but every one-swap edge leaving it loses
the `11` and `23` absorption and falls to the high missing-offset complement.
For this row, low-offset closure is therefore not a broad local basin.  It is a
thin arithmetic subgraph inside the fixed-weight necklace graph.

This is a more interesting negative result than the prime-level baseline.  It
says there may be structure in how the absorbing words sit together, but the
structure is not a smooth neighborhood phenomenon that simple local mutation
will exploit.

## Next Questions

- On the $m=5$, $(14,6)$ row, do the $d_{\min}=11$ and $d_{\min}=23$ words
  differ from same-row controls under a finer run-pair or necklace-neighborhood
  statistic than the first block summaries?
- Across top-ranked rows, does the empirical distribution of
  $\gcd(D_m,\rho_m)$ track a random residue baseline once denominator
  factorization is fixed?
- Do balanced words have unusually large absorbed factors, or are the
  low-offset hits mostly driven by other parity-word structures?
- Which rows recur along scaled near-collision families such as the
  $m=5$, $(7k,3k)$ family after primitive-necklace filtering?

The next durable artifact should be a reproducible comparison table for these
questions, not another isolated hit list.
