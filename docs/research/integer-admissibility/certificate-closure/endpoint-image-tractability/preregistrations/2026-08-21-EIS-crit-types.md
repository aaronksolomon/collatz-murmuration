# EIS Critical-Type List Probe

Date: 2026-08-21

Status: completed normally; neither falsification trigger fired

## Structural Question

On a small exact panel satisfying the hypotheses of `EIS-R22b` and
`EIS-R23a`, determine the target-zero list size
$H_D^{\mathrm{crit}}(\vartheta)$ of every first-critical type.  The primary
falsification target is the proposed strong bound

```math
H_D^{\mathrm{crit}}(\vartheta)\le 2.
```

## Exact Definitions

For a positive coprime row $(n,u)$ put

```math
z:=n-u,
\qquad
D:=2^n-3^u,
\qquad
h:=\left\lceil n+u-\log_2D\right\rceil.
```

Because $D$ is odd and $D>1$, the implementation evaluates the threshold
without floating point as

```math
h=n+u-\lfloor\log_2D\rfloor
=n+u-(\operatorname{bitlen}(D)-1).
```

For every $w\in\{0,1\}_{n,u}$, scan from the left to its first prefix of
length $k$ and weight $A$ satisfying $k+A\ge h$.  Record

```math
\operatorname{ctype}_D(w)=(\sigma,k),
\qquad
\sigma=k+A.
```

Compute the canonical numerator

```math
\rho(w)=\sum_{j=1}^u 2^{i_j}3^{u-j},
\qquad
0\le i_1<\cdots<i_u<n,
```

and count the word in $H_D^{\mathrm{crit}}(\sigma,k)$ exactly when
$D\mid\rho(w)$.  Zero words are additionally grouped by their lexicographically
least cyclic rotation.

## Pinned Panel

Enumerate every rooted word in the following seven rows:

| $n$ | $u$ | $z$ | $D$ | $\binom nu$ | $h$ |
|---:|---:|---:|---:|---:|---:|
| 17 | 10 | 7 | 72,023 | 19,448 | 11 |
| 18 | 11 | 7 | 84,997 | 31,824 | 13 |
| 19 | 11 | 8 | 347,141 | 75,582 | 12 |
| 21 | 13 | 8 | 502,829 | 203,490 | 16 |
| 22 | 13 | 9 | 2,599,981 | 497,420 | 14 |
| 23 | 13 | 10 | 6,794,285 | 1,144,066 | 14 |
| 23 | 14 | 9 | 3,605,639 | 817,190 | 16 |

The domain contains exactly $2{,}789{,}020$ rooted words.  It is the complete
set of rows through $n=23$ satisfying, by exact integer comparisons,

```math
D>0,
\quad
\gcd(n,u)=1,
\quad
D>2^{z+2},
\quad
u-z>2,
\quad
D^2>2^{2n-z+2}.
```

The last three comparisons are respectively equivalent to the two
`EIS-R22b.1` inequalities and $z>2d_2(D)+2$.

## Correctness Gates And Triggers

For every row require:

1. exactly $\binom nu$ words are processed;
2. every type has $\sigma\in\{h,h+1\}$ and the total number of types is at
   most $z+1$;
3. the type-language counts sum to $\binom nu$ and the type zero counts sum
   to the row zero count; and
4. no two zero words have the same first-critical prefix cylinder, as required
   by `EIS-R22a`.

The primary trigger fires if any
$H_D^{\mathrm{crit}}(\vartheta)\ge3$, refuting the raw list-two conjecture.
Also record whether such a triple lies in one cyclic-rotation class.  A
same-necklace triple is an exact zero necklace on that row; triples spanning
only distinct necklaces do not by themselves refute the necklace-refined
criterion.

## Streaming, Stop, And Outputs

Output prefix:
`working_data/endpoint-image-tractability/EIS-crit-01`.

The probe refuses to overwrite outputs and streams:

- `EIS-crit-01-zero.csv` for every zero word;
- `EIS-crit-01-events.jsonl` and
  `EIS-crit-01-checkpoint.json` at least every 10,000 words and every few
  seconds;
- `EIS-crit-01-types.csv` and `EIS-crit-01-rows.csv` after each completed row;
  and
- `EIS-crit-01-summary.md` on completion or handled interruption.

A stopped run retains the current row counter, all completed-row statistics,
all zero witnesses, and the current type counters.

- session: `eis_crit_01`;
- wrapper: `tools/run_eis_critical_types.zsh`;
- log: `working_data/endpoint-image-tractability/EIS-crit-01.log`;
- launch command:
  `screen -dmS eis_crit_01 /bin/zsh tools/run_eis_critical_types.zsh`.

## Scope Boundary

The census is exhaustive only on the displayed finite panel.  Failure to fire
a trigger proves no uniform or asymptotic list bound and is not promoted as a
theoretical or empirical result.  The computation makes no choice among
subsequent proof routes.

## Completion Record

The detached session completed normally on 2026-08-21.  The factual return is
[`2026-08-21-EIS-crit-types.md`](../compute-returns/2026-08-21-EIS-crit-types.md),
and the operational manifest is
`working_data/endpoint-image-tractability/EIS-crit-01-summary.md`.
