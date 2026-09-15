# EIS Full-$D$ Small Balls 01

Date: 2026-08-24

Status: completed RT-1 discovery probe; trigger not met; held-out panel unrun

Outcome:
[`compute return`](../compute-returns/2026-08-24-EIS-smallball-01.md) and
`working_data/endpoint-image-tractability/EIS-smallball-01-summary.md`

Governing compute direction:
[`IA12-CDIR-03`](../../compute-directions/IA12-CDIR-03.md), RT-1

Predecessor calibration:
[`EIS Row Transition 01`](../compute-returns/2026-08-24-EIS-rowtrans-01.md)

## Structural Question

At resolvable full-$D$ scales on a declared positive continued-fraction row
genealogy, is the distinguished residue $0$ detectably different from
translated labels for exact-uniform canonical legal profiles or for their
complete rooted rotation orbits?

The probe tests target selectivity, not raw zero absence. It separately
retains canonical observations, rooted hit counts, and the profile-level
event that at least one root hits a ball.

## Fixed Row Genealogy

The discovery panel is

```math
\mathcal R_{\rm disc}
=\{(65,41),(149,94),(233,147),(317,200),(401,253),(485,306)\}.
\tag{EIS-SB.1}
```

These are respectively the positive convergent $k=5$, positive
semiconvergents $(k,j)=(6,1),(6,2),(6,3),(6,4)$, and positive convergent
$k=7$ in `data/convergents_log2_3.csv`. The held-out panel is

```math
\mathcal R_{\rm hold}=\{(1539,971),(2593,1636)\},
\tag{EIS-SB.2}
```

the first two positive $k=8$ semiconvergents. For every row, recompute and
verify

```math
n=u+z,quad 0<z<u,quad \gcd(n,u)=1,quad
D=2^n-3^u>1,quad N_{u,z}=\frac1n\binom nu.
\tag{EIS-SB.3}
```

The held-out rows are processed only if the discovery trigger below fires.
Otherwise the declared normal termination is
`discovery_target_indistinguishable` after the six discovery rows.

## Exact-Uniform Profiles And Actual Numerator Coordinate

Draw exactly $4000$ independent profiles per processed row with seed
`20260824`. Each draw is a uniform weak composition of $z$ into $u$ labeled
parts followed by its unique coprime maximum-walk root. This is exact uniform
sampling on the $N_{u,z}$ legal profiles.

For each bridge $L$, reconstruct the canonical parity word
$w(L)=\prod_{j=0}^{u-1}10^{g_j}$ and evaluate the actual numerator residue

```math
r_0=\rho(w(L))\bmod D.
\tag{EIS-SB.4}
```

Do not substitute the flat endpoint $E_D$: it has the same zero fiber but a
unit coordinate change need not preserve circular small balls. If the first
$j$ bits contain $k_j$ ones, generate all rooted residues by the exact rule

```math
r_j\equiv3^{k_j}2^{-j}r_0\pmod D,
\qquad 0\le j<n.
\tag{EIS-SB.5}
```

Direct exact numerator evaluation and explicit rotations must reproduce
(EIS-SB.4)--(EIS-SB.5) on the complete test rows $(5,3)$ and $(8,5)$ before
launch.

## Labels And Preregistered Radii

Use $K=32$ labels per row: label $0$ is the distinguished residue $a_0=0$;
$a_1,\ldots,a_{31}$ are distinct nonzero residues drawn before profile
sampling by Python's integer `randrange(D)` from a row-specific SHA-256 seed
derived from `20260824`, $(n,u)$, and the literal `labels`. Reject repeats and
zero. Store every label before the first profile is drawn.

For

```math
\operatorname{dist}_D(r,a):=\min\{(r-a)\bmod D,(a-r)\bmod D\},
```

use three exact fixed relative levels

```math
R_k=\left\lfloor\frac D{2^k}\right\rfloor,
\qquad k\in\{4,8,12\},
\tag{EIS-SB.6}
```

and four row-scaled levels

```math
k_q(n)=\left\lceil\frac nq\right\rceil,
\qquad
R_q(n)=\left\lfloor\frac D{2^{k_q(n)}}\right\rfloor,
\qquad q\in\{400,200,100,50\}.
\tag{EIS-SB.7}
```

Duplicate numerical radii retain their distinct preregistered panel labels.
Also retain, without using them for the discovery trigger,

```math
R^{\rm can}_t=\left\lfloor\frac{tD}{N_{u,z}}\right\rfloor,
\qquad
R^{\rm root}_t=\left\lfloor\frac{tD}{nN_{u,z}}\right\rfloor,
\qquad t\in\{1,4\}.
\tag{EIS-SB.8}
```

These density radii measure the full-population nearest-spacing scale but
are expected to be below the power of a $4000$-profile sample.

## Metrics, Controls, And Discovery Trigger

For every processed row, label, and radius retain:

```math
\begin{aligned}
C^{\rm can}_{a,R}
&:=\#\{L:\operatorname{dist}_D(r_0(L),a)\le R\},\\
C^{\rm root}_{a,R}
&:=\sum_L\#\{0\le j<n:
\operatorname{dist}_D(r_j(L),a)\le R\},\\
C^{\rm any}_{a,R}
&:=\#\{L:\min_j\operatorname{dist}_D(r_j(L),a)\le R\}.
\end{aligned}
\tag{EIS-SB.9}
```

Profiles are the independent sampling units. Report Wilson intervals for
$C^{\rm can}/4000$ and $C^{\rm any}/4000$, and the mean and standard error
of the per-profile rooted hit count. For each metric, compare label $0$ with
the median of labels $1$--$31$ and report the exact control rank and

```math
p_{\rm MC}
=\frac{1+\#\{1\le i\le31:
|C_i-\operatorname{med}(C_{1:31})|
\ge|C_0-\operatorname{med}(C_{1:31})|\}}{32}.
\tag{EIS-SB.10}
```

A row/metric/radius cell is **resolvable** when the control median is at
least $20$ profile hits for `canonical` or `rooted-any`, or at least $20$
total root hits for `rooted-count`.

The held-out trigger fires only if, at one common (EIS-SB.6) or (EIS-SB.7)
panel and one common metric, at least three consecutive discovery rows are
resolvable, have $p_{\rm MC}=1/32$, and have the same directed effect

```math
C_0\le\tfrac12\operatorname{med}(C_{1:31})
\quad\text{or}\quad
C_0\ge2\operatorname{med}(C_{1:31}).
\tag{EIS-SB.11}
```

If no cell sequence meets (EIS-SB.11), stop after discovery. A held-out
replication is data, not a theorem or an authorization for RT-2.

## Streaming, Witnesses, And Stops

Output prefix:
`working_data/endpoint-image-tractability/EIS-smallball-01`.

Stream and flush:

- `*-profiles.csv`: every accepted sample, packed canonical word, canonical
  residue, fixed-panel hit arrays, density-panel hit arrays, and rooted
  nearest-zero witness;
- `*-labels.jsonl`: exact labels and radii before sampling each row;
- `*-rows.jsonl`: complete rowwise counts, intervals, ranks, and trigger
  coordinates;
- `*-witnesses.jsonl`: every improvement to a canonical or rooted nearest
  label witness, including packed word and rotation;
- `*-events.jsonl`, `*-checkpoint.json`, `*-summary.md`, and `*.log`.

Checkpoint and flush every $100$ accepted profiles and heartbeat at least
every $3$ seconds. On `SIGINT`/`SIGTERM`, correctness failure, $30$ minutes,
or $4$ GiB resident memory, preserve all accepted samples and counters and
stop before beginning another profile or row. Refuse every overwrite.

- session: `eis_smallball_01`;
- wrapper: `tools/run_eis_smallball.zsh`;
- launch:
  `screen -dmS eis_smallball_01 /bin/zsh tools/run_eis_smallball.zsh`.

## Scope Boundary

The run can detect or falsify a sampled target/control difference at the
declared scales. It cannot infer a full-population zero gap from an empty
sampled ball, treat the $n$ roots of one profile as independent, establish an
eventual transition, or transfer a signal between unmatched row families.
No zero observation, control rank, or held-out recurrence is an empirical or
theoretical result without later review and promotion.
