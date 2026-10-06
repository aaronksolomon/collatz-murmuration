# IA14 Compute Direction 05 — Target-Activated Hard Edge

Date: 2026-08-25

Status: frozen compute-program companion; HC-0 completed; later phases were
analytically superseded or left without a nonvacuous theory gate by
`XRS-R22`--`XRS-R24`

Governing strategy:
[`IA Direction 14`](../directions/ia-directions-14.md), now frozen

Active strategy successor:
[`IA Direction 14.1`](../directions/ia-directions-14.1.md); no active compute
companion

Frozen predecessor:
[`IA13-CDIR-04`](./IA13-CDIR-04.md)

## 1. Structural Question

This companion asks how much exact state is required to preserve legal
continuation and the distinguished full-$D$ endpoint through a cut. It does
not search for a small state by default. It first constructs the complete
finite response object, then measures its exact quotient and attacks only
formally declared compressions with separating witnesses.

For

```math
n=u+z,\qquad 0<z<u,\qquad \gcd(u,z)=1,\qquad
D:=2^n-3^u>1,
\tag{IA14-CD05.1}
```

let

```math
\mathcal W_{u,z}:=\{w(L):L\in\mathcal L_{u,z}\}.
\tag{IA14-CD05.2}
```

Every phase must retain the hard corner

```math
\boxed{
D\times\text{distinguished target}\times\text{cyclic legality}
\times\text{cycle-forced support--height band}
\times\text{integral genealogy}.}
\tag{IA14-CD05.3}
```

A smaller coordinate is admissible only with an exact reconstruction rule,
a quantitative ambiguity bound tied to a stated theorem target, or preserved
equal-summary/different-endpoint witnesses.

## 2. Exact Finite Reference Coordinate

### 2.1 Prefix--suffix incidence

For an absolute cut $1\le j<n$, define the exact projections

```math
\mathcal P_j:=\{w[0:j]:w\in\mathcal W_{u,z}\},\qquad
\mathcal S_j:=\{w[j:n]:w\in\mathcal W_{u,z}\},
\tag{IA14-CD05.4}
```

and the legal-continuation matrix

```math
M_j(P,V):=\mathbf1_{\{PV\in\mathcal W_{u,z}\}}
\qquad(P\in\mathcal P_j,\ V\in\mathcal S_j).
\tag{IA14-CD05.5}
```

Each row and column is nonempty. Ordered suffix keys and a support bitset, or
the equivalent sorted suffix-key list, give a finite lossless representation
of every row. This is the exhaustive reference oracle; it is not yet a
scalable local presentation.

When prefixes are partitioned by $r:=|P|_1$ and by any additional exact cut
type, use only suffixes with $|V|_1=u-r$. Every proposed type must be audited
against (IA14-CD05.5). Endpoint heights or identifications may be omitted only
after equality with the reference incidence rows is proved on the declared
domain.

For a proposed schema $\tau_j:\mathcal P_j\to\mathfrak T_j$ that determines
$r(\mathfrak t):=|P|_1$ on each fiber, write

```math
\mathcal P_{j,\mathfrak t}
:=\{P\in\mathcal P_j:\tau_j(P)=\mathfrak t\},\qquad
\mathcal S_{j,\mathfrak t}
:=\{V\in\mathcal S_j:\exists P\in\mathcal P_{j,\mathfrak t},\
M_j(P,V)=1\}.
\tag{IA14-CD05.5a}
```

### 2.2 Exact affine separation

For $|P|=j$ and $|P|_1=r$,

```math
\rho(PV)=3^{u-r}\rho(P)+2^j\rho(V).
\tag{IA14-CD05.6}
```

Put

```math
\alpha_{j,r}(P):=[3^{u-r}\rho(P)]_D,\qquad
\beta_j(V):=[2^j\rho(V)]_D.
\tag{IA14-CD05.7}
```

The exact endpoint-response row is therefore

```math
R_j(P,V):=
\begin{cases}
[\alpha_{j,r}(P)+\beta_j(V)]_D,&M_j(P,V)=1,\\
\bot,&M_j(P,V)=0.
\end{cases}
\tag{IA14-CD05.8}
```

For prefixes of one fixed type, define $\equiv_{\mathrm{tr}}$ by equality of
$\bot$ supports plus a single additive residue $\delta$ satisfying
$[R_j(P,V)-R_j(P',V)]_D=\delta$ at every common non-$\bot$ entry. Then

```math
R_j(P,\cdot)\equiv_{\mathrm{tr}}R_j(P',\cdot)
\iff
M_j(P,\cdot)=M_j(P',\cdot),
\tag{IA14-CD05.9}
```

and the translating offset is

```math
\Delta_{\mathrm{tr}}
:=[\alpha_{j,r}(P)-\alpha_{j,r}(P')]_D.
\tag{IA14-CD05.10}
```

Thus the translation-reduced continuation shape is exactly a legal-incidence
row, while $\alpha_{j,r}(P)$ is the separately retained full-$D$ anchor. This
prevents raw endpoint diversity from being counted as shape complexity.

For $\zeta\in\{0,\ldots,D-1\}$, define

```math
\operatorname{TgtRel}_{j,\mathfrak t}^{\zeta}(P,V)
:=
\mathbf1_{\{
M_j(P,V)=1,\
[\alpha_{j,r}(P)+\beta_j(V)]_D=\zeta
\}}.
\tag{IA14-CD05.10a}
```

Legal-incidence class, anchor ambiguity, their joint pair, and the
target-parametric relation are distinct records. A $\zeta=0$ row on a
zero-free panel may be vacuous and is never interpreted alone.

### 2.3 Falsification predicates

For a proposed prefix summary $Q$, losslessness on the tested domain means

```math
Q(P)=Q(P')
\Longrightarrow
M_j(P,\cdot)=M_j(P',\cdot).
\tag{IA14-CD05.11}
```

Its first exact counterexample is

```math
(j,r,P,P',V),\qquad
Q(P)=Q(P'),\qquad
M_j(P,V)\ne M_j(P',V).
\tag{IA14-CD05.12}
```

For endpoint identifiability the stronger witness is

```math
(j,r,P,P'),\qquad
Q(P)=Q(P'),\qquad
\alpha_{j,r}(P)\ne\alpha_{j,r}(P')\pmod D.
\tag{IA14-CD05.13}
```

Every candidate type, local state, or method-class summary must declare which
of (IA14-CD05.11)--(IA14-CD05.13) it claims before computation.

## 3. Program Phases

### HC-0 — Reference construction and typing audit

Owner: Cross-Row Structure.

Outcome status: completed exact finite audit through $n=20$; $23{,}091$
legal words and $410{,}770$ incidences passed every population, injectivity,
numerator, affine-concatenation, and projected-incidence check. The failure
stream was empty. This does not open HC-1 automatically.

Construct $\mathcal W_{u,z}$, every selected $M_j$, the anchors
$\alpha_{j,r}$, and the responses (IA14-CD05.8) on existing exhaustive rows.
Independently verify legal-word population, prefix/suffix projections, affine
concatenation, nonempty incidence rows, canonical rooting, and exact recovery
of the direct endpoint residues.

**Purpose:** establish the finite reference for `IA-14/D8` and expose the
first omitted boundary coordinate in any proposed canonical local typing.

**Stop:** any population, legality, rooting, affine, or response mismatch
halts the phase. Preserve the first full word, cut, prefix, suffix, expected
value, and observed value. No complexity statistic is admissible before this
audit passes.

### HC-1 — Legal-incidence/anchor decomposition census

Owner: Cross-Row Structure, with Endpoint Image Tractability owning the
full-$D$ anchor audit.

Enter only after `IA-14/D2` fixes one canonical cut-typing schema $\tau_j$.
On the stored HC-0 population, minimize the exact incidence rows by equality
and retain, at each cut and canonical type,

```math
\left(
|\mathcal P_{j,\mathfrak t}|,
|\mathcal S_{j,\mathfrak t}|,
|\{M_j(P,\cdot):P\in\mathcal P_{j,\mathfrak t}\}|,
|\{\alpha_{j,r}(P):P\in\mathcal P_{j,\mathfrak t}\}|,
|\{(M_j(P,\cdot),\alpha_{j,r}(P))\}_P|
\right).
\tag{IA14-CD05.14}
```

Record the complete class-size distribution, not only its maximum or mean.
Within each incidence class retain the exact anchor multiplicities and every
target-parametric relation
$\operatorname{TgtRel}_{j,\mathfrak t}^{\zeta}$ requested by the
preregistration. Retain canonical root/rotation labels and the exact
support--height band separately.

**Purpose:** measure $\operatorname{LangComp}$, $\operatorname{AnchorAmb}$,
$\operatorname{JointComp}$, and declared $\operatorname{TgtComp}_{\zeta}$ on
the finite reference domain without calling language-only growth full-$D$
state complexity.

**Stop:** every complexity statistic is diagnostic unless its
preregistration names an independent upper bound, factorization consequence,
pointwise target implication, descent, or budgeted-method theorem. No outcome
opens higher rows automatically.

### HC-2 — Adversarial local-presentation audit

Owner: Cross-Row Structure.

Enter only for a mathematically specified local presentation whose state can
be evaluated without reconstructing the complete legal word family. Compare
it to the HC-0 oracle using (IA14-CD05.11). Eligible presentations must retain
absolute cut, remaining length and weight, required endpoint heights, and a
declared genealogy coordinate; bounded depth or state size is not presumed.

**Purpose:** find either a lossless scalable presentation or the exact
continuation that it erases.

**Stop:** the first witness (IA14-CD05.12) closes the stated presentation.
Revision requires a new analytic definition, not additional fitting. A
presentation that is lossless only on finite rows remains a finite outcome
until an exact proof or ambiguity theorem is supplied.

### HC-3 — Target-activated multiseam compatibility

Owner: Cross-Row Structure; theory-gated by HC-0 and an accepted exact cut
typing.

Enter only after a theory note defines the canonical cut type and the exact
multiseam state from integer target $x$, absolute cuts, endpoint heights,
rerooting, and `XRS-R20` displacements. For absolute cyclic cuts
$\mathbf j=(j_1,\ldots,j_m)$, let $\mathcal H_{\mathbf j}(x)$ be the exact
set of globally compatible target-activated block tuples. Compare it with
the cyclic join of its adjacent target-activated projections,

```math
\operatorname{Join}_2(\mathcal H_{\mathbf j}(x))
:=\left\{
(B_1,\ldots,B_m):
(B_q,B_{q+1})\in\pi_{q,q+1}(\mathcal H_{\mathbf j}(x))
\ \forall q\bmod m
\right\}.
\tag{IA14-CD05.15}
```

Retain absolute cuts, block weights, endpoint heights, rooted target anchors,
and the complete first tuple in
$\operatorname{Join}_2(\mathcal H_{\mathbf j}(x))\setminus
\mathcal H_{\mathbf j}(x)$. Higher-order joins require separate definitions.

**Purpose:** measure the exact failure of independent or pairwise seam
compatibility before attempting full cyclic activation.

**Stop:** one false global tuple falsifies sufficiency of the declared join.
Finite equality of a join and $\mathcal H_{\mathbf j}(x)$ does not promote a
multiseam theorem.

### HC-4 — Support--height conditioned scaling

Owner: IA synthesis, with raw generation in the workspace owning the
accepted scalable presentation.

Enter only after HC-2 supplies a lossless non-enumerative representation, or
a proved ambiguity bound sufficient for a declared closure bridge. Measure
only target-activated or joint continuation/anchor complexity within

```math
\mathcal L_{u,z}(s,H,k)
=\{L:\sigma(L)=s,\ \operatorname{ht}(L)=H,\
\operatorname{plat}_{\mathrm K}(L)=k\}.
\tag{IA14-CD05.16}
```

Retain row-normalized and absolute state counts, the complete band
population, and extremal witness profiles. Higher rows answer only a
preregistered growth, transition, or falsification question; row enlargement
alone is not a phase.

**Purpose:** test whether the cycle-facing support--height wall forces
growing continuation complexity or a rigid alternative.

**Stop:** if the scalable representation fails HC-0 on any overlap row, halt
and preserve the first discrepancy. A visual or fitted transition without a
predeclared exact statistic does not open further rows.

### HC-5 — Declared lossy-method adversaries

Owner: IA synthesis; theory-gated by a formal method-class definition.

Enter only after the theory note bounds total transcript information,
observation count, aggregate modulus information, total window coverage,
aggregate rank, adaptive rounds, root access, nonlinear composition, and
target access. For that one declared class, search only for witnesses
satisfying

```math
\operatorname{Summ}(L)=\operatorname{Summ}(L'),\qquad
\rho(w(L))\not\equiv\rho(w(L'))\pmod D.
\tag{IA14-CD05.17}
```

Preserve the complete inputs, every primitive summary component, composition
trace, and distinct full-$D$ endpoints.

**Purpose:** support a precisely delimited nonidentifiability theorem, not a
claim of universal analytic intractability.

**Stop:** computation may supply witnesses but cannot prove closure of
nonidentifiability under the class operations. That remains `IA-14/D6`.

## 4. Phase Dependencies

```mermaid
flowchart LR
    H0[HC-0 exact oracle] --> H1[HC-1 joint census]
    H0 --> H2[HC-2 local audit]
    H0 --> H3[HC-3 target multiseam]
    H2 --> H4[HC-4 conditioned scaling]
    H0 --> H5[HC-5 method adversaries]
```

HC-0 is complete. HC-1 requires canonical $\tau_j$; HC-3 requires a
target-activated multiseam state; HC-4 requires a lossless scalable
representation or a theorem-grade ambiguity bound with closure bridge; HC-5
requires an aggregate-budgeted method class before its witness search is
designed.

## 5. Controls And Witness Preservation

Every concrete preregistration must retain:

- exact row, $D$, canonical root, legal bridge, parity word, and population
  identity;
- absolute cut, prefix/suffix lengths and weights, and every used endpoint
  height or genealogy coordinate;
- ordered prefix and suffix keys or their reversible durable encodings;
- exact incidence support, anchor modulo full $D$, and direct endpoint check;
- $\operatorname{LangComp}$, $\operatorname{AnchorAmb}$,
  $\operatorname{JointComp}$, and target-parametric response data as separate
  fields;
- support, height, and Knight-plateau band where conditioning is used;
- the first separating suffix, false multiseam tuple, or
  equal-summary/different-anchor pair;
- exact exhaustive versus sampled status and the non-extrapolation boundary;
  and
- streaming counters, partial outputs, seeds, commands, and logs required by
  repository probe rules.

Fixed/subexponential moduli, target-blind controls, shallow windows, and
bounded-rank summaries may appear only inside a declared aggregate resource
budget. They never replace the full-$D$ reference coordinate.

## 6. Outcome Routing

| Outcome | Theory routing |
|---|---|
| Exact reference audit fails | Repair legality, rooting, typing, or affine arithmetic before any inference |
| Legal-incidence rows are nearly injective | Finite language-complexity boundary only; require a closure bridge under `IA-14/D4` |
| Legal-incidence quotient collapses | Require a proved factorization; retain the full-$D$ anchor and target relation under `IA-14/D4` |
| Local presentation loses a suffix | Close that presentation with (IA14-CD05.12) |
| Pairwise seams admit a false global tuple | Exact adversarial input to `IA-14/D3`; pairwise activation is insufficient |
| Incidence fails to determine the full-$D$ anchor | Close that summary's endpoint-identifiability claim with (IA14-CD05.13) |
| Conditioned exact complexity grows | Diagnostic input to `IA-14/D4` or `D5`; no closure or asymptotic claim without proof |
| Declared method class has an endpoint collision | Witness input to `IA-14/D6`; composition closure remains analytic |

## 7. Exclusions

This companion contains no BHC phase, ordinary closure census, broad zero
search, generic nonzero-collision survey, unconditioned small-ball test, or
ungated higher-row expansion. `IA13-CDIR-04/BD-2` is not transferred.

The exhaustive matrix $M_j$ is a finite truth object, not the desired
asymptotic explanation. Its raw row count, full word key, or enumeration
index cannot be presented as a compact continuation state.

## 8. Authorization Boundary

This file defines rationale, exact coordinates, dependencies, witnesses,
stops, and theory routing only. HC-0's exact panel, command, ceilings, and
artifacts are governed by its workspace preregistration and compute return.
Every further concrete phase requires explicit user approval and a new
workspace-local preregistration.
