# Actual-Orbit Packing Direction 04 — High-Transition First-Hit Program

Date: 2026-08-13

Status: active local direction under IA Direction 10 Route C and debt
`IA-10/D3`; supersedes Direction 03; not a proof claim

Governing results:
[`../actual-orbit-packing-results.md`](../actual-orbit-packing-results.md)

Governing ledger:
[`../actual-orbit-packing-work.md`](../actual-orbit-packing-work.md)

Latest claim audit:
[`../AOP-D04-return-audit.md`](../AOP-D04-return-audit.md)

Predecessor:
[`Direction 03`](./AOP-DIR-03.md), frozen

Parent IA direction:
[`IA Direction 10`](../../directions/ia-directions-10.md)

## 1. Objective

Exclude the coefficient-first-hit disjunction using its exact integer
solution lattice:

```math
\boxed{
\begin{aligned}
N<n:
&\quad
\text{exclude every positive }(x_q,e_q)
\text{ compatible with the complementary return};\\
N=n:
&\quad
\text{exclude zero displacement on the primitive coefficient-first-return
language}.
\end{aligned}}
\tag{AOP-04.1}
```

The main adversarial regime is no longer bounded transition count. It is the
high-transition, near-mechanical language at the first-hit or full-return
scale, where pair cylinders contribute only at second order and a useful
relational window must grow with the row.

## 2. Status Discipline

- $[\mathrm P]$ means repository-proved under the named hypotheses.
- $[\mathrm C]$ means computer-assisted proved on an exact finite domain.
- $[\mathrm O]$ means an open theorem interface.
- $[\mathrm H]$ means a proposed mechanism or strategic ordering.
- $[\mathrm N]$ means false, insufficient, parked, or explicitly unproved.

No statement below broadens the common least-period, positivity,
positive-determinant, verified-basin, closest-row, or optimizer-profile scope
of its cited result.

## 3. Established Spine

1. $[\mathrm P]$ `AOP-R1`--`AOP-R27` supply the prior actual-state product,
   run-tail optimizer, cylinder matching, first-hit numerator, exact
   recurrence, two-block exclusion, transition compression, scale-aware
   matching loss, and terminal-even branch.
2. $[\mathrm P]$ `AOP-R28` replaces the proper-lift inequality alone by the
   complete Diophantine lattice

   ```math
   e_q=\operatorname{Lift}_K(w)+qD_K,
   \qquad
   x_q=x_{\max}^{\mathrm{FH}}(w)-q2^N,
   ```

   together with the exact defect/start/displacement budget. A nonpositive
   $x_{\max}^{\mathrm{FH}}$ excludes the word before any complementary-return
   test.
3. $[\mathrm P]$ `AOP-R29`, conditional on the verified basin, forces every
   proper coefficient first hit to satisfy

   ```math
   K\ge72{,}057{,}431{,}991.
   ```

4. $[\mathrm P]$ `AOP-R30` solves optimizer adjacent matching as two explicit
   nested-progression quotas. Detailed optimizer necklace enumeration is no
   longer needed for that gate.
5. $[\mathrm P]$ `AOP-R31` closes the fixed-transition debt: every fixed
   $\tau_{\mathrm{tr}}$ is eventually excluded, and every surviving optimizer
   word has $\tau_{\mathrm{tr}}=\Omega(\log u)$.
6. $[\mathrm P]$ `AOP-R32` gives the independent optimizer matching threshold

   ```math
   \vartheta_{\mathrm{pair}}
   =\frac{\lambda_3+1}{9\log2},
   ```

   while a full coefficient first return satisfies the smaller leading
   ceiling

   ```math
   \vartheta_{\mathrm{ret}}
   =\frac1{6(\log2)^2}
   <\vartheta_{\mathrm{pair}}.
   ```

   Pair matching therefore cannot exclude the optimizer language at first
   order throughout the full-return scale.
7. $[\mathrm P]$ `AOP-R33` proves the exact raw-envelope runner-up gap on the
   maximal-run face $b_1^{\mathrm{tail}}=z$, $u-z\ge2$. If

   ```math
   \delta_{x_\star}>\frac{144z^2}{x_\star^2},
   ```

   independent matching cannot move the maximizing profile away from
   $B^\star$ within that face. No cross-face conclusion is imported.

## 4. Direction-03 Disposition

### 4.1 Closed or replaced debts

- `AOP-03/D4` is closed by `AOP-R31`: all fixed transition counts, not only
  three blocks, are eventually excluded.
- `AOP-03/D5` is partially discharged by the proved
  $\Omega(\log u)$ transition floor. The stronger proposed
  $\Omega(u/\log u)$ target is not retained as an established expectation.
- `AOP-03/D1` is sharpened from a least-lift comparison to exact enumeration
  of the possible $(x_q,e_q)$ pairs.
- `AOP-03/D2` remains open because the budget bounds delay support but not
  delay magnitudes at the first admissible Diophantine frontier.
- `AOP-03/D3` remains open unchanged.
- `AOP-03/D6` survives only in the high-transition, first-hit-conditioned
  form below.

### 4.2 Parked interpretations

$[\mathrm N]$ A uniform pair-cylinder packing theorem is not the target.
`AOP-R32` identifies a universal first-order optimizer threshold, and the
full-return scale lies on its survivor side.

$[\mathrm N]$ The finite one- and two-delay shell is not an asymptotic model
of the full adversarial language. Its ratio champion is not even a positive
prefix, while `AOP-R29` moves every actual proper hit to a denominator beyond
$7.2\times10^{10}$.

$[\mathrm H]$ The finite $(17,8,3,1)$ joint winner is treated as crossover
evidence for second-order profile migration, not as a new asymptotic
optimizer theorem.

## 5. P0 — Exact Proper-First-Hit Exclusion

### AOP-04/D1 — Solution-Lattice Emptiness

$[\mathrm O]$ For every primitive proper first-hit word compatible with the
same positive cycle, prove at least one of

```math
\boxed{
x_{\max}^{\mathrm{FH}}(w)\le0,
\qquad
\operatorname{Lift}_K(w)>\mathcal B_{K;n,u},
\qquad
\text{or no admissible }q\text{ completes the return}.}
\tag{AOP-04.2}
```

The third clause must test the exact candidate pair, not only its residue.
Under `AOP-R29` the proof may assume
$K\ge72{,}057{,}431{,}991$.

### AOP-04/D2 — Scale-Aware Delay Control

$[\mathrm O]$ Strengthen `AOP-R28.8` from a support bound to a canonical
finite-description theorem at the admissible one-sided approximants. A valid
discharge may bound delay magnitudes, force a structured delay language, or
show directly that every unbounded-delay family has
$x_{\max}^{\mathrm{FH}}\le0$ or fails complementary return.

No fixed one-/two-delay shell is presumed exhaustive.

## 6. P0 — Full Coefficient First Return

### AOP-04/D3 — Zero-Displacement Exclusion

$[\mathrm O]$ On the primitive language

```math
t-\lambda_3K(t)\le0\quad(0<t<n),
\qquad
n-u\lambda_3>0,
\tag{AOP-04.3}
```

exclude $e=0$. The exact budget is

```math
\Delta_u^{\mathrm{mech}}(w)
+(2^{\varepsilon_{n,u}}-1)x_{\min}
=\mathcal M_u.
\tag{AOP-04.4}
```

A useful theorem must add ordered arithmetic beyond this identity. Pair
matching cannot supply a first-order contradiction on the optimizer branch.

## 7. P1 — High-Transition Relational Window

### AOP-04/D4 — Growing Window On The Survivor Language

$[\mathrm O]$ Condition on either the exact proper-first-hit lattice or the
primitive full-first-return language, and construct an ordered cylinder or
state relation whose radius grows at least logarithmically and remains
strictly shorter than full recurrence reconstruction.

The theorem must combine:

1. $\tau_{\mathrm{tr}}=\Omega(\log u)$ from `AOP-R31`;
2. the demand-scale modulus requirement from `AOP-R19`;
3. the second-order matching-loss accounting in `AOP-R26`; and
4. a new incompatibility not equivalent to `AOP-R20` closure.

### AOP-04/D5 — Near-Optimizer Profile Stability

$[\mathrm P]$ On $b_1^{\mathrm{tail}}=z$, `AOP-R33` proves the exact
runner-up $(2,2)\mapsto(1,3)$ and the corresponding matching-restoration
criterion.

$[\mathrm O]$ Determine the raw-envelope gap from $B^\star$ to profiles with
$b_1^{\mathrm{tail}}<z$, then decide whether a scope-safe matching-restoration
criterion survives across faces when $u\varepsilon_{n,u}$ varies.

The finite $(17,8,3,1)$ winner remains supporting evidence, not a promoted
general profile theorem.

## 8. Active Debts

| ID | Priority | Exact debt | Discharge condition |
|---|---|---|---|
| AOP-04/D1 | P0 | Proper first-hit lattice | Prove AOP-04.2 for every completed proper hit. |
| AOP-04/D2 | P0 | Delay magnitudes or structured language | Upgrade support control to an exhaustive finite description or direct lattice exclusion. |
| AOP-04/D3 | P0 | Full coefficient first return | Exclude zero displacement on AOP-04.3. |
| AOP-04/D4 | P1 | High-transition relational window | Add a sub-recurrence incompatibility at growing radius. |
| AOP-04/D5 | P1 | Cross-face optimizer crossover | Compare $B^\star$ with $b_1^{\mathrm{tail}}<z$ profiles and derive any scope-safe phase criterion. |

## 9. Immediate Work Order

1. Replay the existing first-hit stream with
   $x_{\max}^{\mathrm{FH}}$, the exact positive-$q$ range, and the completed
   budget; generate no new words.
2. Separate the $K\ge72{,}057{,}431{,}991$ one-sided-approximant problem from
   the finite-shell calibration and derive delay-magnitude consequences at
   that scale.
3. Treat the full first-return language independently through AOP-04.4.
4. Extend the proved maximal-run-face runner-up classification only by an
   explicit comparison with $b_1^{\mathrm{tail}}<z$ profiles.
5. Apply radius two only to the unique joint winner and a preregistered narrow
   near-margin set if a precise triple-consistency falsification is supplied.

## 10. Computation Gate

No new broad matching, arbitrary-word, bridge, plateau, gcd, or factor census
is authorized by this direction.

The first admissible compute is a replay of the existing durable first-hit
stream. It must preserve the original domain and add only

```math
x_{\max}^{\mathrm{FH}}(w),
\qquad
q_{\max}^{\mathrm{lift}}
:=\left\lfloor
\frac{\mathcal B_{K;n,u}-\operatorname{Lift}_K(w)}{D_K}
\right\rfloor,
```

the positive-$x$ parameter ceiling, and the exact budget. It must report the
counts with $x_{\max}^{\mathrm{FH}}>0$ and
$x_{\max}^{\mathrm{FH}}>2^{71}$ and must not infer asymptotic coverage.

Any later growing-window computation must declare the row family, radius,
relational state, exact falsification, and boundary from full recurrence.
Repository streaming, detachment, checkpoint, log, and factual-return rules
continue to apply.

## 11. Scope And Novelty Firewall

- `AOP-R28` parameterizes positive solutions; it does not complete the
  complementary return.
- `AOP-R29` is a denominator floor conditional on the verified basin, not a
  proper-first-hit exclusion.
- `AOP-R30` solves only optimizer independent matching.
- `AOP-R31` proves a logarithmic transition floor, not a contradiction for
  high-transition words.
- `AOP-R32` is an independent-relaxation asymptotic and does not control
  nonoptimizer profiles.
- `AOP-R33` restores the optimizer only within
  $b_1^{\mathrm{tail}}=z$; it gives no cross-face gap.
- The two finite optimizer-row closures remain supporting evidence.
- No direction or result here proves the Collatz conjecture.

## 12. Governance

This is the only active numbered AOP direction epoch. Directions 01--03 are
frozen historical provenance. State Packet 12.3 remains the current corrected
request-neutral handoff and is not revised by this local reconciliation.

## 13. Aggressive Adaptive Compute Program 01

Status: preregistered for execution on 2026-08-13; finite falsification and
hard-band extraction only

Artifacts:
[`working_data/actual-orbit-packing/d04-cascade-01/`](../../../../../working_data/actual-orbit-packing/d04-cascade-01/)

The program is an ordered cascade. Each gate is exact on its declared finite
domain, writes append-only rows and a replace-safe checkpoint, and determines
the next gate from its recorded disposition. It is not an arbitrary-word or
cycle census.

### 13.1 Gate A — exact first-hit replay

Replay all `34,813` rows of the frozen Direction-03 first-hit stream without
generating a new word. For every record compute

```math
\begin{aligned}
x_{\max}^{\mathrm{FH}}
&=\frac{\rho-2^N\operatorname{Lift}_K}{D_K},\\
q_x
&=\left\lfloor\frac{x_{\max}^{\mathrm{FH}}-1}{2^N}\right\rfloor,\\
q_{\mathcal B}
&=\left\lfloor
\frac{\mathcal B_{K;n,u}-\operatorname{Lift}_K}{D_K}
\right\rfloor,
\qquad
q_{\max}=\min(q_x,q_{\mathcal B}),
\end{aligned}
\tag{AOP-04.C1}
```

and audit `AOP-R28.6` exactly at $q=0$. Report separately the counts with
$x_{\max}^{\mathrm{FH}}>0$, $x_{\max}^{\mathrm{FH}}>2^{71}$,
$q_x\ge0$, $q_{\mathcal B}\ge0$, and $q_{\max}\ge0$ on $K<u$.

**Fast-fail rule.** If any $q_{\max}\ge0$ occurs, stop the later relaxation
gates and emit precisely those witnesses for a complementary-return probe.
If none occurs, record finite-shell lattice emptiness and continue; do not
extrapolate it past the frozen shell.

### 13.2 Gate B — cross-face raw-profile attack

On every coprime positive-determinant row

```math
8\le u\le250,
\qquad
\frac{2^{u+z}}{3^u}>1,
\qquad
0<z<u,
\qquad
u-z\ge2,
\tag{AOP-04.C2}
```

compare the maximal-run optimizer $B^\star$ against the exact fixed-rank
balanced envelope for every $1\le r<z$ and against the proved same-face
runner-up $(2,2)\mapsto(1,3)$. Use

```math
G_X(k):=1+\frac{1-(2/3)^k}{X}
```

with exact rational products at the deduplicated integer scale panel

```math
X\in\left\{
1,\ 6u,\
\left\lceil\vartheta_{\mathrm{ret}}u/\varepsilon_{u+z,u}\right\rceil,\
\left\lceil\vartheta_{\mathrm{pair}}u/\varepsilon_{u+z,u}\right\rceil
\right\}.
\tag{AOP-04.C3}
```

The reduction to one balanced profile per rank uses strict discrete
concavity only within that fixed rank; it does not assume the missing
cross-face comparison. Exhaustive integer partitions for $u\le18$ audit the
reduction and runner-up classifier.

**Fast-fail rule.** The first scale whose closest raw nonoptimizer is not the
same-face $(2,2)\mapsto(1,3)$ is a cross-face counterexample and is retained
with its exact products. Otherwise complete the finite panel and report the
smallest cross-face/same-face log-gap ratio and its row and scale. Either
outcome continues to Gate C because it attacks a different relaxation.

### 13.3 Gate C — adaptive relational-window attack

Freeze the source population to the Direction-03 joint transition records at
$(u,z,X)=(29,17,174)$ whose certified upper margin is within $10^{-3}$ of the
best feasible margin, including the unique winner. For a cyclic odd-run word
$k_0,\ldots,k_{z-1}$ with unit even runs, define the radius-$R$ candidate set
at index $i$ by starting in the exact adjacent cylinder at $i$ and requiring
the next $R-1$ exact excursion iterates to lie in their corresponding adjacent
cylinders and remain at least $X$. The independent distinct-state assignment
is then resolved exactly on the first $z$ accepted candidates per index.

Radius two is mandatory. Only certified survivors or scan-cap-unresolved
records advance successively to radii three and four. Stop a branch on exact
matching exclusion; stop the gate if all branches are excluded; retain any
radius-four survivor or scan-cap case as the hard band. This remains a
necessary local-window relaxation: it never identifies independently assigned
successor states and never claims full recurrence reconstruction.

### 13.4 Execution and promotion boundary

The run is launched detached as `aop_d04_cascade_01`, with combined log,
streaming CSVs, checkpoint, and a compact operational manifest in the
artifact directory. A completed gate receives a factual APS compute return.
No finite outcome is promoted automatically to a theoretical or empirical
result, and this local program does not modify IA directions, debts, state
packets, root priorities, or manuscript material.

### 13.5 Outcome-triggered full transition expansion

Gate C completed with exact radius-two exclusions on all `91` preregistered
near-margin records and no survivor or scan-cap case. Before any new launch,
freeze the following direct confirmation extension:

- source: all `5,802` joint transition records at
  $(u,z,X)=(29,17,174)$ from the same frozen Direction-03 artifact;
- relational state, candidate count, exact assignment, and scan cap: unchanged
  from Gate C;
- adaptation: apply radius two to every record, advance only survivors or
  unresolved records to radii three and four, and stop when the active set is
  empty;
- falsification: any certified survivor refutes finite full-domain exclusion
  at that radius; any scan-cap record preserves an explicit computational hard
  band rather than being counted as an exclusion.

This extension can close only the declared finite independent-window domain.
It does not turn the radius-two relaxation into full recurrence or a
row-uniform theorem.

## 14. Cascade-01 Outcome And Next Fast-Fail Boundary

Status: completed finite supporting evidence on 2026-08-13

The factual return is
[`AOP-D04-cascade-return.md`](../prompts/AOP-D04-cascade-return.md).

1. Gate A found $x_{\max}^{\mathrm{FH}}\le-3$ on every one of the `34,813`
   frozen shell records. No further enlargement of that bounded-delay shell
   is authorized: `AOP-R29` shows that the actual proper-hit frontier instead
   requires a structural delay-language theorem at enormous $K$.
2. Gate B found no cross-face runner-up on `25,869` row/scale comparisons.
   The strongest lower-rank face was always $r=z-1$, and its smallest gap
   ratio was $1.500062839\ldots$ times the same-face gap. The next `AOP-04/D5`
   step is analytic: prove or refute the $z-1$ reduction and compare

   ```math
   \gamma_X:=2f_X(1)-f_X(2)
   \quad\text{with}\quad
   \delta_X:=2f_X(2)-f_X(1)-f_X(3).
   ```

   No broader finite profile sweep precedes that comparison.
3. Gate C and its preregistered-after-trigger expansion certified radius-two
   exclusion for all `5,802` joint matrices at $(29,17,174)$, with no
   survivor or unresolved scan. This establishes that triple-cylinder
   consistency has materially stronger finite traction than adjacent matching
   on the declared row. The next `AOP-04/D4` computation must first supply a
   row-family compression or theorem-scaled falsification; another isolated
   matrix census is not the default.

These outcomes are not promoted to `AOP-R` results or to an empirical-results
file. They are finite supporting evidence and theorem-target calibration.
The IA direction stack and State Packet 12.3 remain unchanged.

## 15. Fail-First Compute Sequence 02

Status: authorized and preregistered for execution on 2026-08-14

Artifacts:
[`working_data/actual-orbit-packing/d04-fastfail-02/`](../../../../../working_data/actual-orbit-packing/d04-fastfail-02/)

Execute the following exact gates in order. Each gate records its own failure
witness or hard band before the next begins.

### 15.1 Gate L — least-lift monotonicity attack

Replay the frozen `34,813` first-hit-shell records without generating words.
At fixed $K$, seek both individual and coordinatewise counterexamples to a
nondecreasing least-lift relation in

```math
\max_jd_j,
\qquad
\#\{j:d_j>0\},
\qquad
\Delta_K^{\mathrm{mech}}(w).
\tag{AOP-04.C4}
```

A controlled counterexample has weakly larger values of all three metrics,
at least one strict increase, and a strictly smaller
$\operatorname{Lift}_K(w)$, with $K$ and therefore $D_K$ fixed.

**Fast-fail rule.** The first coordinatewise witness rejects this monotonicity
architecture on the frozen domain. Do not enlarge the delay shell. Continue
to Gate R because root-window pruning is logically independent.

### 15.2 Gate R — exact root-minimum optimizer replay

Replay the six established full-return rows. Retain the exact coefficient
ballot and CRT interval tests of `AOP-R35`, and additionally iterate

```math
y\longmapsto\frac34y+\frac32
\quad\text{or}\quad
y\longmapsto\frac98y
\tag{AOP-04.C5}
```

at the least interval member of each cylinder. Prune the cylinder exactly
when an intermediate local minimum lies below its root. Report the first
empty radius relative to the balanced-persistence radius of `AOP-R37`.

**Fast-confirm rule.** Equality with the prior exclusion radius confirms that
the former coefficient-ballot relaxation was already sharp there. An earlier
empty radius quantifies the additional root-order gain. A state-cap record is
an explicit hard band, not an exclusion.

### 15.3 Gate S — sharp depth profiles

On the same rows, apply the Gate-R language to exactly

```math
B^{(S)}=(z,b-S,S,0,\ldots),
\qquad S\in\{1,2,3\},
\tag{AOP-04.C6}
```

with multiplicities $(a+S,b-2S,S)$ and alphabet of odd-run lengths
$\{1,2,3\}$. Use the `AOP-R38` depth-adjusted safe ceiling

```math
x_{\min}
<
\frac{(319u+344)/1215-S/12}
{2^{\varepsilon_{n,u}}-1}.
\tag{AOP-04.C7}
```

**Fast-fail rule.** Run depths in order $1,2,3$. Empty frontiers are finite
profile exclusions; state caps or radius-$48$ survivors define the hard band.
No broader profile census follows automatically.

### 15.4 Scope and execution

The detached session is `aop_d04_fastfail_02`. The probe streams radius rows,
append-only events and witnesses, checkpoints, and a combined log. These are
finite necessary-condition outcomes only. No outcome automatically changes
theory status, IA directions, State Packet 12.3, or manuscript material.

### 15.5 Adaptive continuation after the first hard band

Gate L produced a coordinatewise least-lift reversal at fixed $K=3$. Gate R
reproduced all six optimizer exclusions with no additional root-minimum
pruning. In Gate S, depth $S=1$ excluded the smallest interval at radius $38$
but exceeded the `5,000,000`-state cap at radius $26$ on rows two through
five. The sixth row was stopped during radius $24$ as a redundant larger-
interval continuation.

Because later rows have larger certified intervals and their content quotas
are nonbinding through radius $48$, the repeated $S=1$ breadth sweep is
stopped as redundant hard-band work. Continue in
[`working_data/actual-orbit-packing/d04-depth-03/`](../../../../../working_data/actual-orbit-packing/d04-depth-03/)
with only $S=2,3$ on the smallest interval. An exclusion there warrants a
later compressed continuation; a cap establishes the declared depth hard
band without repeating larger intervals.

### 15.6 Sequence-02 terminal outcome

Status: completed finite supporting evidence on 2026-08-14

1. A single fixed-$K$ witness already reverses all three delay metrics:

   ```math
   (K,D_K)=(3,5),
   \qquad
   (\max d,\#\operatorname{supp}d,\Delta,\operatorname{Lift})
   :(0,0,0,4)\longmapsto(1,1,4/27,2).
   \tag{AOP-04.C8}
   ```

   Therefore no simple nondecreasing least-lift law in those metrics survives
   even the frozen shell. A different arithmetic correlation remains open.
2. Exact root-minimum pruning removed no optimizer cylinder and reproduced
   the prior exclusion radii $34,36,38,38,38,38$. Do not rerun that redundant
   pruning layer.
3. On the smallest interval, $S=1$ excluded only at radius $38$, while
   $S=2$ and $S=3$ reached `5,000,001` survivors at radii $21$ and $19$.
   Uncompressed breadth enumeration is closed as the default sharp-profile
   compute. Any continuation must first compress the ordered prefix language
   or add a stronger arithmetic prune.

The factual return is
[`AOP-D04-fastfail-return.md`](../prompts/AOP-D04-fastfail-return.md).
No empirical or theoretical result is promoted from this finite round.
