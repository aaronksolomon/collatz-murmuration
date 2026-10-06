# Fiberwise RLL — Research Direction

Date: 2026-09-05

Status: active local exploratory direction; theorem-first; no computation
authorized; not an active IA strategy epoch

Theorem and notation basis:
[RLL results v3](../../../../rho-local-ladder/rho-local-ladder-results-v3.md),
[Fernández--Ibáñez/RLL comparison](../../../../rho-local-ladder/fernandez-ibanez-cmin-comparison.md),
[canonical IA symbols](../../../reference/ia-canonical-symbol-glossary.md),
[`EIS-R35`--`EIS-R36`](../../../certificate-closure/endpoint-image-tractability/results/endpoint-image-results.md),
and
[`CTF-E22`](../../../descent-completion/cap-tower-first-return/results/cap-tower-first-return-emp-results.md).

Local compute companion:
[`FRLL-CDIR-01`](../compute-directions/FRLL-CDIR-01.md).

## 1. Scope And Purpose

Fix the primary coprime positive domain

```math
u,z\in\mathbb Z_{>0},
\qquad
n=u+z,
\qquad
0<z<u,
\qquad
\gcd(u,z)=1,
\qquad
D=2^n-3^u>1.
\tag{FRLL-DIR.1}
```

Write $[w]$ for a parity necklace, $\mathbf g$ for its canonical temporal
zero-gap word, and $L(w)$ for its canonical legal bridge. In this coprime
domain every necklace is primitive, and `RLL-R5` proves that every
nonmechanical necklace has an RLL unit transfer that strictly increases
$\rho_{\min}$. Together with the unique mechanical maximizer, this already
gives finite ascent to the mechanical necklace.

The local problem is therefore not existence of coprime RLL ascent. Let
$\alpha$ be the inverse canonical Knight unit modulo $D$. The problem is the
interaction between the directed RLL geometry and

```math
\operatorname{EndRes}_D(L):=[\rho(w(L))]_D,
\qquad
E_D(I):=1+(\alpha-1)\sum_{g\in I}\alpha^g,
\qquad
\operatorname{Zero}_D(L)
:=\mathbf1_{\{\operatorname{EndRes}_D(L)=0\}},
\tag{FRLL-DIR.2}
```

Here $\operatorname{EndRes}_D$ is the canonical rooted residue and $E_D$ is
the EIS flat ideal endpoint. They are not the same label. `EIS-R6` and the
canonical zero identity show that they differ by one fixed row unit, so

```math
\begin{aligned}
\operatorname{EndRes}_D(L)=0
&\iff E_D(I(L))=0,\\
\operatorname{EndRes}_D(L)=\operatorname{EndRes}_D(L')
&\iff E_D(I(L))=E_D(I(L')).
\end{aligned}
\tag{FRLL-DIR.3}
```

The comparison does not treat an RLL path as a path of integer-admissible
words. The desired output is one of:

```math
\boxed{
\begin{aligned}
\text{fiber transversality:}&\quad
  \operatorname{EndRes}_D
  \text{ is injective on every RLL chain},\\
\text{typed return:}&\quad
  \text{an endpoint-return path forces legal containment or descent},\\
\text{zero localization:}&\quad
  \operatorname{Zero}_D(L)=1
  \Longrightarrow L\text{ belongs to a proper rank family},\\
\text{method boundary:}&\quad
  \text{rank data are target-blind, reconstructive, or non-firing}.
\end{aligned}}
\tag{FRLL-DIR.4}
```

Prime-$D$ robustness and row coprimality remain separately stated hypotheses.
The initial prime-$D$ collision control satisfies both; no conclusion is
extended to noncoprime sheet geometry here.

## 2. Exact Directed Object

For fixed $(u,z)$, let the vertices be cyclic zero-gap words with total gap
mass $z$. Declare

```math
[w]\longrightarrow_{\mathrm{RLL}}[w']
```

when $w'$ is obtained from $w$ by one `RLL-R3` unit transfer and

```math
\rho_{\min}([w'])>\rho_{\min}([w]).
\tag{FRLL-DIR.5}
```

This is the local RLL graph. On (FRLL-DIR.1):

1. $\rho_{\min}$ is a strict potential, so the graph is acyclic;
2. `RLL-R5` supplies an outgoing edge from every nonmechanical vertex; and
3. the mechanical necklace is the unique sink.

The first nontrivial lossy grade candidate is the longest remaining directed
depth

```math
\operatorname{depth}_{\mathrm{RLL}}([w])
:=
\max\left\{
k:
[w]=[w_0]\longrightarrow_{\mathrm{RLL}}\cdots
\longrightarrow_{\mathrm{RLL}}[w_k]=[w_{\mathrm{mech}}]
\right\}.
\tag{FRLL-DIR.6}
```

For every edge $[w]\to_{\mathrm{RLL}}[w']$,

```math
\operatorname{depth}_{\mathrm{RLL}}([w'])
<
\operatorname{depth}_{\mathrm{RLL}}([w]).
\tag{FRLL-DIR.7}
```

Shortest policy distance may also be measured, but it is not a strict grade
on every declared edge. Every candidate observation must state whether it is
$\rho_{\min}$, (FRLL-DIR.6), a selected-policy distance, local edge data, or
an accumulated transcript. These objects are not interchangeable.

## 3. One-Edge Firewall And Return Cocycle

Use a common rooted presentation in which the odd step moved by a unit
transfer is noninitial. If its physical exponent is $a$ and its remaining
ternary exponent is $b$, the rooted numerator definition gives

```math
\rho(w')-\rho(w)=\pm2^a3^b.
\tag{FRLL-DIR.8}
```

Since $\gcd(D,6)=1$, (FRLL-DIR.8) is nonzero modulo $D$. Hence

```math
[w]\longrightarrow_{\mathrm{RLL}}[w']
\quad\Longrightarrow\quad
\neg\bigl(
\operatorname{Zero}_D(L(w))=
\operatorname{Zero}_D(L(w'))=1
\bigr).
\tag{FRLL-DIR.9}
```

This is an exact algebraic preflight consequence of the rooted numerator
formula, not a promoted standalone result. It shows that the graph induced by
the zero fiber has no edges. Accordingly, **fiberwise RLL** means multi-step
endpoint-return geometry:

```math
[w_0]\longrightarrow_{\mathrm{RLL}}\cdots
\longrightarrow_{\mathrm{RLL}}[w_k],
\qquad
k\ge2,
\qquad
\operatorname{EndRes}_D(L(w_0))
=
\operatorname{EndRes}_D(L(w_k))
\iff
E_D(I(L(w_0)))=E_D(I(L(w_k))).
\tag{FRLL-DIR.10}
```

Every path audit must transport its edge increments into one declared common
root, retain all root-transition units, and verify the resulting full-$D$
cancellation. An equality of endpoint residues is not by itself legal-ideal
containment, positive integral realization, genealogy, or descent.

## 4. Primary Questions

### 4.1 Fiber transversality

For the reachability order generated by $\to_{\mathrm{RLL}}$, determine
whether

```math
[w]\ne[w'],
\qquad
[w]\preceq_{\mathrm{RLL}}[w']
\quad\Longrightarrow\quad
\operatorname{EndRes}_D(L(w))
\ne
\operatorname{EndRes}_D(L(w')).
\tag{FRLL-DIR.11}
```

A counterexample must retain a shortest return path and its exact transported
cocycle. Survival on a finite domain supplies a theorem target, not an
all-row statement.

### 4.2 Return versus legal containment

For an endpoint-return pair, compare RLL reachability with the canonical
ideal order on $I(L)$. The required descent connector is not merely

```math
\operatorname{EndRes}_D(L)=\operatorname{EndRes}_D(L').
```

It must additionally force a proper positive legal descendant, with
integrality, containment or another well-founded decrease, and genealogy all
proved in the same orientation. A reachable incomparable pair falsifies the
return-to-containment implication at once. A comparable endpoint pair missed
by RLL proves that the RLL order does not capture all neutral descent.

### 4.3 Rank, target information, and capacity

For each declared grade, measure its fibers and endpoint-label diversity.
Opposite target behavior inside one grade or transcript fiber proves only a
method boundary for that observation class. It does not translate the
canonical endpoint map or move zero.

Capacity becomes cycle-facing only after a separate theorem proves zero
membership. If the class is canonical, the required upper conclusion is
literal emptiness. A rooted bound below $n$ is relevant only after proving
that all $n$ rooted rotations of every hypothetical zero lie in the rooted
class. Density, finite sparsity, or a zero-free calibration row is
insufficient.

## 5. Outcome Tree

### `FRLL-0` — Graph and rank audit

| Branch | Exact discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| `FRLL-0P` | The coprime RLL graph, bridge map, endpoint type, and strict depth are coherent | Definitions, imported proofs, root checks, and grade fibers | `FRLL-1` |
| `FRLL-0R` | A useful grade or accumulated policy transcript reconstructs the endpoint phase or word | Explicit decoder and earliest reconstructing depth | `FRLL-K` |
| `FRLL-0A` | The proposed grade is only an injective relabeling of $\rho_{\min}$ or the word | Exact equivalence or decoder | Close that grade; retain the graph |
| `FRLL-0O` | The graph-to-bridge map fails or the proposed claim requires noncoprime geometry | Minimal type failure and exact missing extension | Terminal for this local domain |

### `FRLL-1` — Endpoint-return audit

| Branch | Exact discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| `FRLL-1R` | A repeated endpoint fiber contains an RLL-comparable pair | Shortest path, transported cocycle, grade data, and ideal relation | `FRLL-D` |
| `FRLL-1T` | Every repeated fiber in the exact domain is an antichain in RLL reachability | Complete queried-pair certificate and separated reachability cones | Fiber-transversality theorem target |
| `FRLL-1A` | One grade or proper transcript fiber carries distinct endpoint labels or opposite target behavior | Minimal alias pair and retained ambiguity | Grade does not determine the endpoint; `FRLL-K` only for a declared policy |
| `FRLL-1L` | Grade fibers show a nontrivial endpoint restriction without reconstruction | Exact finite law, extremizers, and missing theorem step | Theory refinement; no zero claim |
| `FRLL-1N` | The row has no repeated endpoint fiber or the zero-specific statistic does not fire | Exact empty/non-firing certificate | Advance only to the predeclared nonvacuous control |

### `FRLL-D` — Return and descent compatibility

| Branch | Exact discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| `FRLL-DC` | An RLL return forces a proper comparable legal pair and a typed positive descent | Path, ideals, containment, integral states, and genealogy proof | `FRLL-X` |
| `FRLL-DX` | An RLL return has incomparable endpoint ideals or otherwise fails the first typed descent map | Minimal return and first failed map | Close return-alone descent |
| `FRLL-DM` | A known comparable neutral pair is not RLL-reachable | Pair, reachability separation, and containment data | RLL order is incomplete for neutral descent |
| `FRLL-DN` | Returns exist but no uniform containment law or descent statistic survives | Complete counterfamily or surviving free mode | Terminal ambient return geometry |

### `FRLL-S` — Conditional severity

Entry requires a proved endpoint-independent class $\mathcal S_{n,u}$ and a
proved inclusion of every hypothetical zero in that class.

| Branch | Exact discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| `FRLL-SC` | The canonical class is empty, or a fully rooted class has cardinality below $n$ | Inclusion theorem and exact upper bound | `FRLL-X` |
| `FRLL-SX` | A threshold-size or positive-entropy legal family survives | Explicit injection and all free modes | Close that severity class; route modes to `FRLL-K` or `FRLL-D` |
| `FRLL-SU` | Exact lower and upper bounds leave a finite-width gap | Extremizers and exact gap | Theory refinement under the same inclusion theorem |

### `FRLL-K` — Decision and reconstruction

| Branch | Exact discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| `FRLL-KC` | A sound lossy policy rejects zero with nontrivial final transcript fibers | Policy, soundness proof, and terminal ambiguity | `FRLL-X` |
| `FRLL-KR` | Every successful declared policy reconstructs endpoint or word data | Decoder and earliest reconstruction theorem | Exact noncompression conclusion for the policy class |
| `FRLL-KN` | Every proper declared policy leaves a worst zero-compatible survivor | Survivor transcript or scalable family | Non-firing conclusion and exact missing primitive |

### `FRLL-C` — Compute gate

The local companion `FRLL-CDIR-01` records the first outcome-complete compute
program. It is not launch authorization. Every run requires a separate local
preregistration specifying the exact panel, inputs, hashes, command, resource
ceiling, streaming outputs, and all terminal dispositions.

No direct zero search or severity count opens merely because the compute
companion exists. The initial computations use nonzero repeated endpoint
fibers as mechanism controls and retain the explicit boundary that they do
not test zero membership.

### `FRLL-X` — Program-level export

A local theorem is exportable for later program-level reconciliation only if
it states:

1. whether its domain is rooted, canonical, coprime, prime-$D$, or composite;
2. whether it is necessary for a hypothetical integer cycle witness;
3. which absolute endpoint information it uses;
4. whether its observation and full transcript are lossy;
5. every positivity, integrality, legality, containment, genealogy, and
   Archimedean-window hypothesis; and
6. the exact first failed map outside its proved scope.

The local workspace does not select or track a program-level debt.

## 6. Work Order

1. Freeze the graph, bridge, root-transport, and depth definitions.
2. Audit the smallest certified repeated endpoint row in the prime coprime
   hard corner for directed RLL return and grade aliases.
3. If transversality survives there, audit the first certified row containing
   comparable repeated endpoint pairs.
4. Convert the outcome into either a shortest return-cocycle problem, a
   chainwise endpoint-injectivity theorem target, or an exact
   return-versus-containment boundary.
5. Consider zero localization or severity only after a symbolic inclusion
   statement has been formulated and passed an adversarial lower-capacity
   audit.
6. Consider adaptive decision only after its observation algebra and
   transcript semantics are fixed.

## 7. Stop Conditions

Pause with a precise local conclusion if any of the following occurs:

- endpoint return is common but independent of legal containment;
- comparable neutral pairs are systematically missed by RLL reachability;
- RLL depth is target-blind on a scalable legal family;
- useful rank resolution or its transcript reconstructs endpoint or word;
- zero localization cannot be stated without importing the endpoint itself;
- a zero-necessary rank class retains threshold capacity; or
- an exportable connector is proved, in which case broader adoption requires
  a separate strategy reconciliation.

The intended product is one sharp fiber-order connector or one sharp method
boundary, not a reopening of the general mixed-return RLL conjecture.
