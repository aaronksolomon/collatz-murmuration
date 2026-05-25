# Row-Guided Generalized Cycle Hits

This note promotes the first reviewed row-guided `mx+d` scan out of `tmp/`.
The theorem-level divisor filter and the motivating cyclic quotient picture stay
in `cyclic-matrix-lattice-program.md`; this note records the experiment result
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

Current tool surface:

- `tools/probe_generalized_cycle_rows.py` ranks and scans fixed rows;
- `tools/search_generalized_cycle_hits.py` verifies low-offset hits;
- `tools/classify_generalized_cycles.py` checks fixed `mx+d` cycle classes.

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
already recorded for `m=3` in `cyclic-matrix-lattice-program.md`.

The useful conclusion is procedural rather than theorem-level:

1. rank rows before scanning words;
2. keep prime and factor-rich comparison rows together;
3. measure absorbed denominator factors, not just whether a low-offset cycle
   exists.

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
