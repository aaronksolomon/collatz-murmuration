# Integer Admissibility Directions 05 — Full-Scale Neutral-Filter Closure

Date: 2026-08-01

Status: frozen 2026-08-02; superseded by
[`ia-directions-06.md`](./ia-directions-06.md); retained authority for the
historical `IA-CJ1`--`IA-CJ7` dispositions; not a proof claim

Updated 2026-07-28: integrated the active and discarded `IA-CJ1`--`IA-CJ7`
conjecture dispositions; this frozen direction epoch remains their retained
authority.

Updated 2026-08-01: integrated `SDP-R18c`--`SDP-R18e` and
`CTF-R19b`--`CTF-R19c`; full-scale neutral-filter existence replaces sharp
first-return rank exclusion as the lead coprime target.

Supersedes:
[`ia-directions-04.md`](./ia-directions-04.md)

Reconciliation snapshot:
[`ia-post-packet-06-strategy-reconciliation-2026-07-27.md`](../snapshots/ia-post-packet-06-strategy-reconciliation-2026-07-27.md)

Current reorientation snapshot:
[`ia-sdp-filter-program-reconciliation-2026-08-01.md`](../snapshots/ia-sdp-filter-program-reconciliation-2026-08-01.md)

## 1. Objective And Epoch Change

The objective remains full exclusion of nontrivial positive integer cycles.
The current reconciliation includes the canonical `IA-R1`--`IA-R9` spine,
RT-R1--RT-R15, CTF-R1--CTF-R19c, SDP-R1--SDP-R18e, and
[`State Packet 09`](../state-packets/ia-state-packet-09.md).

The program no longer lacks exact obstruction coordinates or a general-rank
legal-profile model. Its present bottleneck is a **full-scale neutral-filter
theorem**: from a nonzero full-$D$ zero positive profile with
$\delta\ge41$, extract a nonempty proper neutral upper filter.

This epoch makes one primary strategic choice:

> Full-$D$ neutral-filter existence is the lead coprime closure target;
> the rank-$41$ cap-flux implication CTF-CF41 is its closest sufficient
> specialization.

Sharp CTF-C2, universal CTF-C1, tight-ray return, low-height pins, and
peel/interval transfer remain available but do not govern the current spine.
The noncoprime lifted-cylinder/sheet branch remains separate. No all-bridge
contradiction is currently proved.

## 2. Status And Evidence Discipline

This document uses:

- $[\mathrm P]$ for repository-proved or imported-proved statements under
  their stated hypotheses;
- $[\mathrm C]$ for computer-assisted proved statements on an exact finite
  domain;
- $[\mathrm E]$ for finite or sampled empirical findings;
- $[\mathrm O]$ for open theorem interfaces;
- $[\mathrm N]$ for falsified or insufficient mechanisms; and
- $[\mathrm H]$ for explicitly heuristic program interpretations.

The governing mathematical sources are:

| Source | Role |
|---|---|
| [`ia-canonical-results.md`](../ia-canonical-results.md) | Canonical `IA-R1`--`IA-R9` theorem families. |
| [Active and discarded conjecture dispositions](#8-active-and-discarded-conjecture-dispositions) | Current unproved interfaces and retired conjecture routes; `IA-CJ*` compatibility labels are not result labels. |
| [`resonant-transfer-results.md`](../resonant-transfer/resonant-transfer-results.md) | Formal transverse calculus, noncoprime sheets, interval transfer, lifted cylinders, and top peel. |
| [`cap-tower-first-return-results.md`](../cap-tower-first-return/cap-tower-first-return-results.md) | Exact cap deletion, first-return pins, cap flux, and rank-$41$ conditional reduction. |
| [`signed-descent-polygon-results.md`](../signed-descent-polygon/signed-descent-polygon-results.md) | Signed closure, semimodule/gap-poset dictionary, filter antichains, and principal-cone path valuation. |
| [`cap-tower-first-return-emp-results.md`](../cap-tower-first-return/cap-tower-first-return-emp-results.md) | Exact finite evidence with declared domains and boundaries. |
| [`empirical-result-index.md`](../../empirical-result-index.md) | Canonical index of promoted empirical findings and their exact finite boundaries. |
| [`theory-result-index.md`](../../theory-result-index.md) | Canonical index of named proved results and hypotheses. |

State Packet 09 is the current task-neutral handoff. It is not a substitute
for the governing results files.

## 3. Established Program Spine

The following reduction is established in the scopes of the named results.

1. $[\mathrm P]$ A hypothetical positive integer cycle supplies a legal
   bridge and one cyclic obstruction of order $D=2^n-3^u$.
2. $[\mathrm P]$ The transfer, Green, repayment, carry, Knight, sheet,
   cylinder, interval, and cap formulations are exact views of that
   determinant-$D$ system where their stated connectors apply.
3. $[\mathrm P]$ The imported external cycle front forces large period. For
   $n\ge505$, the hypothetical-cycle branch is phasewise lift-zero and
   carry-free.
4. $[\mathrm P]$ In the coprime branch, the canonical bridge has exact
   boundary, positive repayment, nested layers, complexity constraints,
   low-height pin data, and a positive top-layer peel with debt alphabet
   $\{-2,-1,0,1\}$.
5. $[\mathrm P]$ In the noncoprime branch, cofactor closure has an integral
   sheet potential, quantized work, a four-quantum primitive alternative,
   bounded legal lifts, early divergence, and a deterministic finite lifted-
   cylinder partial map on each reduced row.
6. $[\mathrm P]$ SDP-R18--SDP-R18b identify coprime legal profiles with
   normalized $\langle u,z\rangle$-semimodules and their gap ideals;
   $\delta$ is the minimal generator number.
7. $[\mathrm P]$ SDP-R18c proves that cap deletion weakly increases $\delta$.
   SDP-R18d--SDP-R18e identify legal children with upper-filter deletions and
   reduce a $k$-generated filter character to an ordered path of at most
   $2k-1$ principal-cone tokens.
8. $[\mathrm P]$ CTF-R19b gives proper-quotient projected-zero atoms of
   unbounded $\delta$; projected minimality, cap-primitivity, and local pins
   cannot yield a uniform full-$D$ rank bound.
9. $[\mathrm P]$ CTF-R19c expresses cap compatibility as zero endpoint flux,
   identifies integral cap responses, and proves $\delta=f_1+d_-$. Its
   rank-$41$ cap-existence implication CTF-CF41 remains open.
10. $[\mathrm P]$ Special rank, cap, chord, prime-local, cyclotomic, and
   low-complexity families are excluded only under their declared
   hypotheses. IA-R8 can force complexity, but does not make complexity a
   contradiction.

The formal transverse theory is therefore mature at the level of
description. What remains open is rigidity in the legal positive cone.

## 4. Governing Closure Problem

Let $L\ne0$ be an inclusion-minimal full-$D$ zero positive legal profile on a
coprime row, with gap ideal $I(L)$ and $\delta(L)\ge41$. The lead missing
theorem is

```math
\exists\ \varnothing\ne F\subsetneq I(L)
\quad
G_F(\gamma^{-1})=0\pmod D.
```

By SDP-R18d, deleting $F$ gives a strict legal child with the same full-$D$
zero obstruction. SDP-R18e gives the exact path form

```math
\sum_{i=1}^k\tau_{L,D}(c_i)
-
\sum_{i=1}^{k-1}\tau_{L,D}(c_i\vee c_{i+1})
\equiv0\pmod D
```

for a filter with ordered minimal antichain $c_1,\ldots,c_k$.

The cap specialization asks for a proper $k<H$ with
$\rho_k\in\mathbb Z$. CTF-R19c proves that this is equivalent to zero cap
endpoint flux. Under CTF-CF41, SDP-R18c preserves $\delta\ge41$ while height
falls, so iteration contradicts the nonzero empty-ideal class.

The current quantifier gap is exact: neither large exterior rank
$\delta(L)$ nor full-$D$ cancellation is yet known to force a neutral proper
filter. Proper-factor cancellation is insufficient by CTF-R19b, and high
$\delta$ alone may consist mostly of cap-invisible flat defects by CTF-R19c.

The desired advance is not another equivalent obstruction coordinate. It is
a coercive compatibility theorem across the existing coordinates.

## 5. Coordinated Closure Architecture

| Sequence | Proved entrance | Open closure | Strategic role |
|---|---|---|---|
| A — full-scale filter | SDP-R18d identifies every strict legal child with an upper-filter deletion; SDP-R18e gives its exact principal-cone path valuation. | Force a nonempty proper neutral filter from an inclusion-minimal full-$D$ zero profile with $\delta\ge41$. | Lead coprime route. |
| B — cap flux | CTF-R19c gives endpoint flux, integral response, and $\delta=f_1+d_-$. | Prove CTF-CF41. | Closest sufficient specialization of A. |
| C — full-$D$ arithmetic | SDP-R7, SDP-R17a, and retained prime-local results constrain structured cancellation. | Coordinate local cancellation into a legal neutral filter modulo all of $D$. | Arithmetic support for A. |
| D — lifted-cylinder/sheet rigidity | IA-R3.28/RT-R13--RT-R14 give a finite partial map; SDP gives the coprime Laurent/filter model. | Classify map cycles or transport the filter theorem to the noncoprime sheet ring. | Exact noncoprime branch. |
| E — secondary local tools | CTF first-return pins, interval transfer, peel debt, tight rays, and low-height neutral restrictions remain exact in scope. | Supply a connector to A--D when one is proved. | Supporting library, not a standalone architecture. |

The lead coprime implication is:

```math
\begin{aligned}
\text{positive-cycle profile}
&\Longrightarrow
\text{inclusion-minimal nonzero full-}D\text{ zero }L_*\\
&\xRightarrow{\mathrm{SDP\text{-}R8}}
\delta(L_*)\ge41\\
&\xRightarrow{\text{neutral-filter existence}}
\bot.
\end{aligned}
```

Here the final contradiction is to inclusion-minimality. The cap-special
CTF-CF41 instead closes by SDP-R18c height iteration from the original
cycle profile. Universal CTF-C1 and sharp CTF-C2 remain valid stronger
questions, but the proved monotonicity and proper-quotient counterfamily make
rank descent and projected-rank closure nonviable lead mechanisms.

## 6. Pre-Operator Wall Heuristic

The phrase **pre-operator wall** is retained only with status $[\mathrm H]$.
It names antecedent attrition, not the selected-root normalized closure error
$\mathfrak e_0(L)$. The wall-assessment audit used the theorem-local alias

```math
W(L)=r(L)-h(L)=\mathfrak e_0(L).
```

This identity is a canonical reformulation, not a new invariant or a
promotion of $W$ to canonical notation. The universal sign of
$\mathfrak e_0(L)$ remains open.

For a declared population $\Omega$ and exact predicates
$P_1,\ldots,P_k$, define locally

```math
\Omega_0=\Omega,
\qquad
\Omega_j=\{x\in\Omega_{j-1}:P_j(x)\}.
```

The observed pre-operator condition at stage $j$ is

```math
|\Omega_{j-1}|>0,
\qquad
|\Omega_j|=0,
```

where $\Omega_j$ is the intended antecedent of a downstream operator or
implication. Two logically distinct conclusions must remain separate:

```math
\begin{aligned}
\Omega_j=\varnothing
&\Longrightarrow
(\forall x\in\Omega_j)\,Q(x)
\text{ is vacuous},\\
\mathcal A_{\mathrm{IA}}\subseteq\Omega_{j-1}
\ \wedge\
(\forall x\in\mathcal A_{\mathrm{IA}})\,P_j(x)
\ \wedge\
\Omega_j=\varnothing
&\Longrightarrow
\mathcal A_{\mathrm{IA}}=\varnothing.
\end{aligned}
```

Here $\mathcal A_{\mathrm{IA}}$ is local notation for the hypothetical
integer-admissible population. The second implication requires both a proved
coverage map and a proved necessity predicate; finite emptiness alone supplies
neither.

The strongest reviewed examples are:

- the selector-phase active front has $4{,}900$ nonempty intervals and no
  progression hits;
- CTF-E1 has $1{,}552{,}622$ legal bridges, no proper cap zero, and no full
  cap zero;
- CTF-E2--CTF-E3 retain acyclicity after substantial finite relaxations;
- CTF-E4 excludes state-unbounded ranks one and two on its complete finite
  arc language; and
- RT-E1 excludes every one of the $5{,}874$ reviewed low-height records by
  interval radius at most six.

These panels support a severe finite wall only in the following reporting
sense:

```math
N_j=|\Omega_j|,
\qquad
s_j=\frac{N_j}{N_{j-1}},
\qquad
S_j=\frac{N_j}{N_0},
```

For every sparse or empty gate, declare an exact nonnegative defect
$d_j:\Omega_{j-1}\to\mathbb R_{\ge0}$ with

```math
P_j(x)\iff d_j(x)=0,
\qquad
\delta_j=\min_{x\in\Omega_{j-1}}d_j(x).
```

A useful severity assessment must also state the finite boundary, normalized
$\delta_j$, scale variable, null or base-load comparison, and which
controlled relaxations preserve emptiness. No universal wall coordinate,
asymptotic density-zero law, or special residue-avoidance theorem is inferred.

Programmatically, a pre-operator wall has two uses:

1. promote the empty antecedent itself to an exact upstream theorem target
   when coverage is available; or
2. demote a downstream mechanism whose only support is vacuous on all
   observable theorem-facing populations.

The frozen cross-program synthesis that preceded this formulation is archived
as the
[`2026-07-27 integer-supply attrition survey`](../../archive/integer-supply/integer-supply-attrition-survey-2026-07-27.md).

## 7. Active Debts

| ID | Exact debt | Discharge condition |
|---|---|---|
| IA-05/D1 | Full-scale neutral-filter existence | From every inclusion-minimal nonzero full-$D$ zero positive profile with $\delta\ge41$, produce a nonempty proper neutral upper filter. |
| IA-05/D2 | Rank-$41$ cap flux | Prove CTF-CF41: terminal full-scale cancellation with $\delta\ge41$ forces a proper integral cap response, equivalently zero endpoint flux. |
| IA-05/D3 | Principal-cone/full-$D$ coordination | Turn the SDP-R18e ordered token path or prime-power constraints into a legal neutral filter modulo all of $D$; proper-factor cancellation does not suffice. |
| IA-05/D4 | Noncoprime transport and finite-map rigidity | Transport the Laurent/filter structure to the sheet ring or prove that every directed cycle of the IA-R3.28/RT-R14 partial map is a constant-block proper power. |
| IA-05/D5 | Secondary signed classification | Pursue sharp CTF-C2, universal tight-ray return, or low-height classification only where it supplies a connector to IA-05/D1--D4. |

IA-05/D1 is the lead theorem target. IA-05/D2 is its closest sufficient
specialization, and IA-05/D3 is the broader arithmetic realization.

## 8. Active And Discarded Conjecture Dispositions

This section is the current authority for the legacy `IA-CJ1`--`IA-CJ7`
labels. They are compatibility labels for unproved claims, not theorem
labels: no `IA-CJ*` statement may be cited as a proved import, entered in the
theory result index, or used in a proof dependency chain. A live disposition
means only that the exact claim remains part of an active `IA-05/D*` debt.
A discarded disposition removes a claim from the active IA program without
asserting that the underlying mathematical statement is false.

| Legacy label | Direction 05 disposition | Governing debt or retained location |
|---|---|---|
| `IA-CJ1` | Demoted; mathematically open | Source-local peel/interval interface |
| `IA-CJ2` | Discarded from the active program; mathematically open | Source-local ABC Layer 2 reflection interface |
| `IA-CJ3` | Discarded from the active program; mathematically open | Source-local ABC Layer 1/2 rooted-coding interface |
| `IA-CJ4` | Live | `IA-05/D4` noncoprime finite-map rigidity |
| `IA-CJ5` | Retained stronger alternate | Universal cap descent; CTF-CF41 is sufficient |
| `IA-CJ6` | Demoted; mathematically open | Sharp atomic classification under `IA-05/D5` |
| `IA-CJ7` | Retained coordinating interface | `IA-05/D3` legal full-$D$ filter extraction |

### IA-CJ1 — Positive Top-Layer Peel-Debt Absorption

**Disposition: Demoted from the core spine; conjectural source-local
interface; no proof is known.**

The proved input is the RT-R15 top-layer peel identity. Under the CBR-R4
positive dense repayment, RT-R15 constructs

```math
U_t'=\frac{U_t-\mathbf 1_J(t)}2\in\mathbb Z_{\ge 0}
```

and proves

```math
(\mathcal G_aU')_t=d_t^-+b_t^J,
\qquad
b_t^J
=\mathbf 1_J(t)-2^{a_t}\mathbf 1_J(t+1)
\in\{-2,-1,0,1\}.
```

The open claim is that this bounded signed peel debt can always be excluded
by interval transfer or absorbed in a way that preserves positive integral
repayment.

This formulation records the exact interface stated by RT-R15; it does not
yet specify a universal correction class or a unique absorption mechanism.
Accordingly, IA-CJ1 is not available as a lemma or theorem premise.

**Verified boundary.** RT-R15 proves only the peel identity and the four-value
debt alphabet. RT-R10 supplies sufficient interval-cost exclusions, not a
proof that every remaining debt is absorbable.

**Source:** [RT-R15](../resonant-transfer/resonant-transfer-results.md#16-rt-r15--positive-top-layer-peel).

### IA-CJ2 — Noncircular Reflected AB-Boundary Minimizer

**Disposition: Discarded from the active Direction 05 program; the
source-local claim remains mathematically open.**

In the ABC Layer 2 parent-anchor setting, let $q_h$ be a reflected cut defined
independently from the unknown positive-defect minimizer by the
parent-anchor/triangular-address geometry. The open claims are:

```math
w^\Delta_{q_h-2:q_h+2}=10110
```

so that $q_h$ is an eligible $A\to B$ transition valley, and

```math
x^\Delta_{q_h}\le x^\Delta_q
\qquad\text{for every }A\to B\text{ transition valley }q.
```

Equivalently, $q_h$ is the positive-defect profile minimizer. Local
eligibility alone is insufficient because a row generally has many
$A\to B$ transitions; the cut must be constructed from independent global
reflection data.

**Verified boundary.** L2-R20 proves the exact `10110` characterization of
eligible transition valleys. L2-R22--L2-R25 prove the run recurrence,
contracting-interval reductions, contraction-gap identities, and weighted
walk dictionary once a cut is supplied. L2-R29 proves endpoint-root existence
and the suffix-clearance dictionary, while L2-R30--L2-R33 give an exact
conditional route from finite active-pair, Farey-neighbor, and top-cut
hypotheses to reflected endpoint-root membership. They do not prove the
uniform parent-anchor top-cut hypothesis or that the reflected cut is the
global minimum.

**Discard rationale.** The claim depends on an independently constructed
reflected cut and a global-minimality theorem that remain unproved. Even if
proved, the claim currently supplies neither a legality-preserving coverage
map into the cap/interval architecture nor a closing implication for
`IA-05/D1`--`IA-05/D5`. Its proved local ingredients remain available from
their source results, but the conjecture is no longer an active IA debt.

**Source:** [L2-R21](../abc/layer2/abc-layer2-results.md#l2-r21--reflected-ab-boundary-offset-non-circular-reformulation).

### IA-CJ3 — Rooted Christoffel Run-Skeleton Bridge

**Disposition: Discarded from the active Direction 05 program; the
source-local claim remains mathematically open.**

In the near-critical Layer 1 window, group each isolated support-gap pattern
by

```math
2\mapsto A,
\qquad
1,2\mapsto B.
```

The open claim is that the resulting cyclic AB word agrees, with the endpoint
and root conventions required by Layer 2, with the abstract upper mechanical
AB necklace. Consequently it is balanced and, on coprime rows, primitive
Christoffel. In the theorem slope window this would give the binary
run-skeleton form

```math
B^{2+c_i}A,
\qquad
c_i\in\{0,1\},
```

with the exact length and one-count stated in L2-R27.

**Verified boundary.** L2-R26 proves the A/B block counts and density from the
support-gap counts. L2-R27 records the window arithmetic and binary
run-skeleton calculation conditional on AB balance. Neither result proves
the required rooted equality between the inherited support-gap coding and
the abstract mechanical necklace.

**Discard rationale.** The rooted coding equality and mechanical balance are
unproved, and the resulting run skeleton would still lack a theorem carrying
it into a legal-positive transverse certificate or contradiction. The
proved counts and conditional arithmetic remain source-accessible, but this
conjectural bridge does not discharge a current Direction 05 debt.

**Sources:** [L2-R26](../abc/layer2/abc-layer2-results.md#l2-r26--ab-christoffel-lemma-from-layer-1-support-gaps)
and [L2-R27](../abc/layer2/abc-layer2-results.md#l2-r27--binary-run-skeleton-reduction).

### IA-CJ4 — Noncoprime Lifted-Cylinder Cycle Rigidity

**Disposition: Live under `IA-05/D4`; conjectural interface.**

For the IA-R3.28/RT-R14 state consisting of the fully glued pair
$(L^{[s]},k_s)$, the open claim is

```math
\text{every directed cycle of the legal finite partial map}
\Longrightarrow
\text{a constant-block proper power}.
```

**Verified boundary.** IA-R3.28 and RT-R14 prove the legal update, lift
ceiling, early divergence, and finiteness on each reduced row. They do not
classify directed cycles or prove the proper-power conclusion.

**Source:** [RT-R14](../resonant-transfer/resonant-transfer-results.md#15-rt-r14--early-divergence-and-the-finite-lifted-cylinder-graph).

### IA-CJ5 — Universal Proper-Cap Descent

**Disposition: Retained stronger alternate; CTF-C1. CTF-CF41 is the current
sufficient specialization under `IA-05/D2`.**

Every nonzero canonically rooted legal coprime bridge with positive integral
dense repayment has a proper compatible obstruction-zero cap:

```math
\exists\,k\in\{0,\ldots,H-1\}
\quad
D\mid
\operatorname{Char}_a(\operatorname{Cap}_k(L)).
```

Equivalently, a full obstruction-zero cap tower first returns to zero before
its full depth.

**Verified boundary.** CTF-R1 proves exact cap deletion and obstruction
classes; CTF-R1a proves that a minimal-height counterexample has no proper cap
zero. CTF-R19c proves the sufficient high-rank specialization is exactly a
proper integral cap response, but does not prove its existence. SDP-R18c
proves that any resulting deletion preserves the required lower bound on
$\delta$.

**Source:** [CTF-C1](../cap-tower-first-return/cap-tower-first-return-results.md#ctf-c1-universal-proper-cap-descent).

### IA-CJ6 — Primitive First-Return Exclusion

**Disposition: Demoted from the lead spine; mathematically open under
`IA-05/D5`; CTF-C2.**

No cap-primitive legal tower supports a positive entrance-to-entrance circuit
satisfying simultaneously the CTF-R2 pin constraints, the CTF-R3 closure
identity, and the canonical boundary budget.

**Verified boundary.** CTF-R2--CTF-R3 construct the positive first-return
circuit and prove its exact local identities. CTF-E2--CTF-E3 find no bounded
cycle in two exact finite graph languages, and CTF-E4 excludes
state-unbounded ranks one and two on its finite tower-derived arc catalog.
They do not exclude new arc types, rank at least three, or arbitrary-row
same-bridge circuits. CTF-N1 also rules out promoting freely mixed local
minimum monotonicity.

**Source:** [CTF-C2](../cap-tower-first-return/cap-tower-first-return-results.md#ctf-c2-primitive-first-return-exclusion).

### IA-CJ7 — Legal Inverse For Finite Relation Lattices

**Disposition: Retained coordinating interface under `IA-05/D3`; ordinary
lattice generation is insufficient.**

For a declared finite exponent set $\mathcal E$, let

```math
\mathcal L_{\mathcal E}
:=
\ker\left[
(c_\ell)_{\ell\in\mathcal E}
\longmapsto
\sum_{\ell\in\mathcal E}c_\ell\gamma^\ell
\pmod D
\right].
```

The open claim is that every bridge-realizable relation needed by the IA
closure admits a conformal circuit extraction or decomposition whose
summands preserve

```math
\left\{
\text{interval legality},\
\text{endpoint order},\
\text{cap normalization},\
\text{bridge realizability}
\right\}.
```

**Verified boundary.** Because $\mathcal E$ is finite,
$\mathcal L_{\mathcal E}$ is a finite-rank integral lattice and has ordinary
circuits and a Graver basis. Those facts alone preserve none of the four
displayed legal conditions.

**Source:** [State Packet 09, unresolved theoretical interfaces](../state-packets/ia-state-packet-09.md#7-unresolved-theoretical-interfaces).

## 9. Immediate Work Order

1. Use State Packet 09 v3 for a theory pass on IA-05/D1: full-$D$ zero,
   $\delta\ge41$, and inclusion-minimality must force a neutral proper upper
   filter or expose the exact missing structural hypothesis.
2. Develop IA-05/D2 in the cap language of CTF-R19c: endpoint potential,
   response integrality, and the flat/drop split must all remain visible.
3. Develop IA-05/D3 through the SDP-R18e path valuation. Any prime-power or
   resultant argument must return a legal filter modulo all of $D$.
4. Audit every proposed rank argument against CTF-R19b and every cap argument
   against the cap-invisible $f_1$ contribution before promotion.
5. Develop IA-05/D4 as the next separate branch, reconciling the sheet ring
   with the proved finite lifted-cylinder map.
6. Retain CTF-C1, CTF-C2, tight-ray return, peel debt, and low-height
   classification as secondary tools; do not reopen them as lead routes
   without a proved connector to IA-05/D1--D4.

## 10. Computation And Promotion Gates

Broad low-height sampling, generic high-rank bridge sampling, new residue
screens, and unconstrained free-mixing graphs are paused.

A new computation is authorized only after a theory statement supplies:

1. an exact predicate and falsification witness;
2. the source population and its relation to hypothetical admissibility;
3. all ordered filters $\Omega_j$ and survivor counts $N_j$;
4. a normalized nearest-miss margin at every empty or sparse gate;
5. declared relaxations and their logical direction;
6. a finite or sampled boundary; and
7. durable streaming artifacts and a reproduction command.

An empty antecedent does not promote the downstream conjecture. A relaxed
negative panel supports a theorem direction only when the relaxation contains
the exact legal population and the tested predicate is inherited in the
correct direction.

## 11. Retained And Retired Routes

- IA-04's closest-row pin--lift system is retained inside Sequence E. Its
  universal signed implication is not assumed.
- Cap deletion as rank descent is retired by SDP-R18c.
- Proper-quotient atom rank as a full-$D$ closure mechanism is retired by
  CTF-R19b.
- Coprime rank three is closed by SDP-R15--SDP-R16; tight-ray dynamics remain
  only a broader signed problem.
- Universal all-legal loss and strict span--pin inequalities remain retired by
  CBR-R1 and CBR-C2.
- Floor-only fixed-basin closure remains unavailable on near-critical rows.
- Selector harmful-middle, prime-local two-Knight, forced completion, prefix
  locking, and adjacent-minimum views remain diagnostic or conditional
  interfaces. None is a separate active architecture.
- The canonical obstruction, transverse calculus, and cap tower are
  complementary descriptions. New work should strengthen preservation or
  coercion rather than add another dictionary without a closing theorem.

## 12. Handoff And Update Discipline

Substantial CTF theory pushes append to the active CTF work ledger named in
the [workspace README](../cap-tower-first-return/README.md).
Resonant-transfer developments append to
[`resonant-transfer-work.md`](../resonant-transfer/resonant-transfer-work.md).
Proved statements belong in the relevant results file and every new named
proved result belongs in the theory result index.

State Packet 09 v3 is the current task-neutral handoff. Create a new packet
only after a substantive mathematical change. Update this direction epoch
only after a proved interface, an exact negative result, or a user-requested
strategy reconciliation changes the program architecture.
