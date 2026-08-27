# Integer Admissibility Directions 14 — Target-Activated Hard Edge

Date: 2026-08-25

Status: frozen IA strategy epoch; superseded on 2026-08-26 by the
theorem-driven Direction 14.1 delta

Immediate successor, now frozen:
[`IA Direction 14.1`](./ia-directions-14.1.md)

Current active epoch:
[`IA Direction 14.2`](./ia-directions-14.2.md)

Accepted reset:
[`IA hard-edge state-complexity reset`](../snapshots/ia-hard-edge-reset-2026-08-25.md)

Review reconciliation:
[`IA-14 target-activation review`](../snapshots/ia14-review-2026-08-25.md)

Frozen predecessor:
[`IA Direction 13`](./ia-directions-13.md)

Frozen compute companion:
[`IA14-CDIR-05`](../compute-directions/IA14-CDIR-05.md); HC-0 completed and
the later phases were analytically superseded or left without a nonvacuous
theory gate

Theorem basis:
[`RWZ-R1`, `RWZ-R20`, `RWZ-R24`, and `RWZ-R29`--`RWZ-R30`](../root-word-zero-exclusion/root-word-zero-exclusion-results.md),
[`XRS-R20`--`XRS-R21`](../cross-row-structure/cross-row-structure-results.md),
[`EIS-R26`--`EIS-R34`](../endpoint-image-tractability/endpoint-image-results.md),
[`SDP-R18l`](../signed-descent-polygon/signed-descent-polygon-results.md),
and
[`BHC-R11`--`BHC-R13`](../borel-hall-categorification/borel-hall-results.md).

## 1. Reviewed Epoch Boundary

The hard-edge reset is retained:

```math
\boxed{
\text{full determinant}
\times
\text{distinguished target}
\times
\text{cyclic legality}
\times
\text{cycle-forced large/growing support}
\times
\text{correlated integral state genealogy}.}
\tag{IA-14.1}
```

Its first formulation over-weighted translation-reduced continuation shape.
The completed HC-0 algebra makes the correction exact:

```math
\boxed{
\text{endpoint response}
=
\text{legal-continuation incidence}
+
\text{absolute full-}D\text{ anchor}.}
\tag{IA-14.2}
```

After quotienting by translation, only legal incidence remains. Its growth is
a language-complexity statement, not by itself a zero-facing obstruction.
Direction 14 is therefore recentered on:

1. the exact RWZ zero projector and affine-positive-girth problem;
2. target-activated multiseam compatibility;
3. a joint incidence/anchor decomposition used diagnostically unless joined
   to an explicit closure bridge;
4. cycle-forced support--height conditioning; and
5. one precisely resource-bounded lossy method class.

Compactness, bounded state, and low rank remain theorem debts rather than
default models. However, `XRS-R21` proves only that uniformly bounded
backward-trace multiplicity is false. Its structured growing family does not
exclude a bounded-description formula or bounded-parameter generator.

## 2. Common Context And Admission Rule

Assume

```math
n=u+z,\qquad 0<z<u,\qquad \gcd(u,z)=1,\qquad
D:=2^n-3^u>1.
\tag{IA-14.3}
```

Let $\mathcal L_{u,z}$ be the canonical legal bridge language and

```math
\mathcal W_{u,z}:=\{w(L):L\in\mathcal L_{u,z}\}.
\tag{IA-14.4}
```

Put

```math
\operatorname{CanZero}_{u,z}(D)
:=\{W\in\mathcal W_{u,z}:D\mid\rho(W)\},\qquad
\operatorname{Hit}_{u,z}(D)
:=|\operatorname{CanZero}_{u,z}(D)|.
\tag{IA-14.4a}
```

The second equality agrees with the canonical legal-endpoint definition of
$\operatorname{Hit}_{u,z}(D)$ through the legal-word/ideal bijection.

A new reduction, invariant, or computation is admitted only if it:

1. preserves the full interface (IA-14.1);
2. proves a quantitative ambiguity or resource bound tied to a declared
   closure implication;
3. gives a sound distinguished-target implication on an infinite or exactly
   delimited cycle-facing family; or
4. proves incompleteness of a formally defined, aggregate-budgeted method
   class with exact adversarial witnesses.

Fixed or subexponential moduli, shallow windows, bounded-rank relations,
target-blind averages, and ordinary closure invariants receive no priority
without an aggregate information budget. Many individually small summaries
may jointly reconstruct the full residue or word.

## 3. Primary Zero-Facing Spine

### 3.1 Exact zero projector

Let

```math
N_{\rho,D}^{\mathrm{root}}(0)
:=
\left|\left\{
w\in\{0,1\}^n:
|w|_1=u,\ \rho(w)\equiv0\pmod D
\right\}\right|.
\tag{IA-14.5}
```

By `RWZ-R1` and `RWZ-R24`,

```math
\boxed{
N_{\rho,D}^{\mathrm{root}}(0)
=n|\operatorname{CanZero}_{u,z}(D)|
=n\operatorname{Hit}_{u,z}(D).}
\tag{IA-14.6}
```

Equivalently, for the fixed-composition affine maps

```math
T_0(x):=\frac x2,\qquad
T_1(x):=\frac{3x+1}{2},
\tag{IA-14.7}
```

and $W=w_0\cdots w_{n-1}$, write
$T_W:=T_{w_{n-1}}\circ\cdots\circ T_{w_0}$. Because $D$ is odd, these maps
are well-defined on $\mathbb Z/D\mathbb Z$. The zero fiber is exactly the set
of length-$n$, weight-$u$ binary words whose $T_W$ is the identity modulo
$D$. Hence

```math
\boxed{
N_{\rho,D}^{\mathrm{root}}(0)<n
\iff
\operatorname{Hit}_{u,z}(D)=0}
\tag{IA-14.O1}
```

is exact row exclusion. Direct affine-positive-girth or identity-return
inversion is the first P0 route.

### 3.2 Existing target-activated rigidity

On the displayed first-surviving row, `RWZ-R20` proves that every
hypothetical affine-identity word has maximal cyclic factor complexity for
every length $\ell\ge z+24$. Explicitly, with
$\operatorname{Cyc}_{\ell}(W;j):=w_j\cdots w_{j+\ell-1}$ under cyclic
indices, put
$p_W^{\mathrm{cyc}}(\ell):=|\{\operatorname{Cyc}_{\ell}(W;j):
j\in\mathbb Z/n\mathbb Z\}|$; then

```math
T_W=\operatorname{id}\pmod D
\Longrightarrow
p_W^{\mathrm{cyc}}(\ell)=n.
\tag{IA-14.8}
```

This is stronger zero activation than all-language entropy, but it does not
exclude the word or prove affine positive girth. It becomes closing only
with an incompatible legal-language upper bound, factorization consequence,
pointwise target estimate, or descent.

## 4. Target-Activated Multiseam State

For a word $W$, integer target state $x$, and cut $W=UV$, define

```math
\operatorname{Def}_x(W)
:=\rho(W)-x(2^{|W|}-3^{|W|_1}).
\tag{IA-14.9}
```

`XRS-R20` gives

```math
\operatorname{Def}_x(UV)=0
\iff
\frac{\operatorname{Def}_x(U)}{2^{|U|}}
=-
\frac{\operatorname{Def}_x(V)}{3^{|V|_1}}
\in\mathbb Z.
\tag{IA-14.10}
```

For a hypothetical zero with $x=\rho(w)/D\in\mathbb Z_{>0}$, every physical
cut has an integral displacement

```math
\operatorname{Disp}_j(w;x):=T_{w[0:j]}(x)-x,
\qquad
\operatorname{Disp}_0=\operatorname{Disp}_n=0.
\tag{IA-14.11}
```

After a canonical cut type is fixed, let $\mathbf h_j^{(\tau)}$ denote all
endpoint-height data that it prescribes at physical cut $j$. The active
multiseam debt is to characterize the simultaneously attainable cyclic field

```math
\left(
j,\ |w[0:j]|_1,\ \mathbf h_j^{(\tau)},\ x,\
\operatorname{Disp}_j(w;x)
\right)_{j\in\mathbb Z/n\mathbb Z},
\tag{IA-14.12}
```

with absolute cuts, the canonical legal heights required by the chosen
cut-typing schema, rerooting, and the distinguished target retained.
Independent seams and bounded multiplicity are not presumed.

The sought alternative is

```math
\boxed{
D\mid\rho(w),\ x>0
\Longrightarrow
\begin{cases}
\text{a pointwise contradiction},\\
\text{a rigid/factorized target-activated family},\\
\text{an incompatible state-complexity bound},\\
\text{or a proper positive legal descent}.
\end{cases}}
\tag{IA-14.O2}
```

Exhaustiveness of the alternative is part of the theorem debt.

## 5. Joint Continuation Decomposition

### 5.1 Exact finite reference

For an absolute cut $1\le j<n$, let

```math
\mathcal P_j:=\{w[0:j]:w\in\mathcal W_{u,z}\},\qquad
\mathcal S_j:=\{w[j:n]:w\in\mathcal W_{u,z}\},
\tag{IA-14.13}
```

and

```math
M_j(P,V):=\mathbf1_{\{PV\in\mathcal W_{u,z}\}}.
\tag{IA-14.14}
```

The exhaustive construction is automatically finite and lossless. The real
definition debt is a canonical cut-typing schema $\tau_j$, followed by a
uniform non-enumerative factorization of both incidence and anchor from local
bridge coordinates. Until $\tau_j$ is fixed, arbitrary refinement or
coarsening makes a typed complexity noncanonical.

Once a schema $\tau_j:\mathcal P_j\to\mathfrak T_j$ is fixed, it must
determine $r(\mathfrak t):=|P|_1$ on each fiber. Write

```math
\mathcal P_{j,\mathfrak t}
:=\{P\in\mathcal P_j:\tau_j(P)=\mathfrak t\},\qquad
\mathcal S_{j,\mathfrak t}
:=\{V\in\mathcal S_j:\exists P\in\mathcal P_{j,\mathfrak t},\
M_j(P,V)=1\}.
\tag{IA-14.14a}
```

For $P\in\mathcal P_{j,\mathfrak t}$ and
$r:=r(\mathfrak t)$, put

```math
\alpha_{j,r}(P):=[3^{u-r}\rho(P)]_D,\qquad
\beta_j(V):=[2^j\rho(V)]_D.
\tag{IA-14.15}
```

Then

```math
R_j(P,V)=
\begin{cases}
[\alpha_{j,r}(P)+\beta_j(V)]_D,&M_j(P,V)=1,\\
\bot,&M_j(P,V)=0.
\end{cases}
\tag{IA-14.16}
```

For $P,P'\in\mathcal P_{j,\mathfrak t}$, write
$R_j(P,\cdot)\equiv_{\mathrm{tr}}R_j(P',\cdot)$ when their $\bot$ supports
agree and one $\delta\in\{0,\ldots,D-1\}$ satisfies

```math
[R_j(P,V)-R_j(P',V)]_D=\delta
```

at every common non-$\bot$ entry. Then

```math
R_j(P,\cdot)\equiv_{\mathrm{tr}}R_j(P',\cdot)
\iff
M_j(P,\cdot)=M_j(P',\cdot).
\tag{IA-14.17}
```

The translating residue is
$\delta=[\alpha_{j,r}(P)-\alpha_{j,r}(P')]_D$.

### 5.2 Four distinct complexity objects

For each fixed canonical type, define:

```math
\operatorname{LangComp}(n,u)
:=
\max_{j,\mathfrak t}
\log_2
\left|
\{M_j(P,\cdot):P\in\mathcal P_{j,\mathfrak t}\}
\right|,
\tag{IA-14.18}
```

```math
\operatorname{AnchorAmb}(n,u)
:=
\max_{\substack{j,\mathfrak t\\P_0\in\mathcal P_{j,\mathfrak t}}}
\log_2
\left|
\left\{
\alpha_{j,r}(P):
P\in\mathcal P_{j,\mathfrak t},\
M_j(P,\cdot)=M_j(P_0,\cdot)
\right\}
\right|,
\tag{IA-14.19}
```

```math
\operatorname{JointComp}(n,u)
:=
\max_{j,\mathfrak t}
\log_2
\left|
\{(M_j(P,\cdot),\alpha_{j,r}(P)):
P\in\mathcal P_{j,\mathfrak t}\}
\right|.
\tag{IA-14.20}
```

For every target representative $\zeta\in\{0,\ldots,D-1\}$, define the target
relation

```math
\operatorname{TgtRel}_{j,\mathfrak t}^{\zeta}(P,V)
:=
\mathbf1_{\{
M_j(P,V)=1,\
[\alpha_{j,r}(P)+\beta_j(V)]_D=\zeta
\}},
\tag{IA-14.21}
```

and

```math
\operatorname{TgtComp}_{\zeta}(n,u)
:=
\max_{j,\mathfrak t}
\log_2
\left|
\left\{
\operatorname{TgtRel}_{j,\mathfrak t}^{\zeta}(P,\cdot):
P\in\mathcal P_{j,\mathfrak t}
\right\}
\right|.
\tag{IA-14.21a}
```

The former `ShapeComp` is $\operatorname{LangComp}$; the former full response
`StateComp` is $\operatorname{JointComp}$. These replacements prevent a
language-only invariant from being described as full-$D$ hard-edge
complexity. A bare persistent `ZeroComp` is not adopted: the $\zeta=0$
relation can collapse vacuously on a zero-free finite row. It must be used
parametrically in $\zeta$, conditionally under a hypothetical zero, or
through the displacement field (IA-14.12).

### 5.3 Closure-bridge rule

A lower bound such as

```math
\operatorname{LangComp}(n,u)=\Omega(n)
\tag{IA-14.22}
```

is a meaningful language-complexity theorem but is not itself a closure
route. Every complexity target must name at least one bridge:

1. an independent upper bound incompatible with a cycle-forced lower bound;
2. a repeated-state or factorization consequence;
3. a pointwise distinguished-target bound;
4. a proper positive legal descent; or
5. a precisely delimited method-class impossibility theorem.

Without such a bridge, the computation is diagnostic and may not control
program priority.

## 6. Support--Height Conditioning

For a legal bridge, retain

```math
\sigma(L):=|\{t:L_t>0\}|,\qquad
\operatorname{ht}(L):=\max_tL_t,\qquad
\operatorname{plat}_{\mathrm K}(L).
\tag{IA-14.23}
```

`SDP-R18l` proves on its cycle-facing domain

```math
\operatorname{ht}(L)\le\sigma(L),\qquad
\operatorname{plat}_{\mathrm K}(L)\le2\sigma(L)+1,\qquad
\sigma(L)\ge1867.
\tag{IA-14.24}
```

The proved support statement is large and, in specified asymptotic clauses,
accompanied by growing related gap/rung quantities; it is not a general
$\Omega(n)$ support theorem. Support--height bands may condition only the
target-activated multiseam state, joint incidence/anchor invariant, or an
explicit pointwise exclusion family.

## 7. Aggregate-Budgeted Method Classes

For an algorithm or proof transcript $\mathcal A$, a method class must bound
at least

```math
\operatorname{Bud}_{\mathcal A}(n)
:=
\left(
b_{\mathrm{out}},
q_{\mathrm{obs}},
\log_2\operatorname{lcm}(m_1,\ldots,m_q),
|\cup_i I_i|,
r_{\mathrm{agg}},
a_{\mathrm{round}},
q_{\mathrm{root}}
\right),
\tag{IA-14.25}
```

where the coordinates record total output information, observation count,
aggregate modular information, total window coverage, aggregate relation
rank, adaptive rounds, and root access. The class must also state permitted
nonlinear composition and whether the distinguished target is available.
Here $\operatorname{Tr}_{\mathcal A}(L)$ denotes the complete transcript
produced by $\mathcal A$ on $L$, including every adaptive observation and
composed output charged to this budget.

The admissible nonidentifiability target is

```math
\exists\,L\ne L'\in\mathcal L_{u,z}:
\operatorname{Tr}_{\mathcal A}(L)
=\operatorname{Tr}_{\mathcal A}(L'),
\qquad
\rho(w(L))\not\equiv\rho(w(L'))\pmod D.
\tag{IA-14.O3}
```

The theorem must prove closure under permitted compositions without exceeding
the aggregate budget. Failure of individual coordinates does not establish
method-class incompleteness.

## 8. Positive Legal Realization — Terminal

Re-enter the positive legal ladder only from a target-activated,
coordinate-correct source:

```math
\mathbb Z\text{-span}
\longrightarrow
\mathbb Z_{\ge0}\text{-lift}
\longrightarrow
0/1\text{ incidence}
\longrightarrow
\text{filter/ideal closure}
\longrightarrow
\text{containment and decoding}.
\tag{IA-14.26}
```

`RWZ-R29`--`RWZ-R30` are imported at the terminal boundary: only after a
nonempty proper full-$D$ neutral deletion and decoded positive parent/child
are supplied do their entrance, contact, and rank-amplification theorems
apply. On the displayed row they force generator rank $k\ge23$; they do not
produce containment, a second zero, or exclusion.

BHC remains outside the working edge. It reopens only through independently
defined integral legal incidence or geometric correspondence data escaping
`BHC-R13`.

## 9. Active Debts And Order

| ID | Priority | Exact debt | Discharge condition |
|---|---|---|---|
| IA-14/D1 | P0 | Direct zero projector | Prove $N_{\rho,D}^{\mathrm{root}}(0)<n$ or affine positive girth on an infinite cycle-facing row family. |
| IA-14/D2 | P0 | Canonical cut typing | Fix $\tau_j$ and prove a uniform non-enumerative factorization of incidence and anchor from local bridge data. |
| IA-14/D3 | P0 | Target-activated multiseam state | Couple the integral displacement field around one full return with absolute cuts, canonical heights, $x$, and rerooting retained. |
| IA-14/D4 | P0/P1 | Joint continuation theorem | Bound $\operatorname{JointComp}$, $\operatorname{AnchorAmb}$, or $\operatorname{TgtComp}_{\zeta}$ and supply an explicit closure bridge. |
| IA-14/D5 | P1 | Support--height hard band | Prove a target-activated contradiction or rigid classification on a named cycle-facing band or infinite family. |
| IA-14/D6 | P1 | Budgeted method-class closure | Fix every coordinate of (IA-14.25), permitted composition, root access, and target access; prove endpoint nonidentifiability is composition-stable within budget. |
| IA-14/D7 | P1 terminal | Positive legal producer | Supply the source for every layer of (IA-14.26), then meet or contradict the RWZ terminal contact/rank system. |
| IA-14/D8 | Compute gate | Fixed exact coordinate | Fix $\tau_j$ where required and give the proposed phase an exact witness-preserving predicate and closure purpose before authorization. |
| IA-14/D9 | Separate | Signed and noncoprime transfer | Transfer a hard-edge theorem only through an explicit sign- or sheet-correct interface. |

Work order:

1. pursue the direct projector/affine-positive-girth target;
2. fix $\tau_j$ and formalize the joint decomposition;
3. define the canonical target-activated multiseam state;
4. use support--height conditioning only on those objects;
5. specify one aggregate-budgeted method class; and
6. retain positive realization and RWZ containment as terminal.

## 10. Computation Boundary

`IA14-CDIR-05/HC-0` completed the exhaustive finite incidence oracle on the
declared $16$ rows through $n=20$:

```math
23{,}091\text{ legal words},\qquad
410{,}770\text{ cut incidences},\qquad
0\text{ failures}.
\tag{IA-14.27}
```

This validates the finite oracle only. It does not define $\tau_j$, compute
the four canonical complexities, or open higher rows.

No phase is currently authorized. A revised HC-1 may be only a finite
legal-incidence/anchor decomposition census after $\tau_j$ is fixed. It must
report incidence classes, anchor sets within each class, joint classes,
target-parametric response rows, root/rotation labels, and support--height
conditioning separately. Target-zero rows on zero-free panels are controls,
not evidence.

No broad zero census, target-blind collision census, unbudgeted compression
search, or higher-row expansion belongs to this epoch.

## 11. Closed, Frozen, Or Subordinate Routes

| Route | Active disposition |
|---|---|
| Uniformly bounded backward-trace multiplicity | Falsified by `XRS-R21`; succinct growing descriptions remain open |
| Language-only complexity as a closing invariant | Diagnostic unless supplied with a closure bridge |
| Independent one-seam compression | Insufficient until target-activated cyclic compatibility is proved |
| Borel--Hall categorification | On hold after `BHC-R11`--`BHC-R13` |
| Fixed/subexponential modulus or bounded local data without aggregate budget | Not an admitted method class |
| Arc-conditioned residual scaling | Subordinate absent a new analytic implication |
| Signed legal projection alone | Closed as an integral-span question; positivity and incidence remain separate |
| Generic finite absence of zero | Never promoted as zero-specific evidence |

State Packet 13.4 remains byte-unchanged. Its later theory is recorded in the
separate
[`post-13.4 theory register`](../state-packets/ia-state-delta-13.4.md).
