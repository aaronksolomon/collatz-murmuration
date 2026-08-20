# Integer Admissibility Directions 12 — Modulus-Scale Target Fibers

Date: 2026-08-19

Status: active working IA direction; verified strategy reconciliation; not a
proof claim

Supersedes:
[`ia-directions-11.md`](./ia-directions-11.md)

Major-reset source and verification:

- [`target-anchored mass/CRT reset`](../snapshots/ia-mass-crt-reset-2026-08-18.md)
- [`mass/target theory-return audit`](../endpoint-image-tractability/EIS-mass-return-audit.md)
- [`modulus-scale theory-return audit`](../endpoint-image-tractability/EIS-D12-return-audit.md)

Active workspace:
[`Endpoint Image Tractability`](../endpoint-image-tractability/)

Active local strategy:
[`EIS Direction 01`](../endpoint-image-tractability/directions/eis-directions-01.md)

Current theorem layer:
[`Endpoint Coverage And Synchronization Results`](../endpoint-image-tractability/endpoint-image-results.md)

## 1. Epoch Change

Direction 11 established the exact endpoint pair decomposition, automatic
small-divisor coverage, and CRT coverage complex. The subsequent exact and
sampled probes show that raw collision geometry is not the correct primary
scale: the pair decomposition reindexes the full quadratic domain, component
counts can be large, and exact positive-mass refinements change component
size without changing arithmetic content.

The promoted `EIS-R6`--`EIS-R10` package gives the sharper organizing
principle:

```math
\boxed{
\text{prove that the injective legal integer-mass code avoids its
distinguished coset by exposing a target or synchronization obstruction}.}
```

Direction 12 therefore replaces raw collision classification by target-
anchored mass coding, refinement-reduced circuits, CRT synchronization, and
row-scale anchored complexity. This is a material strategy change and a new
sequential epoch.

### 1.1 In-Epoch Modulus-Scale Reconciliation

The promoted `EIS-R11`--`EIS-R15` package sharpens, but does not replace, the
Direction-12 target. Fixed moduli are asymptotically equidistributed;
canonical cubes force their target fibers to contain Boolean mobility and
both lattice-pass and lattice-fail configurations; translated signatures are
shape-determined; and non-alias full-$D$ neutrality requires macroscopic
shape capacity. The unresolved edge begins when the modulus grows with the
row.

Direction 12 therefore remains the active IA epoch, now organized by

```math
\boxed{
\text{growing-modulus affine return, full-$D$ maximum multiplicity,
macroscopic neutrality, and anchored compression}.}
\tag{IA-12.0}
```

Small-modulus CRT geometry is retained as a divisor-occupancy description,
not as the primary proof architecture. Fast-moving details live in EIS
Direction 01; no IA Direction 13 or state-packet refresh is created.

## 2. Exact Organizing Objects

Assume throughout the positive coprime row context

```math
n=u+z,
\qquad0<z<u,
\qquad\gcd(u,z)=1,
\qquad D=2^n-3^u>1.
\tag{IA-12.1}
```

Let $\mathcal J_{u,z}$ be the legal order-ideal lattice and let
$E_M(I)$ be the promoted flat endpoint modulo $M\mid D$.

### 2.1 Injective positive-mass code

For $g=\Phi(a,b)$, use the canonical normalized mass

```math
s_+(g)=\frac{2^{u+a-b}3^b}{24},
\qquad
S_+(A)=\sum_{g\in A}s_+(g).
\tag{IA-12.2}
```

`EIS-R6` proves, for every $M>1$ dividing $D$,

```math
E_M(I)=1+\kappa_MS_+(I),
\qquad
E_M(I)=0\iff
S_+(I)\equiv\operatorname{Tgt}_{S_+}(M)\pmod M,
\tag{IA-12.3}
```

where $\kappa_M$ is a unit and
$\operatorname{Tgt}_{S_+}(M)=-\kappa_M^{-1}$. It also proves

```math
\rho_{\mathrm{mech}}-\rho(w(L))=4S_+(I(L)),
\tag{IA-12.4}
```

and fixed-row injectivity of $I\mapsto S_+(I)$. Thus collisions are nonzero
$D$-wraps of one exact integer code; the scalar does not compress the legal
language.

### 2.2 Primitive shape capacity and mass refinement

`EIS-R7` proves the local equality

```math
s_{a,b}=s_{a,b-k}+\sum_{i=1}^ks_{a-1,b-i}
\qquad(a\ge2,\ 1\le k\le b-1).
\tag{IA-12.5}
```

Raw component size, raw support, and exponent span before refinement are not
stable arithmetic complexities. A refinement-reduced circuit is an active
theorem target, not yet a canonical object: no terminating or confluent
rewrite system has been proved.

Every EIS-R2 circuit has the exact signed form

```math
\sum_C\varepsilon_CS_+(C)=mD.
\tag{IA-12.6}
```

OAC descent requires a one-sided contained upper filter, not merely
(IA-12.6). On the cycle-facing first-crossing branch, `OAC-R13` additionally
requires $m\not\equiv1\pmod8$ and excludes $m=1$. Any return from signed
circuits to descent therefore needs a legal rectification theorem.

`EIS-R12` now separates exact aliases from genuine modular wraps. For a
finite signed cell configuration $\xi$,

```math
D\mid S_+(\xi),\quad W_{+,\mathrm{prim}}(\xi)\ne0
\Longrightarrow
\log_2D
\le
\log_2\|\xi\|_1
+\operatorname{span}_{a-b}(\xi)
+(\log_2 3)\operatorname{span}_b(\xi).
\tag{IA-12.6a}
```

Bounded and sublogarithmic non-alias full-$D$ motifs are therefore closed.
The remaining circuit/containment problem is necessarily row-scale, apart
from exact integer aliases with $W_{+,\mathrm{prim}}(\xi)=0$.

### 2.3 Modulus-scale target fibers and affine return

By `EIS-R8`, profile-dependent unit gauges preserve zero and
$\gcd(D,E_D(I))$ but can change nonzero collision fibers. The intrinsic
endpoint quotient is therefore coverage by divisors of $D$, not the ordinary
nonzero fiber partition.

Write $D=\prod_{i=1}^rq_i$ with full prime powers $q_i=p_i^{e_i}$ and put

```math
Z_i:=\{I\in\mathcal J_{u,z}:E_{q_i}(I)=0\}
=\{I:S_+(I)\equiv\operatorname{Tgt}_{S_+}(q_i)\pmod{q_i}\}.
\tag{IA-12.7}
```

Then the promoted CRT complex is the nerve

```math
\operatorname{CovCx}_{u,z}
=\left\{S\subseteq\{1,\ldots,r\}:\bigcap_{i\in S}Z_i\ne\varnothing\right\}.
\tag{IA-12.8}
```

`EIS-R11` proves that this complex is exactly the divisor-hit function on
products of full prime powers:

```math
Z_{\prod_{i\in S}q_i}=\bigcap_{i\in S}Z_{q_i}.
\tag{IA-12.9}
```

It also proves that target pairs have simultaneous meet/join outcomes.
`EIS-R13` shows that for $M\ll z$ the target fiber contains large Boolean
sublattices and forced closure failures. Thus minimal-nonface cardinality and
small-modulus lattice topology are not primary exclusion parameters.

For each fixed $M>1$, `EIS-R14` proves

```math
\operatorname{Hit}_{u,z}(M)
=
\frac{N_{u,z}}M
+O_M\!\left(N_{u,z}e^{-c_Mn}\right)
\tag{IA-12.9a}
```

when the weight density stays in a compact subinterval of $(0,1)$. The
constants are not uniform in growing $M$. The active analytic edge is to
quantify this loss of mixing as $M$ moves toward $D$.

### 2.4 Target-anchored polynomial and loss budget

For nonempty legal $I$, `EIS-R9` defines

```math
A_I(Y):=Y^n\sum_{g\in I}Y^g-\sum_{j=0}^{z-1}Y^j
\tag{IA-12.10}
```

and proves

```math
E_D(I)=0\iff A_I(\alpha)=0\pmod D.
\tag{IA-12.11}
```

The polynomial has one dense negative block, an $u$-term zero corridor, and
shifted legal positive support. On every fixed positive Bezout ray, its
rational representative is strictly negative and closure produces a
strictly positive cleared multiple of $D$.

Near the critical slope, `EIS-R10` gives the operative analytic budget

```math
c_*=1-H_2(1/\log_2 3)=0.0500444728116696\ldots.
\tag{IA-12.12}
```

A target-specific hit bound with effective loss exponent $\eta<c_*$ forces
eventual exclusion. The complete canonical-cube cover loses
$0.2011825467\ldots n$ beyond this budget and is not an eligible absolute
globalization.

## 3. Established Boundary

The verified stack now fixes the following distinctions:

| Mechanism | Exact boundary | Direction-12 disposition |
|---|---|---|
| Raw meet--join/component enumeration | `EIS-R2` reindexes all pairs; `EIS-R11` forces simultaneous target meet/join outcomes | Stop separate meet/join sampling; retain the component dictionary only for exact alias structure. |
| Combined shape/residue signatures | `EIS-R12` makes normalized increments a deterministic function of translated shape and $M$ | Closed as an independent search object. |
| Bounded non-alias circuits | `EIS-R12` forces logarithmic-in-modulus weighted shape capacity | Closed for bounded/sublogarithmic full-$D$ motifs; row-scale support remains. |
| Unanchored nonzero collision fibers | `EIS-R3` and `EIS-R8` show target blindness and unit-gauge dependence | Demoted; no zero-specific inference without an anchor. |
| Fixed determinant divisors | `EIS-R14` gives asymptotic density $1/M$; `EIS-R13` forces target mobility and closure failure | Closed for exclusion at fixed $M$; quantify the growing-$M$ transfer gap. |
| CRT minimal-nonface cardinality | `EIS-R11` identifies the complex with the divisor-hit function; prime-$D$ rows have no synchronization complexity | Demoted from P0; retain divisor occupancy across modulus scale. |
| Fixed and sublinear fixed-ray cores | `XRS-R18` excludes eventual vanishing and gives growing uncovered cofactor | Closed; only row-scale moving legal support remains. |
| Signed $mD$ exchange | `EIS-R6` identifies the integer mass equation; OAC requires contained one-sided neutrality | Requires rectification or exclusion, not more raw pair counting. |
| Complete canonical-cube globalization | `EIS-R10` quantifies overlap beyond the entire sparse-support budget | Closed for absolute complete-cover aggregation. |
| Ambient principal rectangles | `EIS-R15` factors their mass and fixes the decoded prefix valuation | Retained as a narrow P1 branch; truncated and multi-generator filters remain open. |

The finite evidence does not promote an asymptotic law. The complete
$n\le23$ census has two off-diagonal collisions, both one primitive $D$-wrap
modulo an exact refinement; the thirteen-row CRT panel has minimal nonfaces
of orders one and two; the high-row adversarial sample has no full-$D$
collision and only attained proper-gcd records. These are supporting probe
outcomes, not zero-avoidance results.

## 4. Active Program

### A. Growing-Modulus Affine Gap — P0

Quantify the fixed-$M$ spectral gap in `EIS-R14` as a function of $M$ and
determine the largest $M=M(n)$ regime with a useful pointwise coefficient
estimate. Fixed-modulus equidistribution alone has no full-$D$ force.

### B. Rooted Maximum Multiplicity — P0

Prove $\max_{r\bmod D}N_{\rho,D}^{\mathrm{root}}(r)<n$, or a zero-specific
variant. By `EIS-R14c`, either estimate excludes the distinguished zero. A
global second moment is insufficient without a maximum-fiber or inverse
upgrade.

### C. Macroscopic Neutrality And Containment — P0

Upgrade the `EIS-R12` capacity gate to a legal theorem: either produce an
OAC-compatible neutral move from every hypothetical full-$D$ target or
exclude every row-scale candidate on a stated class. Exact integer aliases
and non-alias modular wraps must remain separate.

### D. Target-Anchored Polynomial Compression — P0

Exploit the one-sign-change structure, the $u$-term zero corridor, and legal
semimodule support of $A_I$. The target is a norm, resultant, recurrence, or
selected-resolution bound with total overhead below $c_*n+o(n)$. Generic
unanchored polynomial norms do not re-enter.

### E. Principal Rectangles And Refinement Quotient — P1

Classify the contained ambient rectangles allowed by `EIS-R15` and the OAC
higher-skip restrictions. Separately, use the existing $(13,8)$ mass-class
ledger to decide whether oriented `EIS-R7.1` moves generate each class and
have one unique sink. Do not assume a quotient before this gate.

### F. Divisor Occupancy And Row-Scale Moving Cores — P1

Compare $\operatorname{Hit}_{u,z}(M)$ with $N_{u,z}/M$ across the divisor
scale, and extend `XRS-R18` beyond fixed/sublinear degree. Occupancy is a
transition diagnostic, not a proof architecture by itself.

## 5. Active Debts

| ID | Status | Exact debt | Discharge condition |
|---|---|---|---|
| IA-12/D1 | P0 | Growing-modulus affine gap | Give explicit $M$-dependence for the `EIS-R14` pointwise coefficient estimate and reach a nontrivial growing-$M$ regime. |
| IA-12/D2 | P0 | Rooted maximum multiplicity | Prove the zero fiber, or every rooted numerator fiber, has size below $n$ at modulus $D$. |
| IA-12/D3 | P0 | Macroscopic neutrality and containment | Convert every row-scale full-$D$ neutral configuration in a stated class to an OAC-compatible move, or exclude its legal realization. |
| IA-12/D4 | P0 | Anchored polynomial compression | Bound the positive cleared anchored integer or an equivalent target functional strongly enough to exclude divisibility by $D$. |
| IA-12/D5 | P1 | Principal rectangle and refinement gate | Classify `EIS-R15` rectangles and decide generation/confluence of `EIS-R7.1` on the existing exact mass classes. |
| IA-12/D6 | P1 | Divisor occupancy and moving cores | Locate the growing-modulus transition and prove or exclude degree-$\Omega(n)$ fresh-cofactor absorption. |
| IA-12/D7 | Synthesis | Full-$D$ target exclusion | Prove the mass target coset is missed on a stated infinite cycle-facing row class. |
| IA-12/D8 | Separate | Signed and noncoprime branches | Preserve their typed theorem stacks; transfer only through a new proved interface. |

## 6. Theory Sequence

1. Quantify the `EIS-R14` spectral gap in $M$ and isolate its first
   nonuniform obstruction.
2. Convert the rooted zero-multiple identity into a pointwise or
   maximum-fiber target at modulus $D$.
3. Strengthen `EIS-R12` from capacity to legal containment or exclusion for
   row-scale neutral configurations.
4. Retain anchored-polynomial compression as an independent route and compare
   every globalization against the explicit $c_*$ loss budget.
5. Run the refinement sink audit only after its separate computation gate;
   retain the quotient program only if generation and canonical reduction
   survive.

## 7. Computation Gate

No computation is active. The four Direction-12 audits and the high-row
witness series are complete. Meet/join, chain-convexity, and combined
shape/residue-signature sampling are closed by `EIS-R11`--`EIS-R13`.

The one immediately eligible local computation is an existing-data rewrite-
graph audit on the $(13,8)$ exact mass classes: decide whether oriented
`EIS-R7.1` moves connect each class and give a unique sink. It still requires
separate user authorization and preregistration.

Every probe must retain exact domain, root convention, arithmetic model,
streamed raw outputs, falsification rule, and non-extrapolation boundary.

Any divisor-occupancy computation must state its modulus-growth regime and
comparison to $N_{u,z}/M$. Absence of a zero or collision in a finite panel
promotes nothing by itself.

## 8. Direction 11 Disposition

| Direction 11 debt | Direction 12 disposition |
|---|---|
| D1 collision-circuit spectrum | Exact formalism discharged; raw spectrum demoted and replaced by refinement-stable circuits plus rectification. |
| D2 stratified endpoint laws | Narrowed to intrinsic mass, target coset, CRT face type, and proved refinement complexity. |
| D3 conditional noncompression | Unit-gauge orbit theorem promoted; $S_+$ proved injective and therefore not a compression. |
| D4 modular near-kernels | Fixed-$M$ mixing is now proved; the active replacement is the growing-modulus affine gap and full-$D$ maximum multiplicity. |
| D5 fresh cofactors | Fixed/sublinear fixed-ray branch remains discharged; row-scale anchored moving cores remain. |
| D6 distinguished target | Reactivated through $A_I$, $\operatorname{Tgt}_{S_+}(D)+D\mathbb Z$, and the $c_*$ loss budget. |
| D7 separate branches | Retained unchanged. |

Direction 11 remains frozen as the provenance of the endpoint-coverage and
collision-formalism epoch. State Packet 12.3 remains frozen.
