# Actual-Orbit Packing Directions 02 — Counterfactual Cylinder And First-Hit Lift Program

Date: 2026-08-12

Status: active local direction under IA Direction 10 Route C and debt
`IA-10/D3`; supersedes Direction 01; not a proof claim

Governing results:
[`../actual-orbit-packing-results.md`](../actual-orbit-packing-results.md)

Governing ledger:
[`../actual-orbit-packing-work.md`](../actual-orbit-packing-work.md)

Latest claim audit:
[`D1--D2 synthesis audit`](../actual-orbit-packing-d1-d2-synthesis-proof-audit-2026-08-12.md)

Predecessor:
[`Direction 01`](./actual-orbit-packing-directions-01.md), frozen

Parent IA direction:
[`IA Direction 10`](../../directions/ia-directions-10.md)

## 1. Objective

Exclude every ordered excursion skeleton compatible with a hypothetical
nontrivial positive cycle by combining:

```math
\boxed{
\text{exact D1 row/profile envelope}
\longrightarrow
\text{counterfactual actual-state cylinder matching}
\longrightarrow
\text{proper first-hit CRT lift or closest-row first-return analysis}.}
```

Exact fixed-row closure is the terminal condition being excluded. It is not
an admission requirement for applying necessary actual-state cylinders to a
fixed ordered skeleton.

## 2. Status Discipline

- $[\mathrm P]$ means repository-proved under the named hypotheses.
- $[\mathrm C]$ means computer-assisted proved on an exact finite domain.
- $[\mathrm O]$ means an open theorem interface.
- $[\mathrm H]$ means a proposed mechanism or strategic ordering.
- $[\mathrm N]$ means false, insufficient, parked, or explicitly unproved.

This direction does not broaden the common least-period, positivity,
coprimality, verified-basin, or ground-rung hypotheses.

## 3. Established Spine

1. $[\mathrm P]$ `AOP-R1`--`AOP-R10` give the positive-gap rank, exact
   odd-state and local-minimum products, valuation/run-tail constraints, and
   verified-basin/ground-rung lower bounds.
2. $[\mathrm P]$ `AOP-R11`--`AOP-R12` give the canonical closest-row
   first-hit prefix, its small positive displacement on the proper branch,
   and the return-completion dichotomy.
3. $[\mathrm P]$ `AOP-R13`--`AOP-R14` give exact triangular and
   adjacent-excursion cylinders and a deterministic aggregate capacity test
   for a fixed skeleton.
4. $[\mathrm P]$ `AOP-R15` solves the D1 logarithmic run-tail optimization as
   a weighted Ferrers-ideal problem. Every one-box local maximum is global,
   the front-loaded profile has an exact boundary-weight criterion, and for
   $x_{\min}\ge6u$ the all-rank optimizer is

   ```math
   B^\star=(\min\{u,z\},u-\min\{u,z\}).
   ```

5. $[\mathrm P]$ `AOP-R16` moves the exact adjacent cylinders into a finite
   injective maximum-weight matching problem. A matching deficit excludes a
   skeleton without first finding $D\mid\rho$.
6. $[\mathrm P]$ `AOP-R17` makes the proper first-hit endpoint a local minimum
   under its explicit $K$ threshold and combines the prefix residue with the
   two endpoint cylinders into one least-positive CRT lift.
7. $[\mathrm P]$ `AOP-R18` identifies $(1,1)$ as the unique homogeneous
   excursion and compresses consecutive homogeneous blocks into exact
   $4^h$/$3^h$ endpoint cylinders.
8. $[\mathrm P]$ `AOP-R6` and `AOP-R7` retain the exact excursion recurrence
   and whole-language affine trace. Neither currently supplies an independent
   terminal contradiction.

## 4. Closed And Parked Direction-01 Work

### 4.1 D1 optimization is closed

`AOP-R15` discharges the former optimizer debt. Exhaustive profile enumeration
is no longer a primary research activity. The remaining D1 question is only
whether the exact optimized envelope eliminates a declared row.

The theorem does not itself improve the registered global period floor: at
the first surviving upper-convergent row, the optimized right side retains a
factor of approximately $18.6$ of slack.

### 4.2 Standalone Knight plateau optimization is parked

The finite `IA-R3.36` plateau inequality remains a valid preprocessing gate.
Across the AOP audits it rejected no nonzero actual-scale validation bridge.
This finite observation is not a noncoercivity theorem, but no further
standalone plateau search is active. Knight plateau information re-enters only
through a proved coupling to actual integer spacing or repayment.

### 4.3 Gcd-deficit descent is parked

The score

```math
d_{\mathcal S}
=\frac{D}{\gcd(D,Q_{L_{\mathcal S}}^{\mathrm K}(\gamma))}
```

is the historical fixed-row admissibility deficit. AOP Audit 02 and the older
central-bridge, factor-shell, factor-conditioned, and cap-tower panels found
row-dependent proper-factor absorption but no monotone full-$D$ descent.
No further gcd or proper-factor search is active absent a new theorem that
lifts projected closure to the same recovered actual orbit.

## 5. P0 — Counterfactual Cylinder Matching

### AOP-02/D1 — Uniform Matching Deficit

$[\mathrm O]$ For every primitive ordered skeleton surviving the applicable
row and `AOP-R15` profile envelope, prove

```math
\boxed{
\operatorname{MatchCap}_{x_{\min}}(\mathcal S)
<\log\Lambda_{n,u}}
```

or reduce the survivors to a rigorously controlled exceptional family.

The matching uses the exact `AOP-R13.7`--`AOP-R13.9` adjacent cylinders,
absolute lower scale, distinct local minima, and excursion-dependent weights
$1-(2/3)^{K_i^{\mathrm{odd}}}$. It is stronger than counting cylinder slots
below one threshold.

The target is counterfactual: if the skeleton completed positively, its local
minima would furnish a feasible matching whose weight equals
$\log\Lambda_{n,u}$. No observed closure hit is required.

## 6. P0 — Proper First-Hit Lift Exclusion

### AOP-02/D2 — Small Combined CRT Lift

$[\mathrm O]$ On the proper first-hit branch within the `AOP-R17.2`
endpoint-local-minimum range, prove

```math
\boxed{
\operatorname{Lift}_{\mathrm{FH}}(\mathcal S,j)
\ge e_{\max}(K,x_{\min})}
```

for every skeleton surviving D1, or characterize the exact exceptional
first-hit paths with a smaller combined lift.

This target simultaneously retains:

1. the closest-row prefix numerator modulo $D_K$;
2. the two endpoint adjacent cylinders;
3. the strict first-hit path condition;
4. the global least-state scale; and
5. eventual completion into the original cyclic skeleton.

A small residue without the path and completion conditions is not a survivor.

## 7. P0 — Combined Completion Disjunction

### AOP-02/D3 — Matching Or Lift Failure

$[\mathrm O]$ Prove for every primitive ordered skeleton satisfying the
cycle hypotheses and D1 envelope that at least one of

```math
\boxed{
\operatorname{MatchCap}_{x_{\min}}(\mathcal S)
<\log\Lambda_{n,u}}
```

or

```math
\boxed{
\operatorname{Lift}_{\mathrm{FH}}(\mathcal S,j)
\ge e_{\max}(K,x_{\min})}
```

holds on the proper first-hit branch.

The two alternatives need not be proved independently or uniformly with the
same intermediate estimate. A decomposition may route skeletons between
them, provided it is exact and covers the full declared class.

## 8. P0 — Closest-Row First-Return Branch

### AOP-02/D4 — Zero-Displacement Full-Period Exclusion

$[\mathrm O]$ Exclude the branch

```math
N=n,
\qquad
e_{\mathrm{FH}}=0,
```

which is outside the positive-lift conclusion of `AOP-R17`. A discharge may
use:

1. a full-cycle `AOP-R16` matching deficit;
2. a first-return legal-language identity with a genuinely new coercive
   coefficient theorem; or
3. production of a legally contained exact neutral object satisfying the OAC
   descent hypotheses.

Encoding the existing fixed-row zero fiber again is insufficient.

## 9. P1 — Homogeneous-Block Compression

### AOP-02/D5 — Block-Compressed Matching Or Lift Bound

$[\mathrm O]$ Use `AOP-R18` to aggregate long $(1,1)$ blocks before solving
or bounding `AOP-R16` and `AOP-R17`. If
$p_{\ne(1,1)}$ is small, the target is a finite forced-node system with exact
$4^h$/$3^h$ endpoint divisibility and a bound depending primarily on
$p_{\ne(1,1)}$, not on the full excursion count.

This is an actual-excursion block structure. It is not identified with the
Knight plateau count or its zero-source gaps.

## 10. P1 — Exact Neutral Receiver

### AOP-02/D6 — OAC-Compatible Proper Subobject

$[\mathrm O]$ If D1--D5 produce an exact proper neutral interval, upper
filter, or return object, prove legal containment and all OAC decoder
hypotheses. OAC remains a receiver; small defect, projected factor-zero, or
cylinder collision alone does not produce its input.

## 11. Active Debts

| ID | Priority | Exact debt | Discharge condition |
|---|---|---|---|
| AOP-02/D1 | P0 | Uniform matching deficit | Prove `AOP-R16.3` on every D1 survivor or reduce to a controlled exception class. |
| AOP-02/D2 | P0 | Proper first-hit CRT lift | Exclude every proper first-hit completion by `AOP-R17.7` or characterize all smaller-lift exceptions. |
| AOP-02/D3 | P0 | Combined completion disjunction | Cover every proper-branch skeleton by matching failure or lift failure. |
| AOP-02/D4 | P0 | Closest-row first return | Exclude the full-period zero-displacement branch. |
| AOP-02/D5 | P1 | Homogeneous-block compression | Convert `AOP-R18` into a uniform matching/lift reduction. |
| AOP-02/D6 | P1 | Exact neutral receiver | Produce and legally import an exact proper neutral OAC object. |

## 12. Immediate Work Order

1. Apply the exact `AOP-R15` row/profile envelope before constructing ordered
   skeletons.
2. Develop analytic bounds for `AOP-R16`, using repeated cylinder types and
   `AOP-R18` blocks before any new census.
3. Formulate `AOP-R17` on canonical first-hit paths and retain both endpoint
   cylinders and the completion index $j$.
4. Seek a class decomposition proving `AOP-02/D3` rather than optimizing one
   scalar score across all skeletons.
5. Treat the closest-row first-return branch separately through D4.
6. Invoke OAC only after an exact neutral contained object is produced.

## 13. Computation Gate

No new broad bridge, residue, gcd, factor, or plateau census is authorized by
this direction.

A counterfactual matching computation requires all of:

1. a precise theorem falsification target for `AOP-R16` or `AOP-R17`;
2. rows that pass the applicable AOP row envelope at the declared
   $x_{\min}$ scale;
3. the exact D1 optimizer or a proved reduction to the tested profile class;
4. ordered skeletons with complete excursion and cylinder data;
5. durable streaming/checkpoint artifacts and a disjoint validation panel;
6. explicit launch authorization.

A proper first-hit computation must additionally enforce `AOP-R12.5`, record
the endpoint local-minimum index, and compute the combined CRT class rather
than only a residue or gcd modulo the cyclic determinant.

## 14. Scope And Novelty Firewall

- `AOP-R15` solves an envelope optimization; it is not a cycle exclusion.
- `AOP-R16` is necessary but not sufficient for completion: a feasible
  matching need not obey the excursion recurrence.
- `AOP-R17` is a proper-branch gate and does not cover $e_{\mathrm{FH}}=0$.
- Proper-factor vanishing is not full closure and does not recover an actual
  orbit.
- The finite plateau and gcd histories guide priority but are not
  noncoercivity theorems.
- Homogeneous excursion blocks and Knight plateaus are distinct objects.
- No result or direction here proves the Collatz conjecture.

## 15. Adaptive Compute Program

Status: authorized compute protocol; each later stage is conditional on the
recorded outcome of the preceding stage

The compute program is falsification-first. It does not begin with another
broad closure, plateau, gcd, or factor census. Each probe must certify one of
the exact inequalities in D1--D5, expose a finite counterexample to a proposed
uniform inequality, or return an explicitly bounded unresolved class.

### 15.1 Stage B0 — Matching Fast-Fail Audit

For every preregistered ordered skeleton that passes its exact `AOP-R15`
profile envelope, compute the demand

```math
L:=\log\Lambda_{n,u}
```

and two certified bounds for `AOP-R16`:

```math
G(\mathcal S)
\le
\operatorname{MatchCap}_{x_{\min}}(\mathcal S)
\le
U(\mathcal S).
```

Here $U$ allows every state to choose its least admissible cylinder member
without enforcing distinctness, while $G$ is the best score among a fixed
registered family of explicit injective greedy assignments. Therefore:

```math
U<L
\Longrightarrow
\text{matching exclusion},
```

```math
G\ge L
\Longrightarrow
\text{certified matching survivor}.
```

Only the band $G<L\le U$ proceeds to an exact matching solver. This is the
first speed gate: neither conclusive side requires an optimization solve.
Repeated cylinder types and `AOP-R18` blocks are recorded from the start so
that the ambiguous band can be compressed before Stage B1.

The first discovery domain is exhaustive over every primitive cyclic ordered
excursion skeleton on preregistered small positive-$D$ rows, with
$x_{\min}\ge6u$. It is an implementation and adversarial geometry panel, not
an extrapolation to the verified-basin scale. Discovery outputs freeze before
any disjoint validation domain is selected.

**Falsification targets.** One certified greedy survivor falsifies a uniform
matching-deficit claim on the declared class. One case in which a completed
known orbit violates its computed cylinder membership, bound order, or demand
identity falsifies the implementation. Numerical comparisons inside a
declared uncertainty guard remain unresolved rather than being classified by
sign.

**Stage B0 stopping rule.** If survivors are common, do not scale the census;
classify the cylinder collisions, repeated types, rank defect, and homogeneous
blocks controlling their margins. If upper-bound exclusions dominate and the
ambiguous band is small, implement B1 only on that band. If ambiguity
dominates, improve bounds or compression before adding rows.

### 15.2 Stage B1 — Exact Ambiguous-Band Matching

$[\mathrm O]$ Compute the exact finite `AOP-R16.1` assignment only for frozen
B0 records satisfying $G<L\le U$. Cross-check the solver exhaustively on tiny
instances and with independent feasible-assignment and dual-bound
certificates. Record

```math
\Delta_{\mathrm{match}}
=
\operatorname{MatchCap}_{x_{\min}}(\mathcal S)-L.
```

The sign of this margin, with its numerical certificate, partitions the B0
ambiguous band into matching exclusions and matching survivors.

### 15.3 Stage C0 — Proper First-Hit Fast-Fail Audit

Only matching survivors proceed. For every exact rotation compatible with the
canonical closest-row prefix, enforce `AOP-R12.5`, the `AOP-R17.2` endpoint
threshold, and the endpoint local-minimum index $j$. Then compute the combined
CRT lift and

```math
\Delta_{\mathrm{FH}}
=
\operatorname{Lift}_{\mathrm{FH}}(\mathcal S,j)
-e_{\max}(K,x_{\min}).
```

Nonnegative margin excludes that declared proper first-hit completion.
Rotations failing the path or threshold hypotheses are separated by reason;
they are not counted as lift survivors. The full-period branch
$N=n,e_{\mathrm{FH}}=0$ is routed to D4.

**Stage C0 stopping rule.** If proper-branch survivors remain common, stop and
audit which CRT modulus or path condition is weak. If only a small structured
class remains, freeze it for adversarial validation. If the unresolved mass
moves to the full-period branch, computation has isolated D4 and does not
authorize another proper-branch census.

### 15.4 Stage D — Combined Adversarial Validation

Select a disjoint validation panel only after B0--C0 discovery is summarized.
It must include worst-margin discovery families, clustered and spaced
run-excess arrangements, repeated-cylinder-type designs, long homogeneous
blocks, and fixed-seed random controls. A full record carries the exact D1
margin, matching upper and lower bounds, exact matching margin when required,
first-hit eligibility, lift margin, and terminal unresolved reason.

The round ends after one compact multi-run operational summary and one factual
compute return. The outcome determines the next theoretical question; no
stage automatically authorizes a broader domain.

### 15.5 Required Probe Operations

Every stage must stream accepted rows and worst cases, checkpoint counters and
current domain position, emit heartbeats within a few seconds, and run detached
under `screen`. Discovery and validation seeds and domains are disjoint.
Partial termination must preserve enough state to report exact searched scope.

## 16. Governance

This is the only active numbered AOP direction epoch. Direction 01 is frozen
as historical provenance. Packet 12 remains frozen. A material change to the
local proof architecture creates Direction 03 rather than rewriting this
epoch.
