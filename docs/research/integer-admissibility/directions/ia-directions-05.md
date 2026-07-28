# Integer Admissibility Directions 05 — Legal-Positive Transverse Closure

Date: 2026-07-27

Status: active working IA direction; post-Packet-06 strategy reconciliation
draft, not a proof claim

Supersedes:
[`ia-directions-04.md`](./ia-directions-04.md)

Reconciliation snapshot:
[`ia-post-packet-06-strategy-reconciliation-2026-07-27.md`](../snapshots/ia-post-packet-06-strategy-reconciliation-2026-07-27.md)

## 1. Objective And Epoch Change

The objective remains full exclusion of nontrivial positive integer cycles.
IA-04 isolated the closest-row low-height pin--lift residual and requested a
strategy reconciliation. That reconciliation is now complete through the
canonical `IA-R1`--`IA-R9` consolidation, RT-R1--RT-R15, CTF-R1--CTF-R4,
the CTF-E1--CTF-E4 finite round, and the completed review of
[`State Packet 06`](../state-packets/ia-state-packet-06.md).

The program no longer lacks exact obstruction coordinates. Its present
bottleneck is a **legal-positive transverse closure theorem**: a
legality-preserving extraction, rigidity, or descent statement that forces a
hypothetical admissible bridge into a locally excluded class.

This epoch makes one primary strategic choice:

> CTF primitive first-return exclusion is the lead coprime closure target;
> interval-transfer and peel-debt control are its principal companion
> mechanisms.

The low-height pin--lift system remains a valuable exact testbed, but it is no
longer a standalone proof architecture. The noncoprime lifted-cylinder finite
map remains a separate exact closure branch. No all-bridge contradiction is
currently proved.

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
| [`ia-canonical-conjectures.md`](../ia-canonical-conjectures.md) | Registry of unproved interfaces; conjecture labels are not result labels. |
| [`resonant-transfer-results.md`](../resonant-transfer/resonant-transfer-results.md) | Formal transverse calculus, noncoprime sheets, interval transfer, lifted cylinders, and top peel. |
| [`cap-tower-first-return-results.md`](../cap-tower-first-return/cap-tower-first-return-results.md) | Exact cap deletion, cap pins, positive first-return circuit, and height--rank structure. |
| [`cap-tower-first-return-emp-results.md`](../cap-tower-first-return/cap-tower-first-return-emp-results.md) | CTF-E1--CTF-E4 finite evidence with exact domains and boundaries. |
| [`integer-supply-attrition-survey.md`](../integer-supply-attrition-survey.md) | Cross-program attrition reporting and counterweights. |
| [`theory-result-index.md`](../../theory-result-index.md) | Canonical index of named proved results and hypotheses. |

State Packet 06 is the current task-neutral handoff. It is not a substitute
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
6. $[\mathrm P]$ CTF-R1--CTF-R3 turn a minimal-height coprime admissible bridge
   into a cap-primitive positive first-return circuit with exact pin, product,
   boundary, and height--rank constraints.
7. $[\mathrm P]$ Special rank, cap, chord, prime-local, cyclotomic, and
   low-complexity families are excluded only under their declared
   hypotheses. IA-R8 can force complexity, but does not make complexity a
   contradiction.

The formal transverse theory is therefore mature at the level of
description. What remains open is rigidity in the legal positive cone.

## 4. Governing Closure Problem

Let $L$ be a hypothetical nonzero legal positive least-period bridge, and use
$\rho(w(L))$ for the translation numerator of its associated rooted word.
A model form of the missing theorem is

```math
\begin{gathered}
D\mid\rho(w(L))
\\
\Longrightarrow
\Gamma(L)\text{ is a bounded legal certificate or admits strict legal
descent}.
\end{gathered}
```

Here $\Gamma$ is local placeholder notation, not a canonical or proved map.
Any accepted realization must preserve enough of

```math
\left\{
\begin{array}{l}
\text{positivity},\ \text{interval legality},\ \text{endpoint order},\\
\text{canonical rooting},\ \text{cap normalization},\
\text{bridge realizability}
\end{array}
\right\}
```

to return the local conclusion to $L$.

The current quantifier gap is exact:

- the program has strong local exclusions without a theorem that they cover
  every admissible bridge; and
- it has broad exact transformations that can lose positivity, locality,
  support, or legal invertibility.

The desired advance is not another equivalent obstruction coordinate. It is
a coercive compatibility theorem across the existing coordinates.

## 5. Coordinated Closure Architecture

| Sequence | Proved entrance | Open closure | Strategic role |
|---|---|---|---|
| A — cap-tower first return | CTF-R1a makes a minimal-height counterexample cap-primitive; CTF-R2--CTF-R3 construct and constrain its positive first-return circuit. | CTF-C2 or an equivalent arbitrary-rank same-bridge acyclicity/ranking theorem. | Lead coprime route. |
| B — peel and interval transfer | IA-R3.42/RT-R15 give exact positive top peel and bounded signed debt; IA-R4/RT-R10 give monotone interval-hull exclusion once the positive lower-gap predicate holds. | Row-uniform controlled radius, exact debt absorption, or a circuit potential assembled from interval hulls. | Principal analytic companion to A. |
| C — lifted-cylinder rigidity | IA-R3.28/RT-R13--RT-R14 give legal quantization, bounded lifts, early divergence, and a deterministic finite partial map. | Every directed cycle is a constant-block proper power. | Exact noncoprime branch. |
| D — legal inverse/extraction | Finite relation lattices have ordinary circuit and Graver decompositions. | Preserve interval legality, endpoint order, cap normalization, and bridge realizability in a conformal extraction. | Cross-branch coordination debt. |
| E — low-height local closure | IA-R5 and RT-R7 give contracted pins, finite acceptance, pin-perfect configurations, and partial neutral-segment restrictions. | Classify height-two neutral segments or route every survivor into A or B. | Testbed and exceptional-family closure, not a separate architecture. |

The lead coprime implication is:

```math
\begin{aligned}
\text{least-height admissible bridge}
&\xRightarrow{\mathrm{CTF\text{-}R1a}}
\text{cap-primitive tower}\\
&\xRightarrow{\mathrm{CTF\text{-}R2,\ \mathrm{CTF\text{-}R3}}}
\text{positive first-return circuit}\\
&\xRightarrow{\mathrm{CTF\text{-}C2}}
\bot.
\end{aligned}
```

Only the final implication is open. The theorem must use same-bridge or
otherwise legally compatible full arcs. CTF-N1 shows that freely mixed local
minimum data do not support a universal monotonicity claim.

CTF-C1 remains an alternate vertical-descent route:

```math
\text{full obstruction zero}
\Longrightarrow
\text{proper obstruction-zero cap}.
```

It is not the lead empirical target because CTF-E1 contains no full
obstruction zero and therefore does not populate its antecedent.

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

## 7. Active Debts

| ID | Exact debt | Discharge condition |
|---|---|---|
| IA-05/D1 | Legal transverse extraction | Construct a legality-preserving bounded certificate or strict descent from every hypothetical admissible bridge, retaining positivity, root, endpoint, cap, and realizability data needed by the closing theorem. |
| IA-05/D2 | Primitive first-return exclusion | Prove CTF-C2, or an equivalent arbitrary-rank acyclicity/ranking theorem, for legally compatible full first-return arcs. |
| IA-05/D3 | Peel-debt and interval closure | Prove the IA-R3.42 absorption alternative, a row-uniform controlled interval radius, or an exact interval potential sufficient to close IA-05/D2. |
| IA-05/D4 | Noncoprime finite-map rigidity | Prove that every directed cycle of the IA-R3.28/RT-R14 legal finite partial map is a constant-block proper power. |
| IA-05/D5 | Vertical cap descent | Prove CTF-C1 from the full obstruction-zero hypothesis, or retire it if a different exact minimal-height closure discharges the coprime branch. |
| IA-05/D6 | Height-two neutral closure | Classify all nonempty proper neutral segments, or prove that every remaining height-two configuration enters IA-05/D2 or IA-05/D3. |

IA-05/D1 is the coordinating debt. IA-05/D2 is the lead theorem target.
IA-05/D3 is the lead supporting mechanism rather than an independent broad
search program.

## 8. Immediate Work Order

1. Prepare one self-contained theory packet centered on IA-05/D2. Import the
   exact CTF-R1a--CTF-R3 route, the same-bridge legality requirements,
   CTF-N1, the CTF-E2--CTF-E4 boundaries, and the RT-R10 interval hull. Ask
   for an arbitrary-rank ranking, acyclicity proof, or a sharply stated
   minimal obstruction to such a proof.
2. Audit any returned ranking against positivity, row compatibility, cap
   normalization, endpoint order, and bridge realizability before accepting
   it as progress on IA-05/D2.
3. If the ranking reduces to local lower bounds, express those bounds in the
   RT-R10 interval-hull language and seek either a row-uniform radius or a
   radius controlled by CTF height--rank data.
4. If the lead theorem fails through a genuine same-bridge circuit
   architecture, record the exact survivor predicate before authorizing a
   computation. Do not substitute free arc mixing for a legal counterexample.
5. Develop IA-05/D4 as the next isolated theory target after the coprime
   packet, unless the first return supplies a connector that also controls
   the lifted-cylinder map.
6. Keep CTF-C1, prefix-wall nonattainment, and height-two neutral
   classification available as alternate exact exits, but do not run broad
   searches merely to populate their antecedents.

## 9. Computation And Promotion Gates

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

## 10. Retained And Retired Routes

- IA-04's closest-row pin--lift system is retained inside Sequences B and E.
  Its universal signed implication is not assumed.
- Universal all-legal loss and strict span--pin inequalities remain retired by
  CBR-R1 and CBR-C2.
- Floor-only fixed-basin closure remains unavailable on near-critical rows.
- Selector harmful-middle, prime-local two-Knight, forced completion, prefix
  locking, and adjacent-minimum views remain diagnostic or conditional
  interfaces. None is a separate active architecture.
- The canonical obstruction, transverse calculus, and cap tower are
  complementary descriptions. New work should strengthen preservation or
  coercion rather than add another dictionary without a closing theorem.

## 11. Handoff And Update Discipline

Substantial CTF theory pushes append to
[`cap-tower-first-return-work.md`](../cap-tower-first-return/cap-tower-first-return-work.md).
Resonant-transfer developments append to
[`resonant-transfer-work.md`](../resonant-transfer/resonant-transfer-work.md).
Proved statements belong in the relevant results file and every new named
proved result belongs in the theory result index.

State Packet 06 remains frozen and task-neutral. Create a new packet only
after a substantive mathematical change, not merely because strategy has
changed. Update this direction epoch only after a proved interface, an exact
negative result, or a user-requested strategy reconciliation changes the
program architecture.
