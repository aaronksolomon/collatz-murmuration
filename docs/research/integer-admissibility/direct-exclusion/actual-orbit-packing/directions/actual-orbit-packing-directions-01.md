# Actual-Orbit Packing Directions 01 — First-Hit Cylinder Program

Date: 2026-08-11

Status: frozen and superseded by
[`Actual-Orbit Packing Direction 02`](./actual-orbit-packing-directions-02.md);
historical local direction under IA Direction 10 Route C and debt `IA-10/D3`;
not a proof claim

Governing results:
[`../actual-orbit-packing-results.md`](../actual-orbit-packing-results.md)

Governing ledger:
[`../actual-orbit-packing-work.md`](../actual-orbit-packing-work.md)

Claim audits:
[`first return`](../actual-orbit-packing-proof-audit-2026-08-11.md) and
[`cokernel-corrected follow-up`](../actual-orbit-packing-corrected-followup-proof-audit-2026-08-11.md)

Parent IA direction:
[`IA Direction 10`](../../directions/ia-directions-10.md)

## 1. Objective

Exclude the actual-orbit first-hit/completion object forced by every
hypothetical nonclosest-row positive cycle, or prove a comparably strong
uniform incompatibility from its exact orbit cylinders.

The proved reduction is

```math
\text{nonclosest-row positive cycle}
\Longrightarrow
\begin{cases}
\text{a canonical closest-row first-hit prefix},\\
0<e_{\mathrm{FH}}<
\dfrac{x_{\min}}{3(x_{\min}-5/2)}K,\\
3^{-K}\rho(w)\equiv e_{\mathrm{FH}}\pmod{D_K},\\
\text{an actual positive suffix returning }
x_{\min}+e_{\mathrm{FH}}\text{ to }x_{\min}.
\end{cases}
```

The target is the incompatibility of the small positive integer lift,
first-hit order, exact two--three-adic cylinders, and return completion. The
residue congruence alone is the existing endpoint class and is not a second
cokernel obstruction.

## 2. Status Discipline

- $[\mathrm P]$ means repository-proved under the named hypotheses.
- $[\mathrm C]$ means computer-assisted proved on an exact finite domain.
- $[\mathrm O]$ means an open theorem interface.
- $[\mathrm H]$ means a proposed mechanism or strategic ordering.
- $[\mathrm N]$ means a false, insufficient, or explicitly unproved step.

This direction does not broaden the verified-basin, coprime ground-rung,
least-period, or positive-cycle hypotheses of the governing results.

## 3. Established Spine

1. $[\mathrm P]$ `AOP-R1` identifies positive-gap rank with local-minimum
   count and imports $r_{\mathrm{def}}\ge92$ from the corrected Hercher
   record.
2. $[\mathrm P]$ `AOP-R2`--`AOP-R3` give exact odd-state and local-minimum
   product factorizations with Archimedean packing bounds.
3. $[\mathrm P]$ `AOP-R5`, `AOP-R8`, and `AOP-R9` impose exact valuation,
   mod-$3$, even-run parity, and run-tail profile constraints.
4. $[\mathrm P]$ `AOP-R10` gives the corrected verified-basin and
   ground-rung lower bounds. These are scale constraints, not exclusions.
5. $[\mathrm P]$ `AOP-R11` produces nested actual first-hit segments on
   every integral row below the cycle discrepancy.
6. $[\mathrm P]$ `AOP-R12` gives the closest-row first-hit lift and exact
   completion dichotomy. It does not prove
   $e_{\mathrm{FH}}<D_K$.
7. $[\mathrm P]$ `AOP-R13` places odd-run states and local minima in exact
   triangular and adjacent-excursion two--three-adic cylinders.
8. $[\mathrm P]$ `AOP-R14` converts the cycle-product demand and cylinder
   supply into a deterministic exclusion criterion for each fixed skeleton.
9. $[\mathrm P]$ `AOP-R6` gives exact signed excursion rows, while `AOP-R7`
   expresses the complete closure language by an affine trace. Neither yet
   supplies an independent coercive theorem.

## 4. P0 — Run-Tail Extremizer

### AOP-01/D1 — Exact Profile Optimization

$[\mathrm O]$ Optimize the `AOP-R9.1` envelope over nonincreasing integer
profiles

```math
B_1^{\mathrm{val}}=r_{\mathrm{def}},
\qquad
B_1^{\mathrm{val}}\ge B_2^{\mathrm{val}}\ge\cdots,
\qquad
\sum_{j\ge1}B_j^{\mathrm{val}}=u.
```

The required output is an exact optimizer or a rigorously controlled family
of extremizers, including equality and near-equality structure. A numerical
water-filling picture without integer optimality is insufficient.

The purpose of D1 is adversarial reduction: identify the run profiles that
remain capable of meeting the Archimedean product budget before adding the
finer cylinders.

## 5. P0 — Uniform Cylinder Deficit

### AOP-01/D2 — First-Hit Skeleton Capacity

$[\mathrm O]$ Lift every D1 survivor through the triangular and
adjacent-excursion cylinders of `AOP-R13`. Prove that every
first-hit-cycle-completable skeleton has some $Y>x_{\min}$ for which its
exact capacity violates `AOP-R14.2` or `AOP-R14.3`.

The theorem must be uniform over the surviving skeleton class. Excluding one
fixed skeleton, or a finite list without a proved reduction to that list,
does not discharge D2.

This is the principal interaction proposed by the corrected theory return:

```math
\boxed{
\text{Archimedean product demand}
\quad\text{versus}\quad
\text{two--three-adic actual-orbit capacity}.}
```

## 6. P0 — First-Hit Completion Exclusion

### AOP-01/D3 — Small-Lift Return Incompatibility

$[\mathrm O]$ Prove that no proper closest-row first-hit prefix satisfying
`AOP-R12` can be completed by a positive suffix returning
$x_{\min}+e_{\mathrm{FH}}$ to $x_{\min}$.

The proof must use the actual integer lift and first-hit/completion structure,
not merely the congruence class
$3^{-K}\rho(w)\pmod{D_K}$. In particular, this direction does not assume

```math
e_{\mathrm{FH}}<D_K.
```

A theorem excluding only the zero-lift/full-period branch is incomplete;
both the closest-row first-return core and the proper positive-lift branch
must be accounted for, either here or by a separately proved closest-row
theorem.

## 7. P1 — Exact Neutral Receiver

### AOP-01/D4 — OAC-Compatible Proper Subobject

$[\mathrm O]$ If D2 or D3 exposes an exact neutral proper subobject, prove
that it is legally contained and satisfies the hypotheses of the retained
OAC rung-descent machinery. OAC is a receiver, not a source of the missing
object.

A small lift, short cylinder, signed excursion block, or modular cancellation
does not by itself supply an OAC filter. Exact neutrality, order containment,
and decoder compatibility must all be proved.

## 8. P1 — Excursion-Chain Rigidity

### AOP-01/D5 — Signed Segment Cancellation

$[\mathrm O]$ Use the exact excursion rows `AOP-R6`, the local-minimum floor,
and the packing/cylinder constraints to prove one of:

1. a proper cycle-like subchain with a valid integer return;
2. a quantitative violation of `AOP-R8`, `AOP-R9`, or `AOP-R14`; or
3. a direct impossibility for the signed excursion-error sum.

Order or sign changes alone are insufficient. The conclusion must preserve
the arithmetic and completion hypotheses needed for a genuine contradiction.

## 9. P2 — Secondary Whole-Language Trace

### AOP-01/D6 — New Trace Coercivity

$[\mathrm O]$ Refine `AOP-R7` or the first-hit language into a decomposition
whose target coefficient has a proved sign, valuation, vanishing, or strict
imbalance not equivalent to character orthogonality for the existing zero
fiber.

Candidate objects include a first-hit enumerator restricted by actual
cycle-completability. A repackaging of the same closure count does not pass
the gate. Generic whole-language determinant and representation programs
remain IA Direction 10 Route A unless they use essential AOP first-hit or
actual-orbit structure.

## 10. Active Debts

| ID | Priority | Exact debt | Discharge condition |
|---|---|---|---|
| AOP-01/D1 | P0 | Run-tail extremizer | Prove the exact integer optimizer or controlled extremizer family for `AOP-R9.1`. |
| AOP-01/D2 | P0 | Uniform cylinder deficit | Violate `AOP-R14.2` or `AOP-R14.3` uniformly on every first-hit-cycle-completable survivor. |
| AOP-01/D3 | P0 | First-hit completion | Exclude both the proper positive-lift return branch and the closest-row first-return branch. |
| AOP-01/D4 | P1 | Exact neutral receiver | Convert a proved AOP obstruction into a legally contained neutral OAC subobject when available. |
| AOP-01/D5 | P1 | Excursion-chain rigidity | Turn signed excursion structure into an arithmetic contradiction or valid smaller return object. |
| AOP-01/D6 | P2 | Trace coercivity | Prove a new coefficient/sign/valuation theorem beyond the existing zero-fiber encoding. |

## 11. Immediate Work Order

1. Solve or sharply reduce D1 before any broad cylinder enumeration.
2. Construct the exact D1-survivor cylinder capacities and attack D2.
3. In parallel at theorem level, formulate D3 using the integer lift
   $e_{\mathrm{FH}}$ rather than a least-residue assumption.
4. Invoke D4 only after exact neutrality and legal containment are present.
5. Pursue D5 as a parallel secondary route if it retains the full arithmetic
   completion data.
6. Keep D6 secondary unless it produces a genuinely new coercive theorem.

## 12. Computation Gate

No broad legal-bridge or exponent-skeleton census is authorized by this
direction. A new computation requires a precise D1--D3 falsification target,
an exact domain, and the repository's streaming/checkpoint protocol.

The existing `AOP-R10` decimal check and `AOP-R13` local-cylinder regression
verify formulas only; they do not select a proof route or count as evidence
for a uniform deficit.

### 12.1 First Compute Round

For preregistered integer triples $(x_{\min},u,r)$, enumerate every
nonincreasing integer profile

```math
B_1=r,
\qquad
B_1\ge B_2\ge\cdots\ge0,
\qquad
\sum_jB_j=u,
```

and maximize the profile term in `AOP-R9.1`. Comparisons must use exact
integer/rational arithmetic; floating-point logarithms are diagnostic only.
Retain every maximizer and tie, a predeclared near-extremal band, run
multiplicities $m_k^{\mathrm{run}}=B_k-B_{k+1}$, and the smallest witness
against any proposed exchange rule.

Use one bounded domain to discover a precise optimizer/exchange conjecture,
freeze that conjecture, then test it on a disjoint larger domain. One exact
maximizer outside the prediction or one wrong-sign legal exchange falsifies
it. Finite agreement suggests a proof target but is not a theorem.

### 12.2 Conditional Next Step

The outcome determines the next direction update:

- a counterprofile triggers theorem revision around the smallest witness;
- a controlled extremizer family may advance to the `AOP-R13.5` triangular
  cylinder envelope; and
- ordered `AOP-R14` skeleton-capacity work requires a separate finite
  reduction and explicit adoption.

Do not escalate automatically to unrestricted bridge or excursion-skeleton
enumeration.

### 12.3 Artifact And Authorization Boundary

The tool must stream maxima, ties, near-extremizers, counterexamples, domain
counters, and restart metadata to durable `working_data/` artifacts, run
detached under `screen`, and produce one operational manifest plus one
factual compute return. This specification does not launch a probe; a run
requires a separate request fixing the domain and falsification target.

## 13. Scope And Novelty Firewall

- The cyclic-cokernel theorem applies only to transfer-compatible additive
  observables; AOP uses actual state order, absolute size, prefix first-hit
  structure, and neighboring-excursion cylinders.
- `AOP-R12.4` supplies a congruent integer lift, not a least positive residue.
- `AOP-R14` excludes a skeleton only after a violating $Y$ is found; no
  uniform $Y$ or deficit is proved.
- The run-tail and triangular-cylinder optimizations are not themselves
  positive-cycle exclusions.
- The affine trace is presently an exact encoding of the old closure fiber.
- Generic norm/product-formula work belongs to IA Direction 10 Route B, not
  this local AOP program.
- No result or direction here proves the Collatz conjecture.

## 14. Governance

This is the only active numbered AOP direction epoch. It promotes the
still-valid strategy preserved in the two theory snapshots and reconciled in
the work ledger. Packet 12 remains frozen; these post-packet theorems and
directions are not retroactively inserted into it.

A material change in the local proof architecture creates
`actual-orbit-packing-directions-02.md` and freezes this file. IA Direction 10
continues to govern the other program-wide route classes.

## 15. D2 Hybrid Plateau--Cylinder Addendum

Added 2026-08-11. This append-only addendum refines `AOP-01/D2`; it does not
alter the status of any proved result or authorize a computation.

### 15.1 Exact Interface

For a completed least-period coprime positive-$D$ excursion skeleton
$\mathcal S$, let $L_{\mathcal S}$ be its canonical bridge and put

```math
K_{\mathcal S}
:=
\operatorname{plat}_{\mathrm K}(L_{\mathcal S}).
```

The same completed object has two exact descriptions that D2 must now use
together:

1. `IA-R3.35` recovers the actual positive odd orbit from the primitive
   repayment of the Knight-ordered bridge profile and relates the boundary
   repayment to it by

   ```math
   \boldsymbol\beta^{(2)}[Q_{L_{\mathcal S}}^{\mathrm K}]
   =
   (X-1)
   \boldsymbol\beta^{(2)}[\mathcal V_{L_{\mathcal S}}]
   \pmod{P_2}.
   ```

2. `IA-R3.36` partitions Knight order at the
   $K_{\mathcal S}$ occupied boundary sources. Its zero-source gaps force
   geometric $3$-adic repayment growth and the finite plateau inequality

   ```math
   3^{\lceil u/K_{\mathcal S}\rceil-1}
   <
   \frac{2}{3(1-2^{-\varepsilon_{n,u}})}
   \left(
   (K_{\mathcal S}+1)2^{K_{\mathcal S}-2}
   -K_{\mathcal S}
   \right).
   ```

3. `AOP-R13` places the recovered actual orbit entries in exact triangular
   and adjacent-excursion two--three-adic cylinders, and `AOP-R14` bounds
   how many such entries can fit below a threshold $Y$.

Thus the Knight-order repayment chain and the temporal actual-orbit cylinder
packing constrain the same integer orbit. They are not to be treated as
independent filters once a full skeleton and its canonical bridge have been
fixed.

### 15.2 Refined D2 Target

$[\mathrm O]$ Prove that every first-hit-cycle-completable coprime skeleton
surviving D1 has some threshold $Y>x_{\min}$ or some Knight zero-source gap
for which the repayment growth forced by `IA-R3.35`--`IA-R3.36` is
incompatible with the exact `AOP-R13` cylinders. The incompatibility must
yield at least one of:

1. a violation of `AOP-R14.2` for the local-minimum cylinders;
2. a violation of `AOP-R14.3` for the full odd-state cylinders; or
3. a direct impossibility for the positive integral repayment chain attached
   to the completed skeleton.

Equivalently, the desired uniform implication is

```math
\boxed{
\begin{aligned}
&\text{first-hit-cycle-completable coprime skeleton}
\\
&\quad\Longrightarrow
\text{Knight repayment-gap demand}
+
\text{actual-orbit cylinder demand}
\\
&\quad\Longrightarrow
\text{capacity deficit or repayment impossibility}.
\end{aligned}}
```

A proof that merely checks the finite plateau inequality and `AOP-R14`
separately does not discharge this target. The required new content is a
uniform compatibility theorem using the identification of the repayment
profile with the actual orbit.

### 15.3 Scope And Work-Order Consequences

- This interface applies only after a proper first-hit prefix has been
  completed to a least-period coprime positive-$D$ skeleton. The manuscript
  plateau bound does not apply directly to the nonreturning prefix in
  `AOP-R12`.
- The temporal defect rank $r_{\mathrm{def}}$ and the Knight plateau count
  $K_{\mathcal S}$ remain distinct. No unproved comparison between them is
  imported.
- D1 still optimizes the run-tail profile first. Before the D2 capacity
  calculation, each controlled D1 survivor must be enriched by the ordered
  odd/even excursion data, its canonical bridge, its Knight boundary-source
  set, and its zero-source gap vector.
- Low-$K_{\mathcal S}$ skeletons may be rejected immediately by the finite
  plateau inequality, but this preprocessing is not the hybrid theorem.
- Any computational audit of this interface remains subject to Section 12:
  it requires a separate preregistration, a precise falsification target,
  streaming durable output, and explicit launch authorization.
