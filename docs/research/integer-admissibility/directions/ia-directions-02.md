# Integer Admissibility Directions 02 — Repayment/Closure Dichotomy

Date: 2026-07-19

Status: frozen; superseded by
[`ia-directions-03.md`](./ia-directions-03.md)

Supersedes:
[`ia-directions-01.md`](./ia-directions-01.md)

## 1. Objective And Evidence Boundary

The governing objective is full exclusion of nontrivial positive integer
cycles.  The active program is no longer centered on proving additional
bounded-cap theorems.  RBN-R7--RBN-R10 close the sparse arithmetic arm when
every nonzero circuit coefficient is a $3$-adic unit.  The remaining work is
a universal structural reduction, coefficient normalization for circuits
outside that domain, and a closure theorem for the high-complexity branch.

Results files govern every mathematical claim.  This file records only the
accepted program architecture, its current debts, and the immediate work
order.  The complete received theory push and its audited claim register are
preserved in
[`reciprocal-band-norm-work.md`, Entry 5](../reciprocal-band-norm/reciprocal-band-norm-work.md#entry-5-repayment-span-theory-push).
The subsequent A--E proof portfolio, computation program, and conjecture
register are preserved in
[`reciprocal-band-norm-work.md`, Entry 7](../reciprocal-band-norm/reciprocal-band-norm-work.md#entry-7-full-a-e-closure-portfolio-and-compute-program).
The RBN-R9 coefficient-hypothesis audit and dependency correction are recorded
in
[`reciprocal-band-norm-work.md`, Entry 8](../reciprocal-band-norm/reciprocal-band-norm-work.md#entry-8-rbn-r9-hypothesis-and-dependency-audit).

No all-bridge contradiction is currently proved.

## 2. Authoritative Imports

| Import | Status and role in this direction |
|---|---|
| [Constrained-$\rho$ results](../constrained-rho-families/constrained-rho-families-results.md) | Exact legal-bridge, rooted-loss, and integer-admissibility entrance layer. |
| [Resonant-extension results](../resonant-extension/resonant-extension-results.md) | RE-R1--RE-R6 supply the class-level cyclic extension, splitting, quotient, and Green-gauge framework. |
| [Wall-unification results](../wall-unification/wall-unification-results.md) | WU-R19--WU-R20 remove final positive lift/carry and give reciprocal contact on the hypothetical-cycle branch. |
| [Reciprocal-band results](../reciprocal-band-norm/reciprocal-band-norm-results.md) | RBN-R1--RBN-R12 are the canonical source for reciprocal cuts, repayment quotients, sparse-span exclusion, plateau compression, and auxiliary decompositions. |
| [Theory result index](../../theory-result-index.md) | Canonical index of named proved results and their exact hypotheses. |

The imported hypothetical-cycle size domain remains an evidence boundary,
not a license to strengthen any theorem beyond its recorded hypotheses.

## 3. Established Program Reduction

The following parts of the current architecture are established in their
stated scopes.

1. A hypothetical positive integer cycle supplies the exact legal bridge,
   closure, loss, residue, and cyclic-extension data used by IA.
2. RBN-R1 supplies many all-root reciprocal cuts, and RBN-R2 supplies an exact
   positive sliding closure measure on those cuts.
3. RBN-R7 supplies the integral repayment quotient and explicit Green
   inverses.  RBN-R8 converts long zero spans followed by $3$-adic-unit
   impulses into an arithmetic obstruction.
4. RBN-R9 combines that obstruction with imported two-logarithm bounds to
   give a row-uniform sparse-circuit inequality under the same coefficientwise
   $3$-adic-unit hypothesis.
5. RBN-R10 excludes every legal two-Knight cap on the imported
   hypothetical-cycle domain and forces millions of Knight intervals in any
   admissible R51 height-one cap there.
6. RBN-R11 compresses a general bridge to plateau endpoints and, when every
   nonzero endpoint coefficient is a $3$-adic unit, forces either sufficient
   endpoint complexity or macroscopic bridge height.

The two-cap theorem is a strong completed model case.  It is not the center
of the remaining program.

## 4. Governing Dichotomy

For a reduced circuit $L$ whose every nonzero coefficient is a $3$-adic unit,
let $s_L$ denote its support or impulse count and let $M_L$ denote its
coefficient-height exponent.  RBN-R8--RBN-R9 exclude circuits in this proved
domain whenever

```math
s_L(M_L+\log u)=o(u).
```

The accepted research target is therefore the following still-open universal
reduction:

```math
\text{every nonzero legal bridge}
\Longrightarrow
\begin{cases}
\text{coefficientwise }3\text{-adic-unit reduced circuit with }
s_L(M_L+\log u)=o(u),\\
\text{endpoint-dense or macroscopically high bridge}.
\end{cases}
```

The proposed closing arms are

```math
\begin{cases}
\text{RBN-R9 repayment-span exclusion},\\
\text{RBN-R2/Green/rooted-loss or reciprocal-cut contradiction}.
\end{cases}
```

The first arithmetic implication is established only under the hypotheses of
RBN-R8--RBN-R9.  The universal reduction and the second closing implication
are open.

## 5. Active Debts

| ID | Exact debt | Discharge condition |
|---|---|---|
| IA-02/D1 | Universal bridge reduction | Prove that every nonzero legal bridge yields either an RBN-R8/RBN-R9-eligible sparse circuit with coefficientwise $3$-adic-unit impulses or an endpoint-dense/macroscopically-high profile. |
| IA-02/D2 | Coefficient normalization | Control endpoint coefficients divisible by $3$, mixed-valuation impulse patterns, and any legality/orientation loss introduced by circuit reduction. |
| IA-02/D3 | High-branch closure cost | Convert endpoint density or macroscopic plateau height into a cycle-incompatible lower bound using RBN-R2 sliding mass, Green response, rooted loss, or reciprocal-cut geometry. |
| IA-02/D4 | Noncoprime completion | Extend the reduction across the cyclotomic cofactor not seen by the reduced blocks in RBN-R12d, or prove that the active circuit population avoids that debt. |

These are the complete top-level debts for this direction epoch.  Local proof
obligations belong in the governing work or proof file rather than in a
separate live matrix.

## 6. Coordinated Proof Portfolio

The active complexity coordinates are

```math
K(L)=\#\{\text{maximal constant-height plateaus of }H\},
\qquad
M(L)=\max_r H_r.
```

The candidate global law is

```math
K(L)(M(L)+\log u)\gtrsim u
```

for an integer-admissible nonzero bridge.  Five coordinated approaches test
and seek to close the two branches of this law.

| Sequence | Proposed lemma chain | Role and present status |
|---|---|---|
| A — endpoint circuit extraction | A1 constructs the collision-aware reduced boundary polynomial with support at most $K$ and height at most $2^{M+1}$; A2 removes global $3$-content and separates coefficientwise-unit boundaries from highly quantized height jumps. | RBN-R11 supplies much of A1 before full collision/legality bookkeeping.  The strengthened A1 and A2 are open. |
| B — repayment-span obstruction | B1 cyclic impulse recurrence; B2 $3$-adic-unit exit; B3 disjoint repayment-span packing; B4 Green upper bounds in sup, $\ell^1$, and weighted norms. | B1--B2 are represented by RBN-R7--RBN-R8.  Packing and the stronger norm comparison are open arithmetic extensions. |
| C — boundary complexity to loss | C1 weighted footprint of a legal excursion; C2 mechanical-weight distortion; C3 plateau-boundary rooted-loss inequality; C4 rotation-loss rescue. | CBR-R1 falsifies the first universal all-legal C2/C3 inequality forms.  This route must be restricted to the admissible/high-complexity residual branch or strengthened with additional structure. |
| D — reciprocal sliding energy | D1 express sliding closure mass in bridge variables; D2 boundary-crossing response; D3 isolated boundary gives a local cap; D4 absence of isolation forces boundary density and variation; D5 positive mass versus variation. | Open reciprocal-cut alternative to C, using RBN-R1--RBN-R2. |
| E — reciprocal minimality rigidity | E1 two-sided least-representative inequalities; E2 an isolated defect forces a nonzero lift; E3 diffuse repayment forces too many near-threshold contacts. | Open lift-zero route using WU-R19 and reciprocal cuts; potentially the most direct geometric closure. |

The sequences are complementary rather than five independent programs:
A supplies the common circuit object, B closes sparse repayment, and C, D,
or E must close the dense or high branch.

## 7. Candidate Inequality Register

The surviving targets are conjectural and falsifiable rather than results.
The original IA-02/C2 weighted-excursion bound and IA-02/C3 total-loss bound
are **falsified as universal statements over all nonzero legal bridges** by
[CBR-R1](../central-bridge/central-bridge-results.md#cbr-r1--singleton-counterfamily-to-the-universal-loss-bounds).
Its legal singleton family drives both displayed normalized ratios to zero.

| ID | Candidate statement |
|---|---|
| IA-02/C1 | After global $3$-content removal, a fixed fraction of nonzero boundary coefficients are $3$-adic units; failure should force highly quantized height jumps. |
| IA-02/C4 | Disjoint zero spans ending at $3$-adic-unit impulses force an additive or weighted bound comparable to $\sum_j3^{\ell_j}$ on the repayment quotient. |
| IA-02/C5 | Either one reciprocal cut sees only boundedly many effective boundaries and yields a local circuit, or a positive fraction of cuts carry closure mass of order at least $1/u$. |
| IA-02/C6 | Every admissible reduced circuit whose nonzero coefficients are all $3$-adic units obeys $s_L(\log H_L+\log u)\ge cu$. |

## 8. Computation Program

The repository compute goal is rapid falsification of the most central
dependencies before refinement or scale-up.  Exact witnesses outrank trend
evidence, and one exact bridge census should test several hypotheses at once.
The first contained work set is
[`central-bridge`](../central-bridge/central-bridge-work.md),
beginning with A1/A2, B3, and the $K$/$M$ loss envelopes.  Every implementation
must state its falsification target and follow the repository's streaming,
checkpointing, and detached-run rules.

| Experiment | Exact purpose |
|---|---|
| 1 — legal-bridge morphology | Exhaust legal bridges through roughly $u=25$--$30$; record $K$, $M$, rooted and rotation loss, reduced boundary data, and zero spans ending at $3$-adic-unit impulses; find lower envelopes and loss-minimizing shapes at fixed $(K,M)$. |
| 2 — fixed-$K$ extremizers | Use dynamic programming to minimize normalized total loss at fixed plateau rank and identify whether extremizers are broad, spaced, Sturmian, clustered, or light-phase boundary layers. |
| 3 — repayment recurrence | Compute exact quotients and record zero-gap lengths, entrance valuations and magnitudes, following $3$-adic-unit impulses, and signs; test additive/weighted span packing and legality-induced sign constraints. |
| 4 — boundary isolation radius | Operationalize each boundary's cancellation radius and test the isolatable-boundary versus diffuse-cost alternatives. |
| 5 — sliding-closure spectrum | Compute reciprocal-band sliding masses and Fourier spectra; test whether boundary density forces frequency energy incompatible with positivity and the tiny total closure source. |
| 6 — mixed-radix lift maps | Map which reciprocal cuts detect each defect through nonzero binary or ternary lifts; test the detection-cone covering picture. |
| 7 — first-loss stratification | Compare WU early/late first-loss data with the nearest boundary circuit; test bounded late-branch plateau structure and shared early-branch circuit skeletons. |

Larger undirected two-cap censuses are not a current priority.

The accepted probing refinement uses a three-scale design: exhaustive small
rows for universal falsification, adversarial exact samples near
$40\le n\le300$, and sparse parametric families at theorem scale.  With
$G_D(Q)=\gcd(D,\operatorname{cont}[QW_2])$, samples rank the exact deficit
$D/G_D(Q)$ rather than waiting for rare admissible hits; this is a search
coordinate, not approximate admissibility.  The governing record is
[`central bridge work`, Entry 3](../central-bridge/central-bridge-work.md#entry-3-multi-scale-adversarial-admissibility-deficit-program).

## 9. Immediate Work Order

1. Formalize A1 and A2, preserving collisions, legality, orientation,
   coefficient valuations, and the unit/quantized-jump alternative.
2. Run Experiment 1 to identify morphology and loss extremizers in $(K,M)$.
3. Prove or falsify B3 repayment packing, guided by Experiment 3 rather than
   by a larger cap census.
4. Use CBR-R1 to reformulate Sequence C1/C2 on the admissible/high-complexity
   residual population, and identify its fixed-$K$ extremizers through
   Experiment 2.  Do not seek another universal all-legal loss bound of the
   falsified form.
5. Attempt a corrected C3 only with a theorem-defined residual hypothesis;
   otherwise move directly to C4, D4/D5 sliding variation, or E2/E3 lift-zero
   detection.
6. Activate IA-02/D4 only when a surviving family reaches the noncoprime
   cofactor layer.

Computation remains task-neutral: a probe may test a precisely stated
structural implication or seek a counterexample, but it does not select the
program architecture.

## 10. Supporting, Deferred, And Retired Routes

- **Two-Knight arithmetic:** completed for cycle exclusion by RBN-R10;
  retained as a model and reusable theorem, not an active front.
- **Uniform one-resultant and common-prime selector routes:** no longer needed
  to close the two-Knight family.  Retain RBN-R3--RBN-R6 and the finite PLC
  evidence as possible tools only if a new reduced circuit requires them.
- **Two-cap theorem extensions:** mathematically interesting but subordinate
  to IA-02/D1 and IA-02/D3.
- **Universal all-legal loss inequalities:** the displayed IA-02/C2 and
  IA-02/C3 forms are falsified by CBR-R1's legal singleton family.  Retain
  loss only on the admissible/high-complexity residual branch or with an exact
  connector excluding this low-complexity family.
- **Singleton Green, terminal overflow, selector phase, ABC, RLL, and other
  earlier modules:** reusable only through an exact connector from the active
  reduction.
- **Standalone debt matrix:** frozen as historical state.  Current debts are
  the four entries in Section 5.

## 11. Rapid-Update Rule

Ordinary theory pushes update the active work ledger and canonical results.
Edit this file only when the accepted route or one of its top-level debts
changes.  If the governing dichotomy or closure architecture changes
materially, freeze this file, create `ia-directions-03.md`, and update only
the stable root pointer.

Broader research priorities, thread maps, root TODOs, state packets, and
navigation summaries change only during a separately requested research-wide
checkpoint.

## 12. Governing Handoff Files

- [RBN work ledger](../reciprocal-band-norm/reciprocal-band-norm-work.md)
- [RBN canonical results](../reciprocal-band-norm/reciprocal-band-norm-results.md)
- [Central bridge work](../central-bridge/central-bridge-work.md)
- [IA result-state packet](../state-packets/ia-result-state-packet.md)
- [Archived preceding direction](./ia-directions-01.md)
- [Archived prior debt matrix](../archive/ia-debt-matrix-through-2026-07-19.md)
