# Actual-Orbit Packing Direction 03 — First-Hit And Growing-Complexity Program

Date: 2026-08-12

Last reviewed: 2026-08-13

Status: frozen predecessor under IA Direction 10 Route C and debt
`IA-10/D3`; superseded by Direction 04; not a proof claim

Governing results:
[`../actual-orbit-packing-results.md`](../actual-orbit-packing-results.md)

Governing ledger:
[`../actual-orbit-packing-work.md`](../actual-orbit-packing-work.md)

Latest claim and data audit:
[`../AOP-D03-return-audit.md`](../AOP-D03-return-audit.md)

Predecessor:
[`Direction 02`](./actual-orbit-packing-directions-02.md), frozen

Successor:
[`Direction 04`](./AOP-DIR-04.md), active

Parent IA direction:
[`IA Direction 10`](../../directions/ia-directions-10.md)

## 1. Objective

Exclude every hypothetical nontrivial positive cycle through the canonical
coefficient-first-hit disjunction:

```math
\boxed{
\begin{aligned}
N<n:
&\quad
\text{exclude the required positive first-hit lift at or below }
\mathcal B_{K;n,u};\\
N=n:
&\quad
\text{exclude zero lift on the primitive coefficient-first-return language}.
\end{aligned}}
\tag{AOP-03.1}
```

The primary object is an ordered actual prefix rooted at $x_{\min}$ and
completed by the complementary return segment. The secondary adversarial
model is the established `AB-R4` alphabet
$\mathsf A=10$, $\mathsf B=110$, where bounded block concentration can be
attacked exactly and growing alternation can be quantified.

## 2. Status Discipline

- $[\mathrm P]$ means repository-proved under the named hypotheses.
- $[\mathrm C]$ means computer-assisted proved on an exact finite domain.
- $[\mathrm O]$ means an open theorem interface.
- $[\mathrm H]$ means a proposed mechanism or strategic ordering.
- $[\mathrm N]$ means false, insufficient, parked, or explicitly unproved.

The common least-period, positivity, coprimality, positive-determinant,
verified-basin, and ground-rung hypotheses are not broadened.

## 3. Established Spine

1. $[\mathrm P]$ `AOP-R1`--`AOP-R18` provide the positive-gap rank, exact
   actual-state products, run-tail optimizer, adjacent cylinders, finite
   matching gate, proper endpoint CRT gate, and homogeneous-excursion
   compression inherited from Direction 02.
2. $[\mathrm P]$ `AOP-R19` proves that independent cylinder occupation at
   any fixed linear threshold $x_\star=cu$, $c\ge6$, eventually has closest-row
   survivors in the `AB-R4` optimizer profile. If local moduli grow at most
   exponentially with radius, the radius must be
   $\Omega(\log(1/\varepsilon_{n,u}))$ merely to reach the row-demand scale.
3. $[\mathrm P]$ `AOP-R20` proves that exact recurrence occupation telescopes
   the product gate back to exact closure.
4. $[\mathrm P]$ `AOP-R21` gives the coefficient-first-hit mechanical
   numerator $\mathcal M_K$, its defect stability, and the proper-completion
   bound

   ```math
   \operatorname{Lift}_K(w)
   \le e_{\mathrm{FH}}
   \le\mathcal B_{K;n,u}
   :=\mathcal M_K
   \frac{2^{\varepsilon_{n,u}-\varepsilon_{N,K}}-1}
   {2^{\varepsilon_{n,u}}-1}.
   ```

   If $K<u$, the final inequality is strict. Under `AOP-R17.2`, the combined
   endpoint-cylinder lift obeys the same upper bound.
5. $[\mathrm P]$ `AOP-R22` routes closest-row record denominators directly
   to the full first-return branch; rows with $\varepsilon_{n,u}\ge1$ route
   to the proper branch.
6. $[\mathrm P]$ `AOP-R23` excludes all sufficiently large closest-row
   two-block $\mathsf B^b\mathsf A^a$ words by exact divisibility and the
   verified Laurent bound.
7. $[\mathrm P]$ `AOP-R24` gives exact projective balance and adjacent-swap
   laws for actual $\mathsf A/\mathsf B$ orbits.
8. $[\mathrm P]$ `AOP-R25` classifies the optimizer profile exactly as a
   cyclic $\mathsf A/\mathsf B$ language and compresses adjacent-cylinder
   matching to transition counts; the audited rows have only $3$ and $5$
   optimizer matching classes.
9. $[\mathrm P]$ `AOP-R26` bounds the loss from distinct assignment in
   bounded cylinders by $Mr_{\mathrm{def}}^2/x_\star^2$; at the declared critical scaling
   this is $O(M\varepsilon_{n,u}^2)$.
10. $[\mathrm P]$ `AOP-R27` proves that every proper closest-row first hit
    has $K<u$ and classifies a proper $K=u$ hit as an exact all-even terminal
    tail.
11. $[\mathrm P]$ `AB-R4`--`AB-R8` already establish the $\mathsf A/\mathsf B$
   reduction and upper-mechanical rational-floor minimax theorem. Direction
   03 does not re-prove that alphabet or its minimax property.

## 4. Direction-02 Disposition

### 4.1 Corrected finite outcome

The independent verifier reconstructed all $4{,}959$ matching records and
all $1{,}650$ witnesses with zero failures. The former optimizer labels were
too broad: only $12$ source rows at $(17,10)$ and $2$ at $(29,17)$ had the
optimizer profile. A corrected exhaustive census matching-excluded all $12$
and all $364$ optimizer skeletons on those two rows. This is supporting
finite evidence, not an empirical or theoretical result.

`AOP-R25` explains these class sizes symbolically and reduces the matching
functional to the cyclic $\mathsf A/\mathsf B$ block-pair count. The
maximum-margin survivor profile $(17,8,3,1)$ lies outside that optimizer
language, so any further matching question is a joint profile--transition
problem rather than an optimizer-only census.

### 4.2 Matching is scale-aware preprocessing, not the terminal architecture

$[\mathrm N]$ Fixed-radius independent matching at a fixed linear lower
threshold cannot be a uniform closest-row separator by `AOP-R19`; this does
not assert survival at an unspecified actual $x_{\min}$.

$[\mathrm P]$ At threshold $x_\star$, `AOP-R26` bounds the independent distinctness
loss by $Mr_{\mathrm{def}}^2/x_\star^2$. Under
$r_{\mathrm{def}}=\Theta(u)$ and
$x_\star=\Theta(u/\varepsilon_{n,u})$, fixed bounded moduli
therefore alter the collision-free product only at second order.

$[\mathrm N]$ Exact recurrence-constrained occupation is not a stronger
terminal product mechanism: by `AOP-R20` it is equivalent to closure.

$[\mathrm H]$ Cylinders may re-enter only as relational constraints inside a
first-hit segment or a growing ordered window. They are not an independent
whole-cycle terminal test.

### 4.3 Other parked mechanisms

Standalone D1 envelope optimization is complete, while Knight plateau
preprocessing and fixed-row gcd/proper-factor maximization remain parked.
They may be imported only through a new proved coupling to first-hit order,
tiny positive lift, complementary return, or actual block complexity.

## 5. P0 — Proper First-Hit Small-Lift Exclusion

### AOP-03/D1 — Prefix Lift Lower Bound

$[\mathrm O]$ For every primitive coefficient-first-hit word $w$ that can be
completed into the same positive cycle, prove

```math
\boxed{
\operatorname{Lift}_K(w)
>\mathcal B_{K;n,u}}
\tag{AOP-03.2}
```

or classify a strictly smaller exceptional language. When $K<u$, the strict
necessary upper bound in `AOP-R21.10` sharpens the exclusion target to
$\operatorname{Lift}_K(w)\ge\mathcal B_{K;n,u}$. When `AOP-R17.2` applies,
strengthen either target by replacing $\operatorname{Lift}_K(w)$ with
$\operatorname{Lift}_{\mathrm{FH}}(\mathcal S,i_{\mathrm{FH}})$.

The terminal-even subbranch $K=u$ must be retained explicitly. By `AOP-R27`,
if $\ell_{\mathrm{even}}=n-\lceil u\lambda_3\rceil\ge1$, then

```math
e_{\mathrm{FH}}=(2^{\ell_{\mathrm{even}}}-1)x_{\min}.
```

Its complementary affine remainder is zero, so only the non-strict upper
bound is available without an equality-case argument. On a closest row this
subbranch cannot be proper, and the strict $K<u$ bound always applies.

The theorem must retain all of:

1. first positive coefficient crossing;
2. rooting at the global minimum;
3. the actual affine numerator and least positive representative;
4. the complementary positive return segment; and
5. endpoint-cylinder data when the endpoint is a local minimum.

### AOP-03/D2 — Mechanical-Defect Reduction

$[\mathrm O]$ Use `AOP-R21.7` to prove that every possible small-lift
exception has bounded or explicitly controlled weighted delay

```math
\sum_{j=1}^Kq_j(1-2^{-d_j}).
\tag{AOP-03.3}
```

The target is a finite-description theorem around the mechanical first-hit
word, not an unrestricted word census. A strong discharge either forces the
mechanical word by the $1/12$ gap or gives a quantified sparse-delay family
to which CRT or complementary-return arithmetic applies.

## 6. P0 — Full Coefficient-First Return

### AOP-03/D3 — Zero-Lift First-Return Exclusion

$[\mathrm O]$ On the primitive language

```math
t-\lambda_3K(t)\le0\quad(0<t<n),
\qquad
n-u\lambda_3>0,
\tag{AOP-03.4}
```

prove that exact zero displacement is impossible under positive integral
closure. Closest-row record denominators enter this branch by `AOP-R22`.

A valid discharge must use a first-return language restriction, an ordered
numerator theorem, or a genuinely proper contained return object. Rewriting
$D\mid\rho$ or the full recurrence product is insufficient.

## 7. P1 — Bounded-Block Adversarial Theory

### AOP-03/D4 — Fixed-Block $\mathsf A/\mathsf B$ Exclusion

$[\mathrm O]$ Extend `AOP-R23` from the two-block word to every fixed cyclic
block count $s$:

```math
\boxed{
\forall s\ge2\ \exists U_s\ \forall u\ge U_s:
\quad
\#\operatorname{Blocks}_{\mathsf A/\mathsf B}\le s
\Longrightarrow
\text{nonintegral}.}
\tag{AOP-03.5}
```

The first unresolved case is three blocks. Use the prior AB gap-vector and
mechanical-root formalism where possible; do not duplicate `AB-R4`--`AB-R8`.
The exact projective and adjacent-swap laws in `AOP-R24` are available.
The optimizer matching gate itself is already compressed by `AOP-R25` to the
transition-block count $\tau_{\mathrm{tr}}$; detailed necklace enumeration adds no information to
that gate.

### AOP-03/D5 — Growing Alternation Complexity

$[\mathrm O]$ Convert a quantitative maximum-block estimate into an actual
complexity lower bound. The target form is

```math
\max\{\text{homogeneous block length}\}=O(\log u)
\Longrightarrow
\#\operatorname{Blocks}_{\mathsf A/\mathsf B}
=\Omega\left(\frac{u}{\log u}\right).
\tag{AOP-03.6}
```

The implication is elementary; the open content is the first bound under
integer closure. No such theorem is presently claimed.

## 8. P1 — Conditional Growing-Window Cylinders

### AOP-03/D6 — Ordered Window At Demand Scale

$[\mathrm O]$ Only after a first-hit or bounded-block reduction, define an
ordered window whose modulus or relational state count reaches the necessary
scale from `AOP-R19.7`. For upper convergents this requires at least a
logarithmic radius when moduli grow exponentially.

The scale-aware loss `AOP-R26.2` must be included before attributing any
gain to distinct cylinder assignment.

The window must remain shorter than full recurrence reconstruction and must
produce a new incompatibility. A construction that merely converges to the
closure equation is parked by `AOP-R20`.

## 9. Active Debts

| ID | Priority | Exact debt | Discharge condition |
|---|---|---|---|
| AOP-03/D1 | P0 | Proper first-hit tiny lift | Prove AOP-03.2 or classify a strictly smaller exceptional language. |
| AOP-03/D2 | P0 | Mechanical-defect reduction | Force the mechanical word or a controlled sparse-delay family. |
| AOP-03/D3 | P0 | Full coefficient first return | Exclude zero displacement on AOP-03.4. |
| AOP-03/D4 | P1 | Fixed-block exclusion | Prove AOP-03.5, beginning with three blocks. |
| AOP-03/D5 | P1 | Growing actual complexity | Prove a maximum-block or alternation lower bound under integer closure. |
| AOP-03/D6 | P1 conditional | Growing ordered window | Add coercive relational information at the AOP-R19 demand scale without reconstructing full closure. |

## 10. Immediate Work Order

1. Formalize the `AOP-R21` small-lift target on the canonical first-hit
   language, with record rows and $\varepsilon_{n,u}\ge1$ rows routed by
   `AOP-R22`, and split $K<u$ from the terminal-even $K=u$ subbranch before
   any enumeration.
2. Derive the exact lift change under one delayed odd step and under a local
   $01\leftrightarrow10$ exchange; use the defect budget to identify the
   smallest adversarial delay classes.
3. Treat the full first-return language separately; do not model it as a
   positive-lift limit.
4. In parallel theory only, derive the three-block $\mathsf A/\mathsf B$
   numerator/divisibility formula using the existing AB gap coordinates.
5. Authorize computation only after one of these steps supplies a precise
   falsification target and a finite canonical domain.

## 11. Computation Gate

No new broad matching, bridge, plateau, gcd, factor, or arbitrary-word census
is authorized by this direction.

A first-hit probe proposal must specify:

1. the exact row set and whether it is proper-first-hit or full-first-return;
2. a canonical generator enforcing every prefix inequality in AOP-03.4;
3. exact $\rho(w)$, $D_K$, least positive lift, $\mathcal M_K$, defect, and
   $\mathcal B_{K;n,u}$;
4. the complementary-return condition being enforced or deliberately left
   as a named unresolved filter;
5. a preregistered falsification, stop, and adversarial-validation rule; and
6. streaming records, checkpoints, heartbeats, detached launch, and a factual
   compute return under repository policy.

The first admissible finite computation should compare the mechanical word
with bounded weighted-delay shells. It must not infer cycle completion from a
small lift alone. A three-block computation, if needed, must test a symbolic
formula or finite exception range rather than sample arbitrary block words.
Any later matching computation must use the `AOP-R25` transition compression
and a declared threshold variable $x_\star$; another random whole-cycle panel is not an
admissible substitute.

## 12. Scope And Novelty Firewall

- `AOP-R19` is a fixed-linear-threshold barrier, not a theorem about the
  unknown actual $x_{\min}$.
- `AOP-R20` is an exact identity, not a closure contradiction.
- `AOP-R21` gives a necessary tiny-lift interval, not its exclusion.
- `AOP-R22` routes record rows; it does not exclude the full-return branch.
- `AOP-R23` proves only the two-block family and an eventual, nonexplicit
  threshold.
- `AOP-R24` supplies identities, not the proposed fixed-block theorem.
- `AOP-R25` compresses the matching input; it does not exclude the optimizer
  language or solve the joint profile--transition optimization.
- `AOP-R26` bounds an independent-relaxation loss; it does not control the
  unknown actual $x_{\min}$ or add recurrence coupling.
- `AOP-R27` classifies the terminal-even branch; it does not exclude it.
- The corrected finite optimizer census does not extrapolate beyond its two
  declared rows.
- No direction or result here proves the Collatz conjecture.

## 13. Governance

This is the only active numbered AOP direction epoch. Directions 01 and 02
are frozen historical provenance. State Packet 12.3 is the current corrected
request-neutral handoff importing `AOP-R19`--`AOP-R27` and this direction's
mathematical interfaces; Packet 12.2 remains frozen at its handoff identity,
and Packet 12.1 remains the frozen pre-Direction-03 predecessor.
