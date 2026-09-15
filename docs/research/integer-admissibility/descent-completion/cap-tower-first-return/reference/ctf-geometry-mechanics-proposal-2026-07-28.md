# CTF Geometry and Mechanics Research Proposal

**Date:** 2026-07-28

**Status:** Standalone exploratory proposal; not a canonical strategy reconciliation

**Primary scope:** Coprime positive-determinant rows in the binary increment strip, with the full legal-profile and positive rational-response geometries in view

**Governing established results:** [`cap-tower-first-return-results.md`](../results/cap-tower-first-return-results.md)

**Finite evidence:** [`cap-tower-first-return-emp-results.md`](../results/cap-tower-first-return-emp-results.md)

**Active provenance ledger:** [`cap-tower-first-return-work-02.md`](../work/cap-tower-first-return-work-02.md)

## 1. Proposal

The next CTF phase should not begin by trying to close CTF-C1 or CTF-C2 directly. It should first develop a coherent mechanics of the whole legal profile space:

```math
\boxed{
\text{legal cap geometry}
\;+\;
\text{dyadic scale dynamics}
\;+\;
\text{temporal first return}
\;+\;
\text{source exchange and interval holonomy}.}
```

The zero obstruction class remains a distinguished arithmetic fiber, but it should not be the only state space. Its current finite population is empty, whereas the surrounding rational, cap, excursion, and exchange geometries are large and structured. Requiring every exploratory move to stay in the zero fiber would suppress the very dynamics that may eventually explain that fiber.

The methodological precedent is the $\rho$ local-ladder program. Its durable gain did not come from imposing divisibility on every local transfer. It came from finding a lossless rooted coordinate, an exact elementary update, return structure, and a canonical endpoint. The relevant lesson is to find the CTF mechanics first, without assuming that its elementary transitions preserve integer admissibility. See the [`RLL results`](../../../../rho-local-ladder/rho-local-ladder-results-v3.md) and [`RLL directions`](../../../../rho-local-ladder/rho-ll-directions.md).

The analogy has a strict gate. The digit-debt ladder resolves one fixed source through scale; it is not yet an object-space move between legal profiles like an oriented $\rho$ transfer. It earns lead-mechanism status only if it compresses the legal population, interacts naturally with cap or cell edits, or yields a reconstructive normal form, invariant, or block law. Otherwise the cap-edit, first-return, and charged-exchange systems remain coequal mechanisms rather than satellites of the scale coordinate.

The leading candidate CTF mechanism is an exact **digit-debt ladder**. It starts at the dense source, produces the coupled top peel at its first step, enters a fixed finite alphabet above the profile height, rotates the obstruction class predictably, and reaches zero exactly on the positive integral fiber. A second, Archimedean orbit under the same scale rule carries the rational overshoot and excursion geometry. Integer admissibility is exact synchronization of these two scale orbits.

That mechanism is not yet assigned a stable `CTF-R*` label. The identities below were checked algebraically in this review and should receive a separate formal results audit before promotion.

## 2. What is already known about the mechanics

The existing results do not form an exclusion theorem, but they already describe several exact dynamical layers.

| Layer | Established mechanism | Present boundary |
|---|---|---|
| Legal profile geometry | CRF-R6 identifies legal bridges with nonnegative mechanical-clock height arrays; CRF-R8 gives their exact laminar interval-token decomposition. | No canonical local move or normal form has yet been selected for CTF. |
| Vertical cap geometry | CTF-R1 makes every superlevel deletion legal and characterizes exactly when it preserves integral repayment; CTF-R1a makes a minimal-height candidate cap-primitive. | The complete ten-row census has no proper cap zero and no full zero. |
| Coupled top peel | CTF-R1c--R1d give opposite nonzero top-source and debt classes on the minimal branch; on the synchronized integral branch, CTF-R2 identifies the peeled response and localizes every negative source to a top entrance. | Pure absorption is unavailable; the coupled debt must be retained. |
| First repayment | On the synchronized integral branch, CTF-R2 gives positive peeled endpoint states, forced positive repayment, and exact dyadic--ternary pins. | The source-side sign word exists more generally, but extending the endpoint conclusions to the rational population is a separate proof debt. |
| First-return circuit | On the synchronized integral branch, CTF-R3 contracts top-to-top intervals into positive affine arcs and proves the closure identity and $m+H\le z+1$. | The contracted source numerators can be formed rationally; positive endpoint and divided closure claims remain integral-branch results. |
| Extremal windows | Under the CTF-R3 hypotheses, CTF-R3a gives all-radius interval bounds and CRT classes; CTF-R3b gives a coordinatewise amplitude ceiling. | Existing exact data split between proper-window exclusion and terminal crossing; these conclusions must not be assigned to every rational profile. |
| Canonical digit wall | CTF-R5a proves zero obstruction iff the canonical modular debt vanishes at the amplitude-clearing depth; its full code is profile-rigid. | The selected-depth high-state excursion branch is vacuous. |
| Adaptive real scale | CTF-R5b restores top-zero ordered excursions on an entrance-to-interior overshoot branch. | CTF-E5 populates this geometry only with nonintegral rational responses. |
| Same-class exchange | CTF-E6 finds sparse legal profiles whose responses differ by an integer vector. | The zero class is absent, and the stored deterministic witness was not optimized or certified for support minimality. |
| Interval holonomy | Exact full-lap elimination couples all interval source changes through one $D$-weighted cancellation. | No primitive exchange grammar or local-to-global composition theorem is known. |

The empirical scale is already substantial:

```math
\begin{aligned}
\#\{\text{complete legal profiles}\}&=1{,}552{,}622,\\
\#\{\text{proper cap tests}\}&=5{,}347{,}050,\\
\#\{\text{full-arc occurrences}\}&=2{,}390{,}970,\\
\#\{\text{distinct full-arc types}\}&=1{,}080{,}226,\\
\#\{\text{rational top-scale overshoot profiles}\}&=339{,}136,\\
\#\{\text{non-elementary rational excursions}\}&=11{,}800.
\end{aligned}
```

The same panel has no full-zero profile. That absence makes closure-first probes poorly populated, but it does not prevent a complete study of the mechanics that surround the missing fiber.

## 3. The zero class, rational solvability, and scale

Fix one indexed row and common phase alignment. Indices $t\in\mathbb Z/u\mathbb Z$ are cyclic, $a_t\in\{0,1\}$, and the standing document-local notation is

```math
A:=\mathsf A_a^{\mathrm{br}},
\qquad
(Ax)_t=2^{a_t+1}x_{t+1}-3x_t,
\qquad
z:=n-u,
\qquad
D:=2^n-3^u>0,
\qquad
\det A=(-1)^{u-1}D.
```

Thus the program's conventional phrase “positive-determinant row” refers to $D>0$; the displayed bridge matrix has $|\det A|=D$ and carries the orientation sign above.

For a canonically rooted legal profile $L$, put

```math
H:=\operatorname{ht}(L),
\qquad
v(L):=v^{\mathrm{temp}}(L),
\qquad
v_t(L)=2^{H-L_t},
\qquad
e^{\mathrm{top}}:=\mathbf1_{\{L=H\}},
\qquad
y(L):=A^{-1}v(L)\in\mathbb Q_{>0}^u.
```

For every $q\in\mathbb Z^u$, write

```math
\operatorname{cl}_A(q)
:=
q+A\mathbb Z^u
\in\operatorname{coker}A,
\qquad
o_A(q)
:=
\operatorname{ord}\!\left(\operatorname{cl}_A(q)\right).
```

Both are document-local descriptive operators. In particular, the proposal
does not reuse $[w]$, which is globally reserved for a word necklace.

The integral obstruction fiber is

```math
\mathcal F_0
:=
A\mathbb Z^u
=
\left\{
q\in\mathbb Z^u:
D\mid\operatorname{Char}_a(q)
\right\}.
```

For a legal positive source,

```math
\boxed{
v(L)\in\mathcal F_0
\iff
y(L)\in\mathbb Z_{>0}^u.}
```

More generally, the obstruction class is the fractional response class:

```math
\operatorname{cl}_A(v(L))
\longleftrightarrow
y(L)+\mathbb Z^u
\in
\left(A^{-1}\mathbb Z^u\right)/\mathbb Z^u
\cong
\mathbb Z/D\mathbb Z.
```

Consequently, two profiles on the same indexed row lie in the same obstruction class exactly when

```math
y(\widetilde L)-y(L)\in\mathbb Z^u.
```

### Over $\mathbb Q$

There is no solvability obstruction. Since $|\det A|=D\ne0$, $A$ is an isomorphism over $\mathbb Q$, and every positive legal source has one positive rational response. Tensoring the cokernel with $\mathbb Q$ kills it. CTF-E5 studies exactly this positive rational ambient geometry.

Thus “zero obstruction over $\mathbb Q$” is not a selective condition. The selective condition is whether the rational response lies on the integer lattice.

### Over the unrestricted positive integral source lattice

The zero fiber is abundant. Since

```math
A\operatorname{adj}(A)
=
(-1)^{u-1}D I,
```

every source $Db$ with $b\in\mathbb Z_{>0}^u$ satisfies

```math
Db
=
A\left((-1)^{u-1}\operatorname{adj}(A)b\right).
```

It therefore lies in $\mathcal F_0$, and its response $D A^{-1}b=(-1)^{u-1}\operatorname{adj}(A)b$ is positive by Green geometry.

There is also an exact integralizing scale for every legal profile. Define

```math
o_A(v(L))
=
\frac{D}{
\gcd\!\left(D,\operatorname{Char}_a(v(L))\right)
}.
```

Then

```math
o_A(v(L))v(L)\in\mathcal F_0,
\qquad
o_A(v(L))y(L)\in\mathbb Z_{>0}^u.
```

Because $D$ is odd, $o_A(v(L))$ is odd. If $o_A(v(L))>1$, the
scaled source has coordinates

```math
o_A(v(L))2^{H-L_t},
```

so it no longer belongs to the canonically normalized power-of-two source alphabet. This isolates the scale issue precisely: positive integral repayment is easy on the ambient ray, while the required odd denominator-clearing scale is transverse to canonical dyadic normalization.

### In the canonical legal source language

This is the genuinely open intersection:

```math
\left\{
v(L):L\text{ canonically rooted and legal}
\right\}
\cap
A\mathbb Z^u.
```

CTF-E1 exhausts ten complete small-row languages and finds no positive-height class-zero profile among $1{,}552{,}622$ profiles. CTF-E6 likewise has no class-zero vertex. This is exact finite nonattainment, not a universal theorem.

The known positive cycle $\{1,2\}$ is the boundary calibration $(n,u)=(2,1)$ with $D=1$ and height zero. Its obstruction group is trivial. It is explicitly outside the nontrivial $u\ge2$ CTF target and is excluded from the minimal-height statement in CTF-R1a. It shows why no scale-free claim of universal nonattainment can be correct.

The two profiles reported in the omitted height-zero **control class** in CTF-E6 must not be confused with class zero. They share the generally nonzero class of the height-zero control profile.

Mechanism discovery should use a declared two-branch control poset from the beginning:

```math
\begin{aligned}
\mathcal U_0&=\mathbb Z_{>0}^u,\\
\mathcal U_1&=A\mathbb Z_{>0}^u\cap\mathbb Z_{>0}^u,\\
\mathcal U_2&=\{o_A(v(L))v(L):L\text{ legal}\},\\
\mathcal U_3
&=
\left\{
q\in\mathbb Z_{>0}^u:
q_t\in2^{\mathbb Z_{\ge0}},\
\min_t\nu_2(q_t)=0
\right\},\\
\mathcal U_4&=\{v(L):L\text{ is a mechanical legal height array}\},\\
\mathcal U_5&=\{v(L):L\text{ is canonically rooted and legal}\},\\
\mathcal U_6
&=
\{v(L):L\text{ is canonically rooted, legal, and cap-primitive}\}.
\end{aligned}
```

The literal branches are

```math
\mathcal U_0\supseteq\mathcal U_1\supseteq\mathcal U_2,
\qquad
\mathcal U_0\supseteq\mathcal U_3\supseteq
\mathcal U_4\supseteq\mathcal U_5\supseteq\mathcal U_6.
```

The integralized ray branch $\mathcal U_2$ and normalized dyadic branch $\mathcal U_3$ are transverse. Every candidate motif or invariant must state the exact domains on which it holds, not a fictitious “first” index. This separates generic operator-valued binary division from mechanics caused by the zero basin, odd scale, dyadic alphabet, path legality, rooting, or cap primitivity.

## 4. Candidate canonical mechanism: the digit-debt ladder

For $B\ge1$, let

```math
P_B(L):=\operatorname{Code}_B(L),
\qquad
Q_B^{\mathrm{mod}}(L):=\operatorname{Debt}_B(L),
```

so

```math
v(L)
=
A P_B(L)
+2^B Q_B^{\mathrm{mod}}(L).
```

Initialize

```math
P_0(L)=0,
\qquad
Q_0^{\mathrm{mod}}(L)=v(L).
```

For every $B\ge0$, compatibility of the modular codes gives a unique bit vector $b_B(L)\in\{0,1\}^u$ satisfying

```math
P_{B+1}=P_B+2^B b_B.
```

Substitution yields the exact scale update

```math
\boxed{
Q_{B+1}^{\mathrm{mod}}
=
\frac{
Q_B^{\mathrm{mod}}-A b_B
}{2}.}
\tag{4.1}
```

Since $A\equiv I\pmod2$,

```math
\boxed{
b_B=[Q_B^{\mathrm{mod}}]_2}
\tag{4.2}
```

coordinatewise. Here $[q]_2\in\{0,1\}^u$ is the coordinatewise least
parity representative and is distinct from the cokernel operator
$\operatorname{cl}_A(q)$. Equations (4.1)--(4.2) define a deterministic
integer map

```math
\operatorname{Step}_a^{\mathrm{debt}}(q)
:=
\frac{
q-A[q]_2
}{2}.
```

The complete source is reconstructible at every depth:

```math
v
=
A\sum_{j=0}^{B-1}2^j b_j
+2^B Q_B^{\mathrm{mod}}.
```

This is binary long division through the bridge operator, but it has several CTF-specific consequences.

### 4.1 The first scale is the coupled top peel

For a legal profile,

```math
[v(L)]_2=e^{\mathrm{top}}.
```

Therefore

```math
b_0=e^{\mathrm{top}},
```

and

```math
\boxed{
Q_1^{\mathrm{mod}}
=
\frac{v-Ae^{\mathrm{top}}}{2}
=q^{\mathrm{peel}}.}
\tag{4.3}
```

The source-side sign word in CTF-R2 is therefore the first nontrivial state of the scale ladder. The named CTF-R2--R3 endpoint, pin, CRT, and closure conclusions retain their synchronized integral hypotheses. A rational source-side extension is plausible but belongs in the formal audit below, not among the current imports.

### 4.2 Cap layers determine the low-scale code

With the CTF-R1b convention that a cap above height $H$ is the full source,

```math
v(L)
\equiv
\operatorname{Cap}_{B-1}(L)
\pmod{2^B}.
```

Hence the top $B$ codistance layers determine $P_B(L)$. The cap filtration feeds the digit-debt ladder exactly; it is not merely an analogy between two hierarchies.

They do not, by themselves, determine the full debt state. Indeed,

```math
Q_B^{\mathrm{mod}}
=
\frac{v-\operatorname{Cap}_{B-1}}{2^B}
+
\frac{\operatorname{Cap}_{B-1}-AP_B}{2^B}.
```

The first term retains every lower cap layer. Any finite-window theorem for $Q_B^{\mathrm{mod}}$ therefore needs additional localization data; only the low code $P_B$ is presently cap-prefix determined.

### 4.3 The post-height dynamics has a fixed alphabet

If $B>H$ and $a_t\in\{0,1\}$, then

```math
-3\le Q_{B,t}^{\mathrm{mod}}\le3,
```

with

```math
Q_{B,t}^{\mathrm{mod}}\ge-1
\qquad(a_t=0).
```

This follows directly from $1\le v_t<2^B$ and $0\le P_{B,t}<2^B$. Every legal profile therefore enters a finite nearest-neighbor scale dynamics after its geometric height has been passed.

Coordinatewise,

```math
Q_{B+1,t}^{\mathrm{mod}}
=
\frac{
Q_{B,t}^{\mathrm{mod}}
-2^{a_t+1}b_{B,t+1}
+3b_{B,t}
}{2}.
\tag{4.4}
```

One update depends only on phases $t$ and $t+1$. A local source difference therefore propagates by at most one temporal phase per scale step until its causal cone wraps around the row. This gives a concrete local-to-global interface: update dependence is interval-local before wrap; after wrap, no proper temporal interval isolates the perturbation from the full cyclic row. The obstruction class exists at every scale, so no claim is made that arithmetic obstruction first appears only at wrap.

### 4.4 The class shadow rotates exactly

In the cokernel,

```math
\operatorname{cl}_A(v)
=
2^B\operatorname{cl}_A(Q_B^{\mathrm{mod}}),
```

so

```math
\boxed{
\operatorname{cl}_A(Q_B^{\mathrm{mod}})
=
2^{-B}\operatorname{cl}_A(v).}
\tag{4.5}
```

Here $2^{-B}\operatorname{cl}_A(v)$ means multiplication by the inverse of
$2^B$ in the odd-order cokernel. If $o:=o_A(v)>1$, its class shadow has
period $\operatorname{ord}_o(2)$. A nonzero class can never reach zero.
Once the vector orbit enters the bounded post-height alphabet, it must
eventually cycle; every eventual vector-cycle period $T$ satisfies

```math
\operatorname{ord}_o(2)\mid T.
```

For $o=1$, the class shadow is constantly zero and no multiplicative-order
notation is needed.

### 4.5 The zero fiber is the positive terminating basin

On the legal positive-response locus,

```math
\boxed{
\operatorname{cl}_A(v(L))=0
\iff
\exists B:\ Q_B^{\mathrm{mod}}(L)=0.}
\tag{4.6}
```

The forward implication follows because the positive integral response has a finite ordinary binary expansion. The reverse implication gives $v=A P_B$ and hence an integral response. In the proved nontrivial branch $u\ge2$ and $0<z<u$, CTF-R5a supplies the uniform stopping depth $B_{\mathrm{dig}}$. The $(n,u)=(2,1)$, $D=1$ calibration is handled separately.

More generally,

```math
\operatorname{Step}_a^{\mathrm{debt}}(Az)
=
A\left\lfloor\frac z2\right\rfloor
\qquad(z\in\mathbb Z^u).
```

Thus the basin of zero in the integral source state space is $A\mathbb Z_{\ge0}^u$. The nonnegative qualification matters: a signed integral response may have nonterminating negative binary tails. Positive Green geometry supplies exactly the qualification needed for legal sources.

## 5. The dual Archimedean orbit and synchronization

The modular debt ladder must be distinguished from the rational high-state geometry used in CTF-E5.

For the positive rational response $y=A^{-1}v$, define the document-local Archimedean high state and carry

```math
Z_B^{\mathrm{ar}}(L)
:=
\left\lfloor\frac{y(L)}{2^B}\right\rfloor
\in\mathbb Z_{\ge0}^u,
```

```math
\operatorname{Carry}_B^{\mathrm{ar}}(L)
:=
A Z_B^{\mathrm{ar}}(L).
```

The bit vector

```math
\beta_B
:=
Z_B^{\mathrm{ar}}-2Z_{B+1}^{\mathrm{ar}}
\in\{0,1\}^u
```

gives

```math
\operatorname{Carry}_{B+1}^{\mathrm{ar}}
=
\operatorname{Step}_a^{\mathrm{debt}}
\left(
\operatorname{Carry}_B^{\mathrm{ar}}
\right).
```

Therefore the modular debt and Archimedean carry are two orbits of the same local scale map:

- $Q_B^{\mathrm{mod}}$ is the $2$-adic modular orbit starting at $v$;
- $\operatorname{Carry}_B^{\mathrm{ar}}$ is the ordinary high-quotient orbit starting at $A\lfloor y\rfloor$ and always terminates.

They synchronize exactly on the integer response sheet:

```math
\boxed{
Q_B^{\mathrm{mod}}
=
\operatorname{Carry}_B^{\mathrm{ar}}
\text{ for one }B
\iff
y\in\mathbb Z_{>0}^u
\iff
\text{equality holds for every }B.}
\tag{5.1}
```

Indeed,

```math
A^{-1}Q_B^{\mathrm{mod}}
=
\frac{y-P_B}{2^B},
\qquad
A^{-1}\operatorname{Carry}_B^{\mathrm{ar}}
=
\left\lfloor\frac y{2^B}\right\rfloor.
```

Equality forces

```math
y
=
P_B
+2^B\left\lfloor\frac y{2^B}\right\rfloor
\in\mathbb Z^u.
```

Define the document-local synchronization defect

```math
\operatorname{Sync}_B(L)
:=
Q_B^{\mathrm{mod}}(L)
-
\operatorname{Carry}_B^{\mathrm{ar}}(L).
```

It obeys

```math
\operatorname{Sync}_{B+1}
=
\frac{
\operatorname{Sync}_B
-A(b_B-\beta_B)
}{2}.
\tag{5.2}
```

This gives a precise form of the severe wall:

> The positive real and modular scale dynamics are both locally valid and
> richly populated. Integer admissibility is their exact diagonal
> synchronization.

At a response-clearing depth the Archimedean carry has already reached zero. The pre-operator digit wall asks whether the modular orbit reaches zero there as well. In the complete ten-row census it never does.

At the top-adaptive depth, the Archimedean high state is exactly the object behind CTF-E5's $1{,}198{,}812$ ordered excursions. These show that rational overshoot mechanics is real. They are not integral CTF-R5b specimens because the modular orbit is unsynchronized.

## 6. One coupled state space

The proposal is to annotate each legal profile with one lossless state package rather than run separate cap, carry, arc, and exchange programs.

| Geometry | Exact state |
|---|---|
| Legal profile | $L$, $H$, gap word, superlevels, laminar interval-token tree, boundary budget |
| Cap filtration | $\operatorname{Cap}_k(L)$, cap characters, component counts, legal deletion edges |
| Source and response | $v(L)$, $y(L)$, obstruction class $\operatorname{cl}_A(v(L))$, class order $o_A(v(L))$ |
| Modular scale | $(P_B,Q_B^{\mathrm{mod}},b_B)$, bounded tail, transient, vector cycle, class-shadow cycle |
| Archimedean scale | $(Z_B^{\mathrm{ar}},\operatorname{Carry}_B^{\mathrm{ar}})$, extinction scale, overshoot, excursion persistence |
| Synchronization | $\operatorname{Sync}_B$, bit disagreements $b_B-\beta_B$, support and causal components |
| Temporal return | top entrances, $(A_i,B_i,q_i^{\mathrm{FR}})$, block sources, determinant signs, extremal CRT windows |
| Exchange | $\Delta v$, class charge, integer response shift on neutral pairs, paired scale histories |
| Interval holonomy | common-refinement interval sources, endpoint shifts, full-lap weighted cancellation |
| Root and prefix | canonical phase, normalized closure error, prefix cylinder, declared forced-loss data when available |

The relationships are:

```mermaid
flowchart LR
    L[Legal profile and cap tree]
    V[Dyadic source]
    Q[Modular digit-debt orbit]
    Y[Positive rational response]
    C[Archimedean carry orbit]
    F[Top-peel first-return system]
    E[Same-class exchanges]
    H[Interval holonomy]
    Z[Integer synchronization fiber]

    L --> V
    L --> F
    V --> Q
    V --> Y
    Y --> C
    Q --> F
    V --> E
    F --> H
    E --> H
    Q --> Z
    C --> Z
```

The diagram is not a proof dependency graph. It is the proposed measurement and composition architecture.

## 7. Dynamics to investigate

### 7.1 Cap deletion and laminar geometry

CTF-R1 supplies exact legal profile moves

```math
e^{(h)}:=\mathbf1_{\{L\ge h\}},
\qquad
s^{(h)}:=v(L)e^{(h)},
\qquad
\mathcal D_h(L)
:=
L-e^{(h)},
\qquad
1\le h\le H.
```

They form a height-descending legal graph even when the obstruction class is nonzero. Their source and rational-response changes are

```math
v(\mathcal D_hL)
=
\frac{v(L)+s^{(h)}}2,
```

```math
y(\mathcal D_hL)
=
\frac{
y(L)+A^{-1}s^{(h)}
}{2}.
```

The first objective is not to ask whether each edge is a valid integral descent. It is to determine:

1. the commutation and braid relations among deletion orders;
2. canonical normal forms for deletion paths;
3. the induced edits of the laminar component tree;
4. the obstruction charge of every edge;
5. the induced change in both scale orbits and in the top-return partition;
6. whether the full mechanics of a deletion is finitely typed.

The exact legal bridge and laminar-token inputs should be imported from CRF-R6 and CRF-R8 in [`constrained-rho-families-results.md`](../../../direct-exclusion/constrained-rho-families/results/constrained-rho-families-results.md).

### 7.2 Finer charged legal moves

Cap deletion is canonical but not spatially local. Define the normalized, not-yet-rooted vertex set on one indexed row by

```math
\mathcal V_{\mathrm{norm}}
:=
\{L:L\text{ is mechanically legal and }\min_tL_t=0\}.
```

Its fixed-row legal cell adjacency is

```math
L\sim_{\mathrm{cell}}\widetilde L
\iff
\begin{cases}
L,\widetilde L\in\mathcal V_{\mathrm{norm}},\\
\sum_t|L_t-\widetilde L_t|=1.
\end{cases}
```

Fixed-height and height-renormalizing edges must be recorded separately. Every edge receives the exact charge and response change

```math
\Delta v=v(\widetilde L)-v(L),
\qquad
\Delta y=A^{-1}\Delta v,
\qquad
\operatorname{cl}_A(\Delta v)\in\operatorname{coker}A.
```

Elementary moves need not be neutral. Within one connected component, a same-class exchange can instead be a charge-cancelling path in the full legal graph. Equal-class vertices in different components must be recorded as a separate outcome. This is the appropriate CTF analogue of allowing $\rho$ ladder moves to leave the divisible subset.

Two graphs must remain distinct:

1. $\mathcal G_{\mathrm{cell}}^{\mathrm{norm}}$, the direct graph on $\mathcal V_{\mathrm{norm}}$;
2. $\mathcal G_{\mathrm{cell}}^{\mathrm{root}}$, the phase-labelled multigraph obtained after M4a transports both endpoints of each normalized edge to canonical roots.

Every rooted edge must retain the two phase shifts and common indexed alignment needed to transport $A$, $v$, and its charge. CTF-E1 and CTF-E6 counts apply only to the canonical rooted population; they must not be reused as counts for $\mathcal G_{\mathrm{cell}}^{\mathrm{norm}}$. Write $\mathcal V^\star$ and $\mathcal E_{\mathrm{cell}}^\star$ for the vertex and edge sets of the corresponding graph.

The full obstruction landscape must be recorded, not only repeated fibers. For $\star\in\{\mathrm{norm},\mathrm{root}\}$, define

```math
\mathcal R_{\mathrm{leg}}^\star
:=
\{\operatorname{cl}_A(v(L)):L\in\mathcal V^\star\}
\subseteq
\mathbb Z/D\mathbb Z,
```

and the cell-edge charge spectrum

```math
\Gamma_{\mathrm{cell}}^\star
:=
\{
\pm\operatorname{cl}_A(v(\widetilde L)-v(L)):
\{L,\widetilde L\}\in\mathcal E_{\mathrm{cell}}^\star
\}.
```

The atlas should determine:

1. the exact residue image and fiber-size distribution;
2. the subgroup generated by $\Gamma_{\mathrm{cell}}^\star$;
3. connected components of each legal-edit graph;
4. charge accumulation on paths and the zero charge on every closed cycle;
5. a basis or normal form for neutral paths between equal-class vertices in a common component, together with the disconnected equal-class pairs;
6. distance from $\mathcal R_{\mathrm{leg}}^\star$ to missing residues in the ambient Cayley graph $\operatorname{Cay}(\mathbb Z/D\mathbb Z,\Gamma_{\mathrm{cell}}^\star)$, explicitly separating algebraic charge paths from legally realized paths;
7. the first failed legality, normalization, or rooting predicate when an ambient charge path cannot be lifted;
8. whether avoidance of class zero is visible in bounded failed-edit data or only after long path composition.

This charge-cocycle view is distinct from the within-class pair census. It studies how the entire legal geometry maps into the obstruction group, including the singleton fibers that dominate CTF-E6.

### 7.3 The cap-character walk

Let

```math
E_r(L)=\{t:H-L_t=r\},
\qquad
0\le r\le H,
```

and, for $0\le k\le H$, define locally

```math
\chi_k^{\mathrm{cap}}(L)
:=
\operatorname{Char}_a(\operatorname{Cap}_k(L))
=
\sum_{r=0}^k
2^r\operatorname{Char}_a(\mathbf1_{E_r(L)}).
```

With $\chi_{-1}^{\mathrm{cap}}:=0$, for $0\le k\le H$,

```math
\chi_k^{\mathrm{cap}}-\chi_{k-1}^{\mathrm{cap}}
=
2^k\operatorname{Char}_a(\mathbf1_{E_k(L)}).
```

The lifted character is strictly increasing. On a zero-class tower its final value is a positive multiple of $D$. Under CTF-R1a's additional scope—a primitive, nontrivial, minimal-positive-height candidate on a fixed coprime row, with the height-zero branch excluded—no proper prefix is a multiple of $D$. Cap primitivity outside that minimal-candidate scope is an empirical property on CTF-E1, not a consequence of CTF-R1a. This produces a vertical return walk with exact layer weights. The goals are to classify crossing, overshoot, and return motifs and connect them to the digit-debt seed $Q_1^{\mathrm{mod}}$.

### 7.4 Scale spacetime

The field

```math
\left(
a_t,\,
Q_{B,t}^{\mathrm{mod}},\,
b_{B,t},\,
b_{B,t+1},\,
Q_{B+1,t}^{\mathrm{mod}}
\right)
```

is an exact reconstructive local tile. The principal questions are:

1. Which bounded tail cycles occur in the legal image?
2. How are vector-cycle periods related to $o_A(v(L))$ and
   $\operatorname{ord}_{o_A(v(L))}(2)$ when $o_A(v(L))>1$?
3. Which cap-tree features determine the transient before the finite box?
4. Do local tiles assemble into a bounded motif grammar?
5. Which local edit charges remain separated until their causal cones wrap?
6. Is there a block renormalization when the vector motif count is not bounded?

### 7.5 Archimedean excursions across all scales

The existing adaptive-scale census records one selected depth. The full mechanics should track the component tree of

```math
\{t:Z_{B,t}^{\mathrm{ar}}>0\}
```

as $B$ increases. In fact,

```math
Z_{B+1,t}^{\mathrm{ar}}\le Z_{B,t}^{\mathrm{ar}},
```

so the positive supports are nested decreasing. In forward scale their components can shrink, split, and die, but cannot be born or merge; birth and merge occur only in the reverse-scale view. The resulting laminar deletion forest should be cross-indexed with:

- the modular debt tail;
- synchronization-defect components;
- top-return intervals;
- cap components;
- same-class exchanges.

The six decorated $011$ atoms and $11{,}800$ non-elementary CTF-E5 excursions are high-value witnesses, not privileged generators.

### 7.6 First-return mechanics as the $B=1$ temporal section

Write

```math
\mathcal T_{\mathrm{ent}}(L)
:=
\{t:e_t^{\mathrm{top}}=0,\ e_{t+1}^{\mathrm{top}}=1\},
\qquad
m:=|\mathcal T_{\mathrm{ent}}(L)|.
```

At $B=1$, the scale state is the top-peel source, whose negative sites are exactly top entrances. On the synchronized integral branch, CTF-R2--R3 contract those debts into positive top-to-top arcs.

For every legal profile, the entrance set, peeled source word, interval multipliers, and contracted source numerators can be recorded. Phase I must first audit this rational source-side extension because it is not yet a named result. Positive peeled endpoint states, valuation pins, divided closure identities, and extremal CRT conclusions remain restricted to the synchronized integral branch.

Across cap or cell edits, record:

1. entrance birth, death, split, and merge;
2. arc concatenation and subdivision;
3. changes in $(A_i,B_i,q_i^{\mathrm{FR}})$;
4. determinant-sign words;
5. the common interval refinement required to compare two different entrance partitions.

On synchronized integral specimens only, additionally record endpoint positivity, pins, proper extremal CRT windows, terminal crossing, and the closure identity.

The target is an exact edit calculus for the return system, not immediate acyclicity.

Any proposed return grammar or invariant should nevertheless be benchmarked against CTF-E2--CTF-E4. On their exact domains it should reconstruct, refine, or structurally explain:

```math
\#\{\text{bounded cap-edge cycles}\}=0,
\qquad
\#\{\text{bounded full-arc cycles}\}=0,
```

and the state-unbounded rank-one/rank-two exclusions over the finite tower-derived arc language. Reproducing the counts is not itself a theorem, but a mechanism that cannot distinguish the known acyclic panels from a generic positive affine graph has not yet captured the strongest observed temporal structure.

### 7.7 Source exchanges

For two legal profiles on the same indexed row,

```math
L\longrightarrow\widetilde L
\quad\text{is class-neutral exactly when}\quad
\Delta v=A\Delta y
```

for

```math
\Delta y:=y(\widetilde L)-y(L)\in\mathbb Z^u.
```

At scale $B$,

```math
\Delta Q_{B+1}^{\mathrm{mod}}
=
\frac{
\Delta Q_B^{\mathrm{mod}}
-A\Delta b_B
}{2}.
```

On a class-neutral pair,

```math
\Delta y_B^{\mathrm{mod}}
:=
A^{-1}\Delta Q_B^{\mathrm{mod}}
\in\mathbb Z^u,
```

with $\Delta y_0^{\mathrm{mod}}=\Delta y$, and

```math
\Delta y_{B+1}^{\mathrm{mod}}
=
\frac{
\Delta y_B^{\mathrm{mod}}-\Delta b_B
}{2}.
```

Thus every exchange has an exact signed-digit history and causal geometry. The research target is a grammar of neutral exchanges assembled from charged local edits, not an assumption that a useful neutral edit must itself be local.

### 7.8 Interval holonomy

Use the common refinement $\{t_i\}$ of the two profiles' top-return boundaries. For the common-refinement interval $I_i=[t_i,t_{i+1})$ of length $\ell_i$, define

```math
A_i
:=
\prod_{r=0}^{\ell_i-1}2^{a_{t_i+r}+1},
\qquad
B_i:=3^{\ell_i},
```

and, for any source $w$,

```math
\Theta_{I_i}(w)
:=
\sum_{r=0}^{\ell_i-1}
3^{\ell_i-1-r}
\left(
\prod_{j=0}^{r-1}2^{a_{t_i+j}+1}
\right)
w_{t_i+r}.
```

The empty product is $1$. Now put

```math
N_i(L):=\Theta_{I_i}(v(L)),
\qquad
\Delta N_i:=N_i(\widetilde L)-N_i(L),
\qquad
\delta_i^{\mathrm{ex}}
:=
\widetilde y_{t_i}-y_{t_i}.
```

Contracting the dense-source bridge equation on $I_i$ gives

```math
A_i\delta_{i+1}^{\mathrm{ex}}
-B_i\delta_i^{\mathrm{ex}}
=\Delta N_i.
```

Elimination around the full lap gives

```math
D\delta_0^{\mathrm{ex}}
=
\sum_i
\left(\prod_{j<i}A_j\right)
\left(\prod_{j>i}B_j\right)
\Delta N_i.
\tag{7.1}
```

For a class-neutral pair, every $\delta_i^{\mathrm{ex}}\in\mathbb Z$. Only under that hypothesis, a one-interval change requires $D\mid\Delta N_i$, because its coefficient in (7.1) is a product of powers of $2$ and $3$ and hence a unit modulo $D$. Small nontrivial neutral exchanges must therefore normally couple at least two interval sources. The immediate objective is to classify support-minimal cancellation patterns, signs, spacing, scale histories, and cap-tree realizations.

This is dense-source exchange holonomy. If the profiles have different top sets, it is not automatically the difference of their peeled $q_i^{\mathrm{FR}}$ equations: the peeled endpoint shifts contain an additional top-indicator term and need not be integral. Any first-return exchange calculus must transport that term explicitly.

### 7.9 Root, prefix, and wall dynamics

The normalized closure error and prefix cylinder are already exact CTF annotations, but the received prefix program still owes a fully typed map from a physical prefix to its forced Ferrers cells. Until that definition is completed, no universal wall sign or bounded-window nonattainment is assumed. The exact current prefix notation is imported from the [`wall assessment audit`](../archive/audits/cap-tower-wall-assessment-proof-audit.md): for a length-$b$ physical prefix $\mathcal P$, with the theorem-local rooted entrance representative $r(L):=\operatorname{ent}(w(L))$,

```math
r(L)
=
\operatorname{ent}(\mathcal P)
+2^b\ell_{\mathcal P}^{\mathrm{cyl}}.
```

Here $\ell_{\mathcal P}^{\mathrm{cyl}}$ is the integer cylinder lift.

The mechanics atlas should nevertheless record, wherever already defined,

```math
\mathfrak e_0(L),
\qquad
\left(
b,\operatorname{ent}(\mathcal P),
\ell_{\mathcal P}^{\mathrm{cyl}}
\right),
\qquad
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L),
```

and measure their changes under:

- cap deletion;
- fixed-height and renormalizing cell edits;
- modular scale flow;
- class-neutral exchange;
- return-interval split and merge.

The target is to determine whether wall behavior is a derived observable of the cap/scale mechanics or an independent coordinate. Prefix-facing theorem work begins only after the forced-cell map is exact.

Canonical rerooting must also be treated as a symmetry operation. Before comparing edit components or motif counts, quotient only by a proved cyclic conjugacy and retain the phase shift needed to transport $A$, the cap tree, the scale field, and first-return intervals.

### 7.10 Variation across rows and the noncoprime boundary

The first atlas is fixed-row, but a universal mechanic must eventually explain how its objects vary with $(n,u)$. The row interface should study:

1. cyclic conjugacy of the debt rule under rerooting;
2. block substitutions of the mechanical increment word $a$ along Christoffel or continued-fraction parent rows;
3. induced changes in the cap tree, causal tiles, and first-return alphabet;
4. variation of $D$, $o_A(v(L))$, and class-shadow periods;
5. which motif laws are row-local and which are stable under mechanical-word substitution.

Since the obstruction groups change with $D$, no direct identification of residues across rows is assumed. The desired connector is a block or substitution law for the local mechanics.

CTF-R4's noncoprime sheet energy is intentionally deferred from the core atlas. If the coprime digit-debt system proves compressive, the later extension should ask whether it lifts through reduced blocks and sheet coordinates, and whether its scale motifs force the divisibility weights needed by CTF-R4. Until then, prefix-weighted sheet energy remains a secondary interface rather than a forced part of the coprime mechanism.

## 8. Exact finite launchpad

The existing [`CTF-E6 class database`](../../../../../../working_data/cap_tower_first_return/ctf_exchange_incidence_full_20260728_classes.sqlite) makes the complete within-class pair space smaller than the earlier upper bound suggested. A read-only aggregation gives the exact class-size distribution

```math
\begin{array}{c|r}
\text{class size}&\text{number of classes}\\
\hline
2&11{,}286\\
3&123\\
4&2
\end{array}
```

so the number of unordered nontrivial pairs is

```math
11{,}286\binom22
+123\binom32
+2\binom42
=
\boxed{11{,}667}.
```

This is small enough for complete pair anatomy. The current CTF-E6 records only one deterministic minimum-height target per qualifying vertex, so it does not answer support-minimality, pair decomposition, or motif questions. The $11{,}667$ count is for unordered pairs among the $1{,}552{,}622$ positive-height CTF-E1 profiles. If the ten separately checked height-zero row controls are adjoined, their two recorded incidences add two control-to-positive pairs, giving $11{,}669$. Keep those controls separate rather than silently changing the target domain.

The linked SQLite table stores exact class aggregates, not every class member. Enumerating the $11{,}667$ pairs therefore requires regrouping the raw CTF-E1 profile records by indexed row and exact class; the aggregate table supplies the count and an independent check.

The existing exact data also provide:

- all $1{,}552{,}622$ legal profiles and cap paths;
- all $2{,}390{,}970$ top-to-top arc occurrences;
- the same-bridge CRT disposition of $618{,}879$ candidate roots;
- all $339{,}136$ top-scale overshoot profiles;
- all $11{,}800$ non-elementary excursion witnesses;
- six exact decorated $011$ rational atoms.

The first mechanics round therefore needs no new row enumeration. It should reannotate and cross-index the complete existing population.

## 9. Research phases

Before extending beyond a pilot, preregister mechanism-quality measures. For a nested domain $\Omega_j$, transition set $\mathcal E_j$, and frozen motif dictionary $\mathcal M_j$, record

```math
\frac{
\#\{\text{transitions exactly reconstructed by }\mathcal M_{j-1}\}
}{
|\mathcal E_j|
}.
```

Also record the dictionary size $|\mathcal M_j|$, the ratio
$|\mathcal M_j|/|\mathcal E_j|$, and

```math
\max_{\mu\in\mathcal M_j}
\operatorname{bits}(\operatorname{encode}(\mu)),
\qquad
\max_{\mu\in\mathcal M_j}
\#\{\text{free parameters of }\mu\}.
```

Also record every parameter range, the reconstruction algorithm's exact time
and memory growth, the largest required causal radius, the number of
residual families, and the exact size of every residual family. A small
motif count is not compression if its encoded size, parameter payload, or
reconstruction complexity carries essentially one example's data per
transition. A universal frozen grammar requires exact reconstruction or a
theorem classifying every residual. The pilot must set declared warning
thresholds for motif growth, encoded size, free-parameter growth, compression
ratio, period length, runtime, and output size before the full CTF-E1
extension.

Three outcomes are admissible:

1. a finite stable grammar;
2. a useful hierarchical or block grammar whose complexity has a proved growth law;
3. evidence that essentially one motif per transition is required.

Only the third is a failure of the proposed compression program.

### Phase I — Formal mechanics foundation

Audit and, if accepted, promote the following exact package:

1. the bridge determinant orientation $\det A=(-1)^{u-1}D$, including repair of any imported statement that writes $\det A=D$ when only $|\det A|=D$ is intended;
2. code/debt reconstruction from $B=0$;
3. the deterministic update (4.1)--(4.2);
4. the identity $Q_1^{\mathrm{mod}}=q^{\mathrm{peel}}$;
5. cap-to-code determination;
6. the bounded post-height alphabet;
7. cokernel rotation and class-shadow period;
8. the positive-response zero-basin criterion;
9. the one-phase causal-cone lemma;
10. the Archimedean orbit and synchronization criterion (5.1);
11. the same-class exchange scale recurrence;
12. interval contraction of modular debt, Archimedean carry, and
    synchronization defect;
13. the rational cap-deletion identities in §7.1, separated from CTF-R1's
    integral descent criterion;
14. the rational source-side first-return extension in §7.6, separated from
    integral endpoint positivity, pins, CRT windows, and divided closure.

**Gate.** Every statement intended for results-file promotion must have a proof-grade derivation, typed dependencies, and explicit row, positivity, phase, and integrality scope. Symbolic checks and focused examples verify the derivation but do not replace it. If the package fails, no large motif program should be built on it.

### Phase II — Nested control pilot and staged mechanics atlas

Begin with the first three CTF-E1 rows

```math
(5,3),\qquad(7,4),\qquad(8,5),
```

then extend only through declared prefixes of the ten-row panel. On each pilot row, retain the complete legal-profile population and a small, explicitly bounded comparison panel from the control universes $\mathcal U_0$--$\mathcal U_4$. The comparisons must distinguish generic operator dynamics, ambient integral zero-basin dynamics, odd-integralized legal rays, dyadic normalization, and path legality.

Each comparison panel must be either the complete population in a declared coordinate box or a frozen deterministic/seeded stratification. Record the box or seed, construction predicate, strata, per-stratum counts, and whether $A^{-1}q>0$ is required in that universe before looking at motif outcomes. No adaptive witness selection may enter a control panel.

For every profile in the active stage, record:

```math
\left(
\text{cap tree},\
\chi_k^{\mathrm{cap}},\
o_A(v(L)),\
(P_B,Q_B^{\mathrm{mod}}),\
(Z_B^{\mathrm{ar}},\operatorname{Carry}_B^{\mathrm{ar}}),\
\operatorname{Sync}_B,\
\text{first-return data},\
\text{interval data}
\right).
```

The modular orbit should run until it enters and closes its bounded eventual cycle. The Archimedean orbit should run to extinction. Memoize the functional graph by exact $(a,Q)$ state, represent long periods by compact certificates, and share repeated tails rather than materialize one orbit per profile. Aggregate by row, height, cap-component signature, class order, class-shadow period, vector period, and return rank.

The already bounded M3 pair anatomy can run alongside this pilot, before any full-population orbit expansion. The pilot report must give the number of distinct versus reused states, maximum observed transient and period, state-sharing ratio, runtime per profile, projected full-panel runtime, and projected durable output size.

**Gate.** Freeze resource and motif-growth thresholds before each larger row prefix. Extend to all $1{,}552{,}622$ profiles only if compact state sharing is real or the projected cost is explicitly accepted. The output must reveal recurring reconstructive motifs, a hierarchical grammar, or clear evidence that state memory grows with the row. Counts without transition anatomy do not pass this gate.

### Phase III — Charged legal geometry and exchange anatomy

Complete the full obstruction-class landscape, then use the early M3 census to build the symmetry/root, cap-deletion, cell-edit, and common-refinement return graphs as separate objects. For every exchange, record:

- $\Delta L$, $\Delta v$, and $\Delta y=A^{-1}\Delta v$;
- source support, cyclic span, profile edit distance, and height direction;
- sign pattern, $\ell^1$ norm, and $\ell^\infty$ norm of $\Delta y$;
- cap-tree symmetric difference and cap-character difference;
- code bits, modular-debt difference, and signed-digit history;
- Archimedean excursion creation, destruction, or displacement;
- synchronization-defect change;
- common-refinement interval sources $\Delta N_i$;
- decomposition under (7.1);
- return-arc edits and determinant-sign changes.

On each fixed indexed row, define the realized neutral source and response sets

```math
\mathcal X_{\mathrm{row}}^{\mathrm{leg}}
:=
\left\{
\Delta v\ne0:
\begin{array}{l}
\Delta v=v(\widetilde L)-v(L),\\
L,\widetilde L\in\mathcal V^{\mathrm{root}},\
\operatorname{cl}_A(\Delta v)=0
\end{array}
\right\},
```

```math
\mathcal Y_{\mathrm{row}}^{\mathrm{leg}}
:=
A^{-1}\mathcal X_{\mathrm{row}}^{\mathrm{leg}}
\subseteq\mathbb Z^u.
```

Keep the following predicates separate:

1. $\Delta v$ is **support-inclusion minimal** if no $\Delta v'\in\mathcal X_{\mathrm{row}}^{\mathrm{leg}}$ has $\varnothing\ne\operatorname{supp}\Delta v' \subsetneq\operatorname{supp}\Delta v$;
2. $\Delta v$ is **minimum-cardinality** if

   ```math
   |\operatorname{supp}\Delta v|
   =
   \min_{\xi\in\mathcal X_{\mathrm{row}}^{\mathrm{leg}}}
   |\operatorname{supp}\xi|;
   ```

3. for response shifts, define the conformal order

   ```math
   r\sqsubseteq s
   \iff
   \left(
   r_ts_t\ge0
   \ \text{and}\
   |r_t|\le|s_t|
   \text{ for every }t
   \right);
   ```

4. a nonzero $d\in\mathcal Y$ is **conformally indecomposable relative to $\mathcal Y$** if no nonzero $d_1,d_2\in\mathcal Y$ satisfy $d=d_1+d_2$ and $d_1,d_2\sqsubseteq d$. Report this both for $\mathcal Y=\mathcal Y_{\mathrm{row}}^{\mathrm{leg}}$ and for the ambient lattice $\mathcal Y=\mathbb Z^u$;
5. graph minimality is the shortest charge-cancelling path in the selected legal-edit graph, or a certificate that the equal-class endpoints are disconnected.

**Gate.** Apply the preregistered reconstruction fraction, dictionary size
and ratio, encoded-size, free-parameter, causal-radius, and
reconstruction-complexity measures under nested row cutoffs. If the
vocabulary or its parameter payload grows almost one-for-one with examples,
abandon a bounded local grammar and move to block kernels, generating
functions, or coarser renormalization.

### Phase IV — Cap/scale/return composition laws

Use the atlas to seek:

1. a finite edit calculus for cap deletion;
2. a commuting or defect-controlled cap--digit square;
3. a common-refinement composition rule for return intervals;
4. a causal-cone theorem classifying whether and how cone overlap relates to full-lap cancellation;
5. a normal form for neutral exchange histories;
6. a scale-persistence theorem for real excursions and synchronization defects.

**Gate.** Obtain one of:

1. a lossless finite generator/composition law;
2. a hierarchical or block grammar with a proved complexity law;
3. an explicit family proving that essentially unbounded memory is intrinsic.

All three are useful mechanism results; only the first licenses a claim of finite local grammar.

### Phase V — Zero-fiber anatomy without a specimen

Study zero as the terminating basin rather than fabricate a sample.

Reverse the debt step from a terminal state $Q_{B+1}^{\mathrm{mod}}=0$:

```math
Q_B^{\mathrm{mod}}
=
A b_B
+2Q_{B+1}^{\mathrm{mod}},
\qquad
b_B\in\{0,1\}^u.
```

Classify which reverse paths:

1. remain in the post-height alphabet;
2. reconstruct a positive response;
3. have the exact CTF-R2 top-peel sign pattern;
4. reconstruct a power-of-two source;
5. reconstruct a legal bridge;
6. satisfy canonical rooting;
7. are cap-primitive;
8. support the required first-return and boundary data.

In parallel, audit two transverse constraint axes. On the source-response axis, define

```math
\begin{aligned}
\mathcal S_{\mathbb Q}^{+}
&:=
\{q\in\mathbb Z_{>0}^u:A^{-1}q\in\mathbb Q_{>0}^u\},\\
\mathcal S_{\mathbb Z}^{+}
&:=
\left(A\mathbb Z_{>0}^u\right)\cap\mathbb Z_{>0}^u
\subseteq
\mathcal S_{\mathbb Q}^{+}.
\end{aligned}
```

On the canonical-language axis, let

```math
\left(
\mathcal D_{\mathrm{pow}},
\mathcal D_{\mathrm{legal}},
\mathcal D_{\mathrm{root}},
\mathcal D_{\mathrm{cap}}
\right)
:=
\left(
\mathcal U_3,\mathcal U_4,\mathcal U_5,\mathcal U_6
\right),
```

so

```math
\mathcal D_{\mathrm{pow}}
\supseteq
\mathcal D_{\mathrm{legal}}
\supseteq
\mathcal D_{\mathrm{root}}
\supseteq
\mathcal D_{\mathrm{cap}}.
```

denote, successively, canonically normalized power-of-two sources, legal height-array sources, canonically rooted legal sources, and cap-primitive rooted legal sources. The genuine nested zero-fiber questions are

```math
\mathcal S_{\mathbb Z}^{+}\cap\mathcal D_{\mathrm{pow}}
\supseteq
\mathcal S_{\mathbb Z}^{+}\cap\mathcal D_{\mathrm{legal}}
\supseteq
\mathcal S_{\mathbb Z}^{+}\cap\mathcal D_{\mathrm{root}}
\supseteq
\mathcal S_{\mathbb Z}^{+}\cap\mathcal D_{\mathrm{cap}}.
```

The odd-integralized comparison family

```math
\mathcal R_{\mathrm{int}}
:=
\{o_A(v(L))v(L):L\text{ legal}\}
\subseteq
\mathcal S_{\mathbb Z}^{+}
```

is a separate branch, not an intermediate member of that chain. Because
$o_A(v(L))$ is odd, it meets the canonically normalized dyadic branch only
when $o_A(v(L))=1$, precisely at an original legal zero-fiber source. This
two-axis view asks which failure comes from integrality, dyadic normalization,
legality, rooting, or cap primitivity without asserting false set
containments.

**Gate.** Classify the outcome as one of:

- bounded local extinction;
- extinction only after causal-cone wrap or full-lap holonomy;
- unbounded state growth without a bounded certificate;
- or a genuine surviving/specimen family.

Every outcome changes the theory, even without CTF-C1 or CTF-C2.

### Phase VI — Canonical promotion and renewed closure assessment

A CTF object should become canonical only if it is:

1. lossless or has a proved reconstruction interface;
2. local or compositional under natural legal moves;
3. stable across rows and scales;
4. genuinely compressive;
5. exactly connected to cap geometry, rational response, and obstruction;
6. informative on the zero fiber without being defined only there.

The digit-debt ladder is the leading candidate. The laminar cap tree, first-return edit system, and exchange grammar may become coequal components if no one coordinate is sufficiently compressive.

Only after this gate should the program reassess whether the mechanics imply descent, acyclicity, nonattainment, or a different closure architecture.

## 10. Proposed probe suite

No probe is launched by this proposal. Each item below first needs a focused tool design and must follow the repository's detached, streaming, durable output rules.

### CTF-M1 — Digit-debt orbit atlas

**Predicate.**

```math
Q_{B+1}^{\mathrm{mod}}
=
\operatorname{Step}_a^{\mathrm{debt}}
\left(Q_B^{\mathrm{mod}}\right).
```

**Domain.** The Phase II three-row pilot, followed by preregistered row prefixes only after each resource and compression gate. The complete CTF-E1 population is the final stage, not the first run.

**Record.** Class order, class-shadow period, a compact transient and vector-cycle certificate, motif counts, and reconstruction checks. Use functional-graph memoization or exact period jumps; do not write one full orbit per profile when many profiles share states or a period is long.

**Falsification target.** Any recurrence, bounded-alphabet, class-shadow, or reconstruction mismatch is an implementation or theorem-scope failure.

### CTF-M2 — Dual-orbit synchronization atlas

**Predicate.**

```math
\operatorname{Sync}_B
=
Q_B^{\mathrm{mod}}
-
A\left\lfloor\frac y{2^B}\right\rfloor.
```

**Domain.** The same staged domains as M1, at all scales through Archimedean extinction and modular cycle closure.

**Record.** Bit disagreement, support components, causal persistence, top-adaptive section, and cross-links to every excursion.

**Falsification target.** A nonintegral profile with $\operatorname{Sync}_B=0$ at any scale would refute (5.1).

### CTF-M3 — Complete exchange-pair anatomy

**Predicate.**

```math
\operatorname{cl}_A(v(\widetilde L))
=
\operatorname{cl}_A(v(L))
\iff
A^{-1}\left(v(\widetilde L)-v(L)\right)\in\mathbb Z^u.
```

**Domain.** All $11{,}667$ unordered positive-to-positive within-class pairs, reconstructed by regrouping the raw CTF-E1 records. Track the two height-zero-control incidences separately.

**Record.** The complete Phase III schema, with all pairs retained rather than one deterministic target.

**Falsification target.** Any nonintegral response difference is a class-index failure. An exchange whose common-refinement holonomy change is confined to one interval while $D\nmid\Delta N_i$ would contradict the one-interval holonomy consequence.

### CTF-M4a — Root and phase-symmetry quotient

**Predicate.**

```math
\widetilde L=\mathcal R_sL,
\qquad
\widetilde a=\mathcal R_sa,
```

Here $\mathcal R_s$ is a cyclic phase shift retained only when its conjugacy transport of the indexed bridge data has been proved.

**Domain.** The staged M1 domains, deduplicated by indexed row and profile.

**Record.** Exact transport of $A$, source, cap tree, scale field, and return partition under admissible rerooting, together with stabilizers and a reconstructive quotient key.

**Falsification target.** Any proposed quotient that identifies states without reconstructing their phase transport.

### CTF-M4b — Cap-deletion algebra

**Predicate.**

```math
\widetilde L=\mathcal D_h(L).
```

**Domain.** The staged M1 domains after the M4a phase convention has been frozen.

**Record.** Exact changes in every coupled state layer, deletion-path commutation and braid relations, cap-tree topology, edge charge, and normal-form candidates.

**Falsification target.** Any deletion annotation that fails to reconstruct the target profile and source, or any proposed commutation law that changes the endpoint.

### CTF-M4c — Cell-edit charge landscape

**Predicate.**

```math
L\sim_{\mathrm{cell}}\widetilde L.
```

**Domain.** The staged complete legal languages, with fixed-height, height-renormalizing, and rerooting transitions tagged separately.

**Record.** The normalized and rooted residue images $\mathcal R_{\mathrm{leg}}^\star$, class-fiber sizes, edge-charge spectra $\Gamma_{\mathrm{cell}}^\star$, generated subgroups, graph components, neutral path lengths or disconnection certificates, failed-edit predicates, and exact state-layer changes.

**Falsification target.** Any edge that violates legality or whose source difference, response difference, or obstruction charge is not reconstructed exactly.

### CTF-M4d — First-return edit and common-refinement atlas

**Predicates.**

```math
N_i(L)=\Theta_{I_i}(v(L)),
\qquad
A_i\delta_{i+1}^{\mathrm{ex}}
-B_i\delta_i^{\mathrm{ex}}
=\Delta N_i.
```

**Domain.** M4b and M4c transitions after common refinement of their entrance partitions. Rational source-side annotations and synchronized integral annotations are stored as separate schemas.

**Record.** Entrance split/merge, interval subdivision/concatenation, contracted source changes, dense-source holonomy, and—only on the integral branch—endpoint pins, CRT windows, and divided closure.

**Falsification target.** Any interval edit whose common-refinement annotations fail to reconstruct both source contractions, or any rational-only profile incorrectly assigned an integral endpoint conclusion.

### CTF-M5 — Reverse terminating-basin grammar

**Predicate.**

```math
Q_B^{\mathrm{mod}}
=
A b_B+2Q_{B+1}^{\mathrm{mod}},
\qquad
b_B\in\{0,1\}^u.
```

**Domain.** Rowwise reverse trees from zero, intersected successively with the declared relaxation filters. Use a symbolic DAG, decision diagram, or another exact compressed representation if explicit predecessor enumeration grows exponentially.

**Record.** Exact attrition and nearest surviving states at every filter, with no inference from an empty downstream population.

**Falsification target.** A reverse state declared impossible that reconstructs a valid forward path.

### CTF-M6 — Held-out row validation

This begins only after the M1--M2 pilot and M3--M4 transition anatomy expose a candidate motif grammar. Choose new rows prospectively, freeze the motif dictionary first, and measure:

```math
\frac{
\#\{\text{transitions reconstructed by the frozen dictionary}\}
}{
\#\{\text{held-out transitions}\}
}.
```

Universal promotion requires exact reconstruction or a theorem explaining every residual family. Retrofitting one new label per residual is not compression.

### CTF-M7 — Mechanical-row genealogy transport

**Predicate.** For a declared continued-fraction or Christoffel parent
triple, construct and verify a candidate word substitution
$\operatorname{Sub}_{\mathrm{row}}$ and phase $s$ by

```math
\mathcal R_s a^{\mathrm{child}}
=
\operatorname{Sub}_{\mathrm{row}}\!\left(
a^{\mathrm{left}},
a^{\mathrm{right}}
\right).
```

**Domain.** Prospectively chosen coprime positive-determinant parent/child
row triples, disjoint from the rows used to define
$\operatorname{Sub}_{\mathrm{row}}$. Profile-level tests include only
profiles for which a precise lift or concatenation map is declared.

**Record.** Exact word and root transport; success, residual, or nonexistence of a profile lift; induced cap-tree transformation; substitution of debt tiles and causal cones; first-return alphabet transport; and the change of $D$, class order, and scale period without identifying residues from different cokernels.

**Falsification target.** A frozen substitution that fails to reconstruct the child increment word, or a claimed profile/mechanics transport that cannot reconstruct the child source and annotations.

## 11. Theory targets produced by the mechanics program

The first theory targets are structural, not exclusion statements:

1. **Debt-renormalization theorem.** Reconstruction, finite alphabet, class rotation, positive terminating basin, and causal cone.
2. **Dual-orbit synchronization theorem.** Exact equivalence between integral repayment and modular/Archimedean orbit synchronization.
3. **Cap-to-code and debt-localization theorem.** Prove that the top $B$ cap layers determine $P_B$, then characterize exactly what additional lower-layer or interval data is required for any localized $Q_B^{\mathrm{mod}}$ window.
4. **Cap-deletion edit theorem.** Finite topological types and exact arithmetic annotations under $\mathcal D_h$.
5. **Return-edit theorem.** Exact split, merge, concatenation, and common refinement of first-return arcs under profile edits.
6. **Exchange-causal theorem.** Fixed-height edits with localized $\operatorname{supp}\Delta v$ remain causally separated before wrap and satisfy a classified coupled holonomy after overlap; no such locality is assumed for height-renormalizing edits.
7. **Primitive exchange theorem.** A reconstructive basis or normal form for support-minimal class-neutral source differences.
8. **Scale-period theorem.** Relate bounded vector cycles to $o_A(v(L))$,
   $\operatorname{ord}_{o_A(v(L))}(2)$ for $o_A(v(L))>1$, and the
   mechanical row.
9. **Zero-basin realization theorem.** Characterize which terminating debt paths reconstruct legal dyadic profiles.

Any later closure theorem should be stated as a consequence of one or more of these mechanics, not as the organizing assumption behind them.

## 12. Risks and stopping rules

### Coordinate without compression

The digit-debt ladder may be only operator-valued binary long division. Do not call it canonical merely because it is exact. It must yield stable motifs, causal theorems, a block renormalization, or a normal form.

### Neutral-move starvation

Same-class legal pairs are sparse. Do not infer that the full geometry lacks local moves. Work in the charged legal graph and study neutral composite paths.

### Rational/integral conflation

The CTF-E5 excursions are Archimedean rational objects. Integral pin, valuation, cap-repayment descent, and positive peeled-endpoint conclusions apply only after synchronization.

### Adaptive-scale discontinuity

One selected scale can hide earlier components, later splitting, or extinction. Record the complete forward deletion forest and its reverse-scale birth/merge view.

### Return-partition discontinuity

Profile edits may change the top-entrance partition. Compare interval data only after taking a common refinement.

### Root and normalization discontinuity

A single height edit may force rerooting or change $H$, thereby changing every source coordinate. Separate indexed fixed-height edits, height renormalizations, and canonical rerooting.

### Terminology collision

Keep distinct:

- cap-character return;
- top-entrance first return;
- digit-debt termination;
- primitive word;
- cap-primitive tower;
- primitive excursion;
- support-minimal exchange;
- normalized closure-error wall;
- modular digit wall;
- top-adaptive scale;
- pre-operator wall heuristic.

### Overfitting the ten rows

Use nested row cutoffs for motif discovery and prospectively held-out rows for validation. No finite motif becomes universal because it covers the current panel.

### Closure bias

A successful round may produce a dynamics, invariant, generator, normal form, or proof that unbounded memory is intrinsic. It need not immediately prove CTF-C1 or CTF-C2.

## 13. Immediate work order

1. Formally audit the digit-debt and dual-orbit package in §§4--5.
2. Implement the bounded M3 census by regrouping the raw CTF-E1 records into the exact $11{,}667$ positive-pair space, keeping the two height-zero controls separate.
3. Design and run the three-row M1--M2 pilot with exact state sharing, compact cycle certificates, and a declared full-panel resource estimate.
4. Run M4a--M4d as separate symmetry/root, cap-deletion, cell-charge, and common-refinement tasks; do not collapse their transition notions.
5. Extract and freeze a first motif dictionary, then evaluate its growth under nested rows.
6. Route the first frozen dictionary and its residual families through a focused structural theory review before authorizing full-panel expansion.
7. Use that review to choose the staged M1--M4 extension, prospective M6--M7 row tests, and only then the reverse zero-basin analysis.
8. Reconcile IA Directions 05 only after this standalone program produces an accepted canonical mechanism or a clear negative conclusion about one.

## 14. Recording boundary

This proposal does not modify [`IA Directions 05`](../../../directions/ia-directions-05.md), State Packet 06, canonical debt tables, root TODOs, or the current `CTF-C1`/`CTF-C2` dispositions.

The digit-debt and synchronization identities should be promoted to the CTF results file and theory result index only after their separate formal audit. Probe outputs belong under `working_data/cap_tower_first_return/`, with one factual multi-run summary for each completed mechanics round. A later user-requested strategy reconciliation can decide whether this mechanism-first program replaces the closure-first priority in the canonical direction stack.
