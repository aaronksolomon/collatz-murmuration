# Integer Admissibility Defect Program

## Purpose

This note records a broader GPT-5.5-generated research direction after
correction against the current $Q_{\text{odd}}$, cyclic quotient, and
Hercher / Simons notes.

The guiding question is:

```text
What positive-integer admissibility principle prevents the maximally balanced
rational parity schedules from becoming integer cycles?
```

The AB / mechanical word family remains useful here, but not as the active
theorem engine.  It is the endpoint of underconstrained rational freedom:
among fixed rows, rational parity-word geometry naturally favors balanced,
near-equidistributed schedules.  Positive integer dynamics must survive extra
arithmetic and order constraints, and those constraints may penalize too much
local alternation.

Current status: this direction is now parked as a primary route.  The first
defect-stratified Hercher block panel sharpened the negative evidence: defect,
absorption, residual quality, and AB-nearness do not currently combine into a
theorem-ready survivor class.  The next active Hercher-facing direction is the
local-minimum affine system in
`hercher-local-minimum-affine-program.md`.

## Two Spaces

The useful contrast is:

```math
Q_{\text{odd}}
\quad\longleftrightarrow\quad
\mathbb{Z}_{>0}.
```

In $Q_{\text{odd}}$, a parity word in a row $(n,u)$ gives an exact rational
cycle coordinate whenever $D(n,u)=2^n-3^u\ne0$.  This is why the cyclic
quotient model is clean, searchable, and useful as a negative control.

In $\mathbb{Z}_{>0}$, the same parity word must also be realized by a positive
integer trajectory.  For a true cycle, this includes:

- the global divisibility condition $D(n,u)\mid\rho(b)$;
- positivity and local-minimum order constraints;
- parity-cylinder realization at the intended bit roots;
- the reciprocal and verified-threshold constraints exploited by
  Simons--de Weger and Hercher.

So the sharp formulation is:

```math
Q_{\text{odd}}
=
\text{all symbolic schedules with rational coordinates},
```

while

```math
\mathbb{Z}_{>0}
=
\text{symbolic schedules that survive arithmetic realization}.
```

The current evidence says the interesting obstruction is not the existence of
rational coordinates.  It is the residual geometry of carrying those
coordinates back to integer parity cylinders.

## Local-Minimum Count And Defect

Write the word in rise/fall blocks:

```math
b=1^{k_1}0^{\ell_1}\cdots 1^{k_m}0^{\ell_m}.
```

Let:

```math
L=n-u=\sum_i \ell_i.
```

Every local-minimum block contains at least one zero, so

```math
m\le L.
```

The maximal-local-minimum boundary is:

```math
m=L
\quad\Longleftrightarrow\quad
\ell_i=1\text{ for every }i.
```

This boundary is larger than the single AB word.  It is the whole family:

```math
1^{k_1}0\,1^{k_2}0\cdots 1^{k_L}0.
```

Define the integer-admissibility defect:

```math
r(b)=L-m(b)=\sum_i(\ell_i-1).
```

The AB / no-`00` boundary has defect zero.  Low defect means that descent
powers of two are spread across many short descents, creating many local
minima and many local congruence gates.  Higher defect means some descents
have been clumped.

The possible first-principles mechanism is:

```text
rational equidistribution favors many small blocks;
integer realization may require enough descent clumping to absorb congruence,
divisibility, and local-minimum constraints.
```

## Corrected Admissibility Layers

The source note proposed a nested sequence of admissibility classes.  The idea
is useful, but the layers must be corrected.

For a fixed row $(n,u)$, start with:

```math
\mathcal{A}_0(n,u)
=
\text{all cyclic parity words in the row}.
```

Then separate diagnostics from true constraints:

- $\mathcal{A}_{\text{pos}}$: words whose rational cycle coordinates are
  positive at the relevant roots.
- $\mathcal{A}_{\text{div}}$: words satisfying $D(n,u)\mid\rho(b)$ at one
  root.
- $\mathcal{A}_{\text{cyl}}$: words whose intended parity cylinders realize
  integer points close to the rational fixed coordinates, measured by residual
  size.
- $\mathcal{A}_{\text{Hercher}}$: words satisfying the positive-integer block
  hypotheses and inequalities used by Simons--de Weger / Hercher.

Important correction: requiring $D(n,u)\mid\rho_k(b)$ at every cyclic root is
not a stronger layer in the ordinary cyclic quotient setting.  Rooted cyclic
numerators differ by units modulo $D$, so divisibility at one root is
equivalent to divisibility at every root.  Block roots are still useful
measurement points, but not independent denominator-divisibility tests.

The experimental question becomes:

```math
m_{\max}^{(\star)}(n,u)
=
\max_{b\in\mathcal{A}_{\star}(n,u)} m(b),
```

where $\star$ ranges over meaningful constraint or diagnostic classes.

The main target is to learn which layer first pushes

```math
m_{\max}^{(\star)}(n,u)<L.
```

## Candidate Statements

The weakest structural statement is:

```text
Maximal-local-minimum exclusion:
no nontrivial positive integer Collatz cycle has r=0.
```

Equivalently, every nontrivial positive integer cycle would contain at least
one descent of length $\ell_i\ge2$.

A stronger density version is:

```math
L-m\ge\theta L
```

for some $\theta>0$ along any nontrivial positive integer cycle.

A more realistic first target is denominator-dependent:

```text
Low-defect denominator obstruction:
for fixed defect r, there is a bound B(r) such that no positive integer cycle
with D(n,u)>B(r) has defect r.
```

This would make the slogan precise:

```math
m\ge L-r
\quad\Rightarrow\quad
D(n,u)\le B(r).
```

Such a statement would not by itself prove a cycle-length bound, but it would
connect rational balance, local-minimum count, and integer admissibility in a
way compatible with the Hercher / Simons block viewpoint.

## Measurements

For each sampled or exact word, record:

- row $(n,u)$ and $D(n,u)=2^n-3^u$;
- run pairs $(k_i,\ell_i)$;
- local-minimum count $m$;
- defect $r=L-m$;
- rational floor and coordinate range;
- $\rho(b)$ and $\gcd(D,\rho)$;
- block-root rotated numerators as coordinate diagnostics;
- nearest parity-cylinder start $x$;
- residual density

```math
\log_2\frac{|\rho(b)-D(n,u)x|}{2^n};
```

- Hercher-style reciprocal loads where available;
- low-defect profile data, writing $\ell_i=1+e_i$ with
  $\sum_i e_i=r$.

Low-defect words are especially structured because the sparse vector $e_i$
records the deviations from the maximal-alternation boundary.

Status: most raw fields already exist in current tools, but not yet as a
dedicated defect-stratified panel.  The cross-family panel records $m$, $L-m$,
block alphabets, floor, and residue fields; see
[`../surveys/cross-family-sequence-panel.md`](../surveys/cross-family-sequence-panel.md) and
`tools/sequence_structure_panel.py`.  The run-block bridge records block
variables, $\rho$, $\gcd(D,\rho)$, block offset terms, and parity-cylinder
residual fields; see
[`hercher-qodd-bridge-directions.md`](hercher-qodd-bridge-directions.md) and
`tools/profile_run_block_bridge.py`.

The first dedicated panel is now `tools/profile_hercher_defect_admissibility.py`.
It groups fixed-row words by defect $r=L-m$ while retaining Hercher block fields
$(k_i,\ell_i)$, max run lengths, block log-drift range, optional reciprocal
load, $\gcd(D,\rho)$, and parity-cylinder residual density.

## Primary Experiments

### 1. Maximal-Boundary Absorption

Study the class

```math
1^{k_1}0\,1^{k_2}0\cdots 1^{k_L}0
```

at fixed rows.  Ask whether defect-zero words ever show unusually strong
denominator absorption:

```math
\frac{\gcd(D,\rho)}{D}.
```

This treats AB as one point on the full no-`00` boundary, rather than as the
only extremal object.

Status: partially done, but mostly through AB / high-floor representatives
rather than the full defect-zero boundary.  The existing floor-versus-cokernel
and frontier probes found that high floor and large denominator absorption are
usually competing objectives; see
[`../surveys/near-neutral-trajectories.md`](../surveys/near-neutral-trajectories.md#step-7a-high-floor-versus-cokernel-absorption),
`tools/probe_floor_cokernel.py`, and `tools/probe_cycle_candidate_frontier.py`.
The missing piece is a deliberately complete or sampled no-`00` boundary
survey stratified by the rise-run composition $(k_i)$.

### 2. Absorption By Defect

For fixed row and defect $r$, estimate:

```math
\max_{L-m=r}\frac{\gcd(D,\rho)}{D}.
```

The useful empirical law would be:

```math
L-m\text{ small}
\quad\Rightarrow\quad
\gcd(D,\rho)\ll D.
```

If this pattern is absent in exact small rows and sampled larger rows, then the
defect route should be treated as another negative control.

Status: not done as stated.  We have adjacent evidence: existing frontier and
AB-shell work compares floor, absorption, block counts, and extra-zero counts,
but it does not bucket by fixed $r=L-m$ and estimate the best absorption in
each bucket.  The closest existing result is the row $(233,147)$ and
$(317,200)$ catalog, where AB-shell witnesses and integer windows have visibly
different `+0` counts and absorption behavior; see
[`../surveys/near-neutral-trajectories.md`](../surveys/near-neutral-trajectories.md#step-7a-high-floor-versus-cokernel-absorption).
This remains the cleanest new experiment in the note.

First panel read: exact rows $(18,11)$, $(20,12)$, $(23,14)$, and $(24,15)$ do
not show a simple low-defect absorption exclusion.  Small factors occur even at
$r=0$, while the largest available denominator factor in rows $(20,12)$,
$(23,14)$, and $(24,15)$ appears at intermediate defect.  Sampled larger rows
are mostly negative: $(233,147)$ only shows the factor `5` across sampled
defects, and $(317,200)$ shows a known `2593` absorption in one sampled
intermediate-defect bucket but otherwise no absorption.

### 3. Residual Gap By Defect

For each word, compute a nearest realizing parity-cylinder start $x$ and
measure:

```math
\log_2\frac{|\rho-Dx|}{2^n}.
```

Ask whether low-defect words are not merely non-divisible, but far from
integer realization:

```math
L-m\text{ small}
\quad\Rightarrow\quad
\text{large residual gap}.
```

This is closer to the current residual-geometry thread than a raw
denominator-gcd statistic.

Status: the residual machinery exists and has already produced a negative
carry-back finding, but not defect-bucketed statistics.  The parity-cylinder
probe showed that strong rational witnesses can be integer-realizable only in
remote residue classes, far from their rational fixed points; see
[`../surveys/near-neutral-trajectories.md`](../surveys/near-neutral-trajectories.md#notebook-mining-check-parity-rho-and-cosets)
and `tools/profile_parity_cylinders.py`.  The Hercher integer-window profiler
also records residual scale together with $(m,K,L)$ block data; see
[`../surveys/near-neutral-trajectories.md`](../surveys/near-neutral-trajectories.md)
and `tools/profile_hercher_integer_windows.py`.  The open refinement is to
aggregate residual quality by fixed defect $r$.

First panel read: best residual records and best absorption records are usually
different words.  In the exact rows, the best residual quality typically occurs
away from $r=0$ and often with little or no absorption.  In sampled larger rows,
residual quality varies across defect buckets but does not yet expose a clean
low-defect obstruction.

### 4. Constraint-Layer Collapse

For exact small rows and sampled larger rows, compute the best observed
local-minimum count after each meaningful filter:

- all row words;
- positive rational coordinates;
- high denominator absorption;
- low parity-cylinder residual;
- Hercher-facing block profiles.

The question is not only whether $m$ drops, but where it drops.  A drop caused
only by hand-picked integer trajectory windows is less interesting than a drop
already visible in explicit arithmetic filters.

Status: conceptually started, not completed as a layer-by-layer collapse
table.  The sequence-structure survey already frames the comparison across
integer windows, random fixed-row rational words, AB controls, exact small
rows, and generalized `mx+d` hits; see
[`../surveys/sequence-structure-survey.md`](../surveys/sequence-structure-survey.md) and
[`../surveys/cross-family-sequence-panel.md`](../surveys/cross-family-sequence-panel.md).  The
current reading is mostly negative: $Q_{\text{odd}}$ and simple residue
filters are too permissive, while actual integer near-return supply lands in
different block regions.  What remains open is an explicit table of
$m_{\max}^{(\star)}$ after each filter.

### 5. Low-Defect Profile Classification

For fixed small defect $r$, write:

```math
\ell_i=1+e_i,\qquad \sum_i e_i=r.
```

Then classify absorption and residual behavior by the sparse excess-descent
profile $e_i$.  This is the natural perturbation theory around the
maximal-local-minimum boundary.

Status: adjacent AB-defect work exists, but this exact low-defect
rise/fall-block classification has not been done.  Earlier AB perturbation
studies measured weighted loss, recovery, and local defect behavior around the
mechanical word; see
[`../surveys/near-neutral-trajectories.md`](../surveys/near-neutral-trajectories.md#weighted-defect-pilot-around-ab)
and `tools/probe_weighted_drop_defects.py`.  Those results should be treated
as background only: they are AB-relative weighted-floor diagnostics, not a
classification of sparse excess-descent profiles by absorption and residual
quality.

## Relation To Current Work

This program fits under the Hercher / $Q_{\text{odd}}$ bridge:

- $Q_{\text{odd}}$ supplies the relaxed endpoint and rational coordinates;
- the cyclic quotient supplies exact denominator and residual coordinates;
- Hercher / Simons supply the integer-native block variables and inequalities;
- defect $r=L-m$ supplies a simple axis measuring distance from maximal
  rational alternation.

The key risk is that defect may be just another symbolic statistic, no more
integer-facing than floor or simple absorption.  The negative-control rule
therefore remains essential: any defect statistic should be compared against
random fixed-row words, balanced mechanical controls, high-absorption samples,
low-residual samples, and actual integer near-return windows before being
treated as a candidate obstruction.
