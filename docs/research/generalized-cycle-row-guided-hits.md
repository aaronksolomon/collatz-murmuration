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

## Next Questions

- On the $m=5$, $(14,6)$ row, do the $d_{\min}=11$ and $d_{\min}=23$ hits
  cluster by run structure, AB-like block summaries, or residue class of
  $\rho_m$?
- Across top-ranked rows, does the empirical distribution of
  $\gcd(D_m,\rho_m)$ track a random residue baseline once denominator
  factorization is fixed?
- Do balanced words have unusually large absorbed factors, or are the
  low-offset hits mostly driven by other parity-word structures?
- Which rows recur along scaled near-collision families such as the
  $m=5$, $(7k,3k)$ family after primitive-necklace filtering?

The next durable artifact should be a reproducible comparison table for these
questions, not another isolated hit list.
