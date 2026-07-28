# Integer Admissibility Canonical Conjectures

Date: 2026-07-27

Status: active registry of unproved IA claims; not a results file

This file keeps conjectures and other unproved positive claims separate from
[`ia-canonical-results.md`](./ia-canonical-results.md). Labels of the form
`IA-CJ*` are conjecture-registry labels, not result labels. They must not be
entered in the theory-result index, cited as proved imports, or used in a
proof dependency chain.

A result file may link here only to identify an external proof debt. The
authority for every proved premise remains its source results file and, after
review, its exact canonical result statement.

## IA-CJ1 — Positive Top-Layer Peel-Debt Absorption

**Status: Conjectural interface; no proof is known.**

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

**Source:** [RT-R15](./resonant-transfer/resonant-transfer-results.md#16-rt-r15--positive-top-layer-peel).

## IA-CJ2 — Noncircular Reflected AB-Boundary Minimizer

**Status: Conjectural interface; local transition cylinder proved, reflected
eligibility and global minimality open.**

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

**Source:** [L2-R21](./abc/layer2/abc-layer2-results.md#l2-r21--reflected-ab-boundary-offset-non-circular-reformulation).

## IA-CJ3 — Rooted Christoffel Run-Skeleton Bridge

**Status: Conjectural interface; block counts and conditional arithmetic
proved, rooted coding bridge open.**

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

**Sources:** [L2-R26](./abc/layer2/abc-layer2-results.md#l2-r26--ab-christoffel-lemma-from-layer-1-support-gaps)
and [L2-R27](./abc/layer2/abc-layer2-results.md#l2-r27--binary-run-skeleton-reduction).

## IA-CJ4 — Noncoprime Lifted-Cylinder Cycle Rigidity

**Status: Conjectural interface; deterministic finite partial map proved on
each reduced row.**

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

**Source:** [RT-R14](./resonant-transfer/resonant-transfer-results.md#15-rt-r14--early-divergence-and-the-finite-lifted-cylinder-graph).

## IA-CJ5 — Universal Proper-Cap Descent

**Status: Conjectural; CTF-C1.**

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
zero. CTF-E1 finds neither a proper cap zero nor a full cap zero on its exact
finite domain, so the conjecture's antecedent is unpopulated there. The panel
neither proves nor refutes this implication.

**Source:** [CTF-C1](./cap-tower-first-return/cap-tower-first-return-results.md#ctf-c1-universal-proper-cap-descent).

## IA-CJ6 — Primitive First-Return Exclusion

**Status: Conjectural; CTF-C2 and lead IA-05 coprime closure target.**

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

**Source:** [CTF-C2](./cap-tower-first-return/cap-tower-first-return-results.md#ctf-c2-primitive-first-return-exclusion).

## IA-CJ7 — Legal Inverse For Finite Relation Lattices

**Status: Open structural interface; ordinary lattice generation is
insufficient.**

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

**Source:** [State Packet 06, active open interfaces](./state-packets/ia-state-packet-06.md#active-open-interfaces).
