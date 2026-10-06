# Integer Admissibility Directions 14.6 — Abstract Determinant-Carry Game

Date: 2026-09-03

Status: frozen 2026-09-03 after the prime-window worst-case reset; `CG-0`
completed and the local `CG-1` audit recorded; composite carry continuation
preserved but inactive

Successor:
[IA Direction 15](./ia-directions-15.md)

Frozen predecessor:
[IA Direction 14.5](./ia-directions-14.5.md)

Active compute companion:
[IA14.6-CDIR-14](../compute-directions/IA14.6-CDIR-14.md)

Strategy reconciliation:
[IA 14.5 boundary--factor carry game review](../IA14.5-carry-game-review.md)

Promoted theorem basis:
[XRS-R33--XRS-R43](../cross-row-structure/cross-row-structure-results.md),
[EIS-R35--EIS-R36](../endpoint-image-tractability/endpoint-image-results.md),
and
[RWZ-R20 and RWZ-R29--RWZ-R34](../root-word-zero-exclusion/root-word-zero-exclusion-results.md).

Maintained heuristic boundary:
[IA structural principles and heuristics](../ia-structural-heuristics.md).

## 1. Reconciliation Decision

Direction 14.5 established an exact coupled-slack game but its complete
traversal is an endpoint-membership oracle. The completed SG-1 panel was
mixed and matched false-hard controls erased its raw zero separation.
Subsequent theory now fixes the next boundary.

1. XRS-R35--XRS-R37 give exact path envelopes, the no-middle target
   threshold, determinant-phase dynamics, and finite-leaf rejection.
2. XRS-R40 identifies the joint determinant-factor lift digit, its exact
   capacity, and its boundary cocycle.
3. XRS-R41 disproves the unconditional claim that subdeterminant width forces
   near reconstruction or a supercritical realized edge. Its counterfamily
   has quotient $x=1$, so an actual-cycle-window strengthening remains open.
4. XRS-R42 rules out uniformly bounded all-target homomorphic phase
   quotients, but not a policy specialized to the fixed target zero.
5. XRS-R43 rules out strict two-root contraction from marginal congruence and
   range data alone.

The active architecture is therefore an overflow-or-alias dichotomy for a
*sound abstract determinant carry*. The exact carry is used first only as an
oracle ceiling. It becomes a proper policy coordinate only after a
nonreconstructive abstraction and sound update law are proved.

## 2. Exact Carry Test

Let $C$ be a positive-width boundary carrier at modulus $M=2^b3^c$, target
$a$, and normalized width $W$. Fix coprime $Q,R>1$ with $QR\mid D$ and put

```math
\phi_Q:=\operatorname{TgtPhase}_Q(C,M;a).
\tag{IA-14.6.1}
```

When $\phi_Q\le W$, define the direction-local overflow margin

```math
\operatorname{LiftGap}_{Q,R}(C)
:=
\operatorname{PhaseLift}_{Q,R}(C,M;a)
-
\operatorname{LiftCap}_Q(W,\phi_Q).
\tag{IA-14.6.2}
```

Under $W<QR$, XRS-R40 gives the exact rejection alternative

```math
\boxed{
\phi_Q>W
\quad\text{or}\quad
\operatorname{LiftGap}_{Q,R}(C)>0.}
\tag{IA-14.6.3}
```

For $QR=D$, exact
$(\phi_Q,\operatorname{PhaseLift}_{Q,R}(C,M;a))$ is the exact full-$D$ phase.
Equation (IA-14.6.3) is therefore an oracle certificate unless the carry
comparison follows from a strictly coarser observable state.

## 3. Sound Abstract-Carry State

Let the observable state value be

```math
\sigma:=\mathsf S(C,M,a).
```

For a declared row, target domain, and factor split, define the exact semantic
carry class

```math
\operatorname{LiftClass}_{\mathsf S}(\sigma;Q,R)
:=
\left\{
\operatorname{PhaseLift}_{Q,R}(\widetilde C,\widetilde M;a):
\mathsf S(\widetilde C,\widetilde M,a)=\sigma
\right\}
\tag{IA-14.6.4}
```

A candidate abstraction supplies a computable set
$\operatorname{LiftSet}_{\mathsf S}$ satisfying

```math
\operatorname{PhaseLift}_{Q,R}(C,M;a)
\in
\operatorname{LiftClass}_{\mathsf S}(\sigma;Q,R)
\subseteq
\operatorname{LiftSet}_{\mathsf S}(\sigma;Q,R)
\subseteq\{0,\ldots,R-1\}.
\tag{IA-14.6.5}
```

The state may use declared structural control types and unbounded numerical
registers such as $D,M,W,\phi_Q$ and the actual-cycle query interval. It may
not use the exact full-$D$ phase, complete endpoint-address set, endpoint
word, carrier identity, or an equivalent decoder.

For an action $\alpha$ and observed child state $\sigma'$, define the exact
observation-conditioned successor set

```math
\begin{aligned}
&\operatorname{LiftPost}_{\mathsf S,\alpha}
(\sigma,\sigma';Q,R)\\
&\quad:=
\left\{
\left[
s^{-1}
\left(k-\operatorname{PhaseWrap}_Q(\widetilde C,\widetilde C')\right)
\right]_R:
\begin{array}{l}
\widetilde C\xrightarrow{\alpha,s}\widetilde C',\\
\mathsf S(\widetilde C,\widetilde M,a)=\sigma,\\
\mathsf S(\widetilde C',s\widetilde M,a)=\sigma',\\
k=\operatorname{PhaseLift}_{Q,R}(\widetilde C,\widetilde M;a)
\end{array}
\right\}.
\end{aligned}
\tag{IA-14.6.6}
```

A computable abstract transformer may return an observable hull
$\widehat{\operatorname{LiftPost}}_{\mathsf S,\alpha}$, but soundness requires

```math
\operatorname{LiftPost}_{\mathsf S,\alpha}(\sigma,\sigma';Q,R)
\subseteq
\widehat{\operatorname{LiftPost}}_{\mathsf S,\alpha}
(\sigma,\sigma';Q,R)
\subseteq
\operatorname{LiftSet}_{\mathsf S}(\sigma';Q,R).
\tag{IA-14.6.7}
```

The transformer may therefore eliminate parent values ruled out by the
observed child. Requiring the unconditioned affine image of every parent-set
value to survive is a stricter *forward-hull* subclass, not general abstract
soundness. A collapse proved only for that subclass is not a limitation of
all observation-conditioned abstractions. The affine modular image also need
not be an interval; interval or one-sided summaries require an explicit
sound-hull theorem.

For an accumulated observable transcript $\mathsf T_h$ ending in state
$\sigma_h$, define the exact compatible-history projection

```math
\operatorname{LiftHist}_{\mathsf S}(\mathsf T_h;Q,R)
:=
\left\{
\operatorname{PhaseLift}_{Q,R}(\widetilde C_h,\widetilde M_h;a):
\text{a legal hidden history ending at }\widetilde C_h
\text{ realizes }\mathsf T_h
\right\}.
```

A computable transcript belief set must satisfy

```math
\operatorname{LiftHist}_{\mathsf S}(\mathsf T_h;Q,R)
\subseteq
\operatorname{LiftBel}_{\mathsf S}(\mathsf T_h;Q,R)
\subseteq
\operatorname{LiftSet}_{\mathsf S}(\sigma_h;Q,R).
```

It must be determined solely by $\mathsf T_h$ and the declared public
registers, without hidden-carrier or full-phase lookup. Thus previous
observations as well as the current child may remove spurious values. At
$W<QR$, the abstract factor test rejects if $\phi_Q>W$ or

```math
\operatorname{LiftBel}_{\mathsf S}(\mathsf T_h;Q,R)
\cap
\left[
0,\operatorname{LiftCap}_Q(W,\phi_Q)
\right]_{\mathbb Z}
=\varnothing.
\tag{IA-14.6.8}
```

A nonempty intersection is an adversarial survivor. If the belief set meets
both sides of the capacity boundary, the transcript preserves a carry alias
rather than deciding overflow. The names $\operatorname{LiftGap}$,
$\operatorname{LiftClass}$, $\operatorname{LiftSet}$,
$\operatorname{LiftPost}$, $\operatorname{LiftHist}$, and
$\operatorname{LiftBel}$ are direction-local, not promoted canonical symbols.

## 4. Game Semantics And Properness

The controller may:

1. refine the legal carrier by an available prefix or suffix action; or
2. test one declared proper coprime factor split.

The adversary chooses every legal child and every abstract carry value still
consistent with (IA-14.6.5)--(IA-14.6.8). A branch dies only through a
certified marginal miss or certified carry overflow. An independently empty
actual-window query set is a valid arithmetic terminal, but it is recorded
separately and cannot be counted as evidence for a carry mechanism.

The first epoch treats different coprime splits separately. It does not
assume that a state for $Q\to QR$ supplies a state for a later
$QR\to QRS$ factor enlargement.

Write the accumulated public transcript as

```math
\mathsf T_h
=
(\sigma_0,\alpha_0,\eta_0,\sigma_1,\ldots,
\alpha_{h-1},\eta_{h-1},\sigma_h),
\tag{IA-14.6.9}
```

where $\eta_i$ records every public factor choice, test outcome, and other
declared observation. Let

```math
\operatorname{PhaseSet}(\mathsf T_h)
:=
\left\{
\operatorname{TgtPhase}_D(\widetilde C_h,\widetilde M_h;a):
\text{a legal hidden history ending at }\widetilde C_h
\text{ realizes }\mathsf T_h
\right\}.
\tag{IA-14.6.10}
```

A certificate is proper only when:

- at least three legal variable coordinates remain;
- the target domain is explicitly either phase-only calibration or a
  nonempty actual-cycle query window, and the two are not conflated;
- the factor rule and boundary action use declared observable state;
- before certified rejection, the accumulated transcript has
  $|\operatorname{PhaseSet}(\mathsf T_i)|\ge2$ at every reached stage;
- the accumulated transcript does not reconstruct the complete
  endpoint-address set, endpoint word, carrier identity, or an equivalent
  genealogy decoder; and
- individual non-singleton carry sets do not excuse collective reconstruction:
  intersections of all adaptive factor tests and outcomes are included in
  the transcript audit.

The full-phase oracle is retained as an upper bound on every sound abstract
policy, not counted as a proper solution.

## 5. Active Outcome Tree

### CG-0 — Exact oracle-ceiling audit

On the existing complete calibration input, aggregate duplicate candidate
incidences into distinct carrier--target roots and rebuild the phase-only
carrier graph. The fixed-candidate SG graph is a checksum, not a completeness
oracle for this graph. Compute two values. The full-$D$ oracle value optimizes
a phase-only boundary leaf cover whose carry-relevant leaves satisfy $W<D$
and $\operatorname{TgtPhase}_D>W$. The all-marginal value optimizes over the
strict subclass of covers for which every terminal leaf has a miss modulo at
least one declared proper factor $Q$. Factor choice may vary leafwise in this
oracle audit, but every tie must be retained. Record finite-window misses
separately.

| Branch | Discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| CG-0H — oracle headroom | Every distinct false-hard zero carrier has full-$D$ oracle value at least three | Optimal full-$D$ cover DAG, minimum freedom, first misses, and factor visibility | Compare the independently computed all-marginal value through `CG-0Q` or `CG-0C` |
| CG-0M — mixed oracle frontier | Proper and near-reconstructive oracle leaves coexist | Exact carrier classifier, extremal covers, and unresolved query sets | Conditional CG-1 state by class or oracle method-boundary split |
| CG-0R — oracle reconstructive | Some false-hard carrier cannot be covered before zero, one, or two variables remain | Longest survivor, first unavoidable exact-phase dependency, and minimum decoder state | Terminal: no weaker carry abstraction can give a uniform proper policy on the panel |
| CG-0U — traversal ceiling | The preregistered resource ceiling is reached before the exact oracle values close | Completed layers, unresolved frontier, certified value bounds, carrier-growth profile, and largest witnesses | Prove a lossless phase-only quotient or an oracle-graph size bound before another traversal |
| CG-0A — audit failure | Aggregation, partition, phase, factor, or dynamic-programming invariant fails | First complete counterexample and all completed streams | Correct the model before any successor |

Independently record:

| Tag | Discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| `CG-0Q` — marginal feasibility | The all-marginal oracle value is at least three for every false-hard zero root | Optimal all-marginal covers, leafwise factors, selection ties, widths, phases, and freedom | Test an observable dynamic factor-selection theorem; exact post-hoc leaf choice alone is a certificate verifier |
| `CG-0C` — carry-essential value gap | For a determinant with a declared proper split, some root has full-$D$ oracle value at least three but all-marginal oracle value below three | Both exact values, an optimal full-$D$ cover, the best all-marginal cover or infeasibility core, and every split at a forced joint-carry leaf | CG-1 sound carry abstraction; the conclusion is finite oracle carry essentiality at the declared threshold only |
| `CG-0F` — factor-degenerate | No nontrivial coprime factor split exists | Determinant factor type and full-$D$ cover | FD-1 full-$D$/actual-window branch |
| `CG-0G` — envelope overlap | Zero remains inside the matched false-hard occupied-control envelope for the audited oracle-value vector | Complete overlap witness and removed target-bearing roots | This occupied-control oracle-value envelope is not a zero separator on the panel; no conclusion about other finite zero-selective statistics |

No branch establishes scale transfer.

### CG-1 — Abstract-state theorem gate

Before another carry computation, define $\mathsf S$, its factor-selection
rule, and $\operatorname{LiftSet}_{\mathsf S}$.

| Branch | Discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| CG-1S — sound abstraction | Equations (IA-14.6.5)--(IA-14.6.8), observation-conditioned transport, and transcript-level nonreconstruction are proved | State definition, conditioned transformer or sound hull, transcript information boundary, factor rule | CG-2 finite abstract policy |
| CG-1X — symbolic alias | Scalable hidden histories share the declared public transcript or abstract belief state but have opposite overflow signs or divergent hard children | Alias family, common transcript, opposite signs, future-language witness, and freedom bound | Method-limit theorem for the declared state class |
| CG-1F — abstraction collapse | Every sound observation-conditioned realization of the declared class forces exact carry, full phase, carrier key, or address tree | First forced refinement, reconstruction equivalence, and excluded state class | Terminal noncompression conclusion for the declared class; a forward-hull-only collapse is narrower |

### CG-2 — Finite abstract policy

Run the proved state on the calibration graph, preserving both the optimal
controller policy and the worst abstract survivor.

| Branch | Discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| CG-2P — proper overflow | The abstract controller rejects every declared zero query with at least three variables remaining | Policy DAG, carry sets, factor choices, minimum freedom, and proof obligations | CG-3 scale-transfer theorem |
| CG-2X — carry alias | One reachable public transcript or abstract belief state supports both signs of the exact overflow margin | Minimal paired histories, common transcript, and divergent transitions | Scalable alias extraction or exact behavioral-quotient audit |
| CG-2N — non-firing survivor | A sound transcript-proper abstraction leaves some declared query alive under every allowed controller policy, without requiring an opposite-sign alias or control overlap | Worst survivor path or DAG, transcript states, persistent belief sets, factor tests, minimum freedom, and terminal horizon | `CG-2B` if a repeated declared survivor type is present; otherwise terminal finite failure of the declared policy class |
| CG-2M — mixed | Proper overflow and alias, non-firing, or reconstructive classes coexist | Exact classifier and extremal representatives from every realized class | Conditional theorem or class-indexed counterfamily |
| CG-2R — transcript reconstruction | Success requires the accumulated policy transcript to determine exact full-$D$ phase or complete genealogy, even if no individual carry set is singleton | Earliest reconstructing transcript, compatible-phase intersections, and equivalent decoder | Terminal method boundary |
| CG-2G — envelope overlap | The tested abstract-policy value vector does not separate zero from matched false-hard controls | Complete overlap witness | The tested vector is not a zero separator; no broader zero-selectivity conclusion |
| CG-2A — audit failure | Any soundness, nesting, factor, transition, or policy invariant fails | First complete failure witness | Correct the state; no scale phase |

### CG-3 — Actual-window scale transfer

No held-out row compute opens from finite success alone. A row-family theorem
must first provide a nonempty actual-cycle query window and either a
row-uniform abstract policy inequality or a scalable fixed-zero carry alias.
Only then may a held-out computation test its declared onset and failure
boundary.

### FD-1 — Factor-poor/full-$D$ rigidity

Prime determinants, prime-power determinants without a coprime split,
persistent $W\ge QR$, and CG-0F route here. The remaining theory question is an actual-window version
of critical-edge or full-cylinder rigidity. XRS-R41 closes the corresponding
unconditional carrier statement, so the quotient-window hypothesis must
enter the theorem explicitly.

### TR-1 — Deferred two-root lane

Two-root computation remains closed until a carrier-observable root selector
and nonreconstructive prefix-image bound are proved. XRS-R43 rules out using
marginal congruence and interval data alone.

## 6. Active Debts

| ID | Debt | Exact discharge |
|---|---|---|
| IA-14.6/O0 | Exact oracle ceiling | Complete both full-$D$ and all-marginal CG-0 values with distinct carrier--target roots, phase-only terminals, controls, and retained-freedom values |
| IA-14.6/A0 | Abstract carry definition | State $\mathsf S$ and observation-conditioned carry semantics satisfying (IA-14.6.4)--(IA-14.6.7) |
| IA-14.6/A1 | Observable factor rule | Select proper $Q,R$ from row/carrier data without exact full phase or endpoint identity |
| IA-14.6/A2 | Overflow decision | Prove (IA-14.6.8) from the transcript belief state, construct an opposite-sign alias, or preserve a non-firing survivor |
| IA-14.6/A3 | Information properness | Prove that every pre-rejection accumulated transcript leaves at least two compatible full-$D$ phases and does not reconstruct endpoint addresses, word identity, carrier identity, or an equivalent genealogy |
| IA-14.6/Z0 | Fixed-zero actual window | Produce a nonempty actual-cycle query family or a scalable fixed-zero window-preserving alias |
| IA-14.6/F0 | Factor-poor branch | Supply an actual-window full-$D$/critical-edge theorem or a counterfamily |
| IA-14.6/S0 | Scale transfer | Prove a row-uniform policy, finite structural type, or scalable behavioral noncompression family |
| IA-14.6/T0 | Two-root selector | Observable root choice plus lossy synchronized-prefix image bound; deferred |

## 7. Work Order And Stops

1. Preregister and run CG-0 only after separate user authorization.
2. If CG-0R fires, stop the carry-policy lane on the calibration panel.
3. If CG-0H or CG-0M leaves headroom, discharge the observable marginal
   selector gate `IA-14.6/A1` or prove or refute one declared abstract state
   before CG-2.
4. Do not infer compression from exact carry annotation or a singleton carry
   state.
5. Do not open a larger-row SG game, actual-window probe, or two-root search
   without the corresponding theorem gate.
6. A prime or factor-poor determinant is a required branch, not an exception
   to a universal strategy.

Direction 14.6 claims no positive-cycle exclusion, actual-window policy,
fixed-zero noncompression theorem, scale onset, or generic computational
hardness.
