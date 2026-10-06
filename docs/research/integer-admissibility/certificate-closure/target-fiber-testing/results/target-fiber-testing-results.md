# Target-Fiber Testing Results

Date: 2026-09-03; maintained through 2026-09-05

Status: active standalone theorem layer for decision-independent canonical
target certificates; one exact calibration-row zero-fiber exclusion and an
arbitrary-width cut-index normal form proved; no uniform row-family or
infinite-row cycle exclusion claimed

This file follows the
[`Research Results File Standard`](../../../../results-file-standard.md), including
its stable-label, status, scope, derivation, and reusable-named-subresult
rules. Chronology and program interpretation remain in the
[`work ledger`](../work/target-fiber-testing-work.md). The ambient quotient
interpretation of the root-zero flag is checked in the
[`IA 16 open-return audit`](../../../archive/intake-through-2026-09-09/IA16-open-return-audit.md).

## Common Result Context

Assume

```math
n=u+z,\qquad 0<z<u,\qquad \gcd(u,z)=1,\qquad
D:=2^n-3^u>1.
\tag{TFT-C.1}
```

Let

```math
\Gamma_{u,z}:=\langle u,z\rangle,qquad
P:=\mathbb Z_{\ge0}\setminus\Gamma_{u,z},qquad
\mathcal J:=J(P).
\tag{TFT-C.2}
```

Every $I\in\mathcal J$ is a canonical legal ideal. For each $g\in P$, let
$s_+(g)\in\mathbb Z_{>0}$ be its positive dyadic--ternary cell mass and put

```math
S_+(A):=\sum_{g\in A}s_+(g)
\qquad(A\subseteq P).
\tag{TFT-C.3}
```

Let $E_D:\mathcal J\to\mathbb Z/D\mathbb Z$ be the canonical flat endpoint.
The imported unit $\kappa_D\in(\mathbb Z/D\mathbb Z)^\times$ satisfies

```math
E_D(I)=1+\kappa_DS_+(I)\pmod D.
\tag{TFT-C.4}
```

## Imported Foundations

1. `SDP-R18.5`--`SDP-R18.9` identify canonical legal bridges with
   $\mathcal J$.
2. `EIS-R6` proves (TFT-C.3)--(TFT-C.4), positivity of every $s_+(g)$,
   and injectivity of $I\mapsto S_+(I)$ on the fixed row.

## TFT-R1. Exact Cell-Transcript Interval

**Status: Proved in the common result context.**

Let a finite decision-independent cell transcript be
$\tau=(Q_\tau^+,Q_\tau^-)$, where $Q_\tau^+$ records queried cells observed
inside the hidden legal ideal and $Q_\tau^-$ records queried cells observed
outside it. Define

```math
A_\tau:=\mathord\downarrow Q_\tau^+,qquad
U_\tau:=\mathord\uparrow Q_\tau^-,qquad
B_\tau:=P\setminus U_\tau,qquad
F_\tau:=B_\tau\setminus A_\tau.
\tag{TFT-R1.1}
```

If $A_\tau\subseteq B_\tau$, then the compatible legal-bridge fiber is
exactly

```math
\boxed{
\mathcal B_\tau
=\{I\in\mathcal J:A_\tau\subseteq I\subseteq B_\tau\}
\cong J(F_\tau).}
\tag{TFT-R1.2}
```

Its exact positive-mass extrema and width are

```math
\boxed{
\min_{I\in\mathcal B_\tau}S_+(I)=S_+(A_\tau),qquad
\max_{I\in\mathcal B_\tau}S_+(I)=S_+(B_\tau),qquad
W_\tau:=S_+(B_\tau)-S_+(A_\tau)=S_+(F_\tau).}
\tag{TFT-R1.3}
```

Moreover,

```math
\boxed{
|\mathcal B_\tau|=1
\iff A_\tau=B_\tau
\iff F_\tau=\varnothing
\iff W_\tau=0.}
\tag{TFT-R1.4}
```

**Proof.** If $g\in Q_\tau^+$ lies in an order ideal $I$, then
$\mathord\downarrow g\subseteq I$. If $g\in Q_\tau^-$ lies outside $I$,
then $I\cap\mathord\uparrow g=\varnothing$. Hence every compatible $I$
lies in the interval in (TFT-R1.2). Conversely, every order ideal between
$A_\tau$ and $B_\tau$ realizes the transcript. Removing $A_\tau$ gives the
standard order-isomorphism from this interval to the ideal lattice of the
induced poset $F_\tau$.

Every cell mass is positive, so the minimum and maximum occur at the two
interval endpoints and subtraction gives (TFT-R1.3). If $F_\tau$ is
nonempty, its induced poset has at least the empty ideal and a nonempty
principal ideal, so $|J(F_\tau)|\ge2$; positivity also gives
$S_+(F_\tau)>0$. This proves all equivalences in (TFT-R1.4). $\square$

## TFT-R2. Absolute-Phase Mass-Interval Certificate

**Status: Proved in the common result context.**

For $a\in\mathbb Z/D\mathbb Z$, define its absolute positive-mass phase

```math
t_D(a):=[\kappa_D^{-1}(a-1)]_D\in\{0,\ldots,D-1\},qquad
\phi_\tau(a):=[t_D(a)-S_+(A_\tau)]_D.
\tag{TFT-R2.1}
```

Define the transcript certificate

```math
\operatorname{MassMiss}_\tau(a)
:=\mathbf1_{\{
[S_+(A_\tau),S_+(B_\tau)]
\cap(t_D(a)+D\mathbb Z)=\varnothing
\}}.
\tag{TFT-R2.2}
```

Then

```math
\boxed{
\operatorname{MassMiss}_\tau(a)=1
\iff \phi_\tau(a)>W_\tau
\Longrightarrow
a\notin E_D(\mathcal B_\tau).}
\tag{TFT-R2.3}
```

**Bound Result.** At a fixed transcript,

```math
\boxed{
\#\{a:\operatorname{MassMiss}_\tau(a)=0\}
=\min(D,W_\tau+1),qquad
\#\{a:\operatorname{MassMiss}_\tau(a)=1\}
=D-\min(D,W_\tau+1).}
\tag{TFT-R2.4}
```

The compatible bridge count obeys

```math
\boxed{|\mathcal B_\tau|\le W_\tau+1.}
\tag{TFT-R2.5}
```

**Proof.** Equation (TFT-C.4) gives $E_D(I)=a$ only if
$S_+(I)\in t_D(a)+D\mathbb Z$. Equation (TFT-R1.3) places every compatible
mass in the displayed integer interval, proving soundness. The least integer
at least $S_+(A_\tau)$ in the target congruence class is
$S_+(A_\tau)+\phi_\tau(a)$. It belongs to the interval exactly when
$\phi_\tau(a)\le W_\tau$, proving (TFT-R2.3).

The map $a\mapsto t_D(a)$ is a permutation because $\kappa_D$ is a unit.
An integer interval of width $W_\tau$ represents exactly
$\min(D,W_\tau+1)$ residue classes modulo $D$, proving (TFT-R2.4). Finally,
`EIS-R6` makes the masses of distinct members of $\mathcal B_\tau$ distinct
integers inside an interval containing $W_\tau+1$ integers, which proves
(TFT-R2.5). $\square$

**Discussion.** The certificate uses the absolute empty-ideal anchor through
the term $a-1$ and is not translation-blind. It consults neither endpoint
occupancy nor an exact endpoint image. At any fixed transcript it treats zero
as one target phase among $D$ affine phases; possible zero selectivity can
therefore arise only from target-dependent legal refinement, an additional
cycle restriction, or a new certificate, not from the one-state capacity in
(TFT-R2.4).

## TFT-R3. Reconstruction Completion Boundary

**Status: Proved in the common result context.**

Consider finite binary decision trees whose internal query at transcript
$\tau$ chooses $g\in F_\tau$ and branches on $g\in I$ versus $g\notin I$.
A leaf may reject target $a$ only by (TFT-R2.2). Without any properness
restriction,

```math
\boxed{
\text{a complete rejecting tree for }a\text{ exists}
\iff a\notin E_D(\mathcal J).}
\tag{TFT-R3.1}
```

If every leaf is required to be bridge-nonreconstructive, then every leaf
must instead satisfy

```math
\boxed{
F_\tau\ne\varnothing,qquad
W_\tau>0,qquad
\phi_\tau(a)>W_\tau.}
\tag{TFT-R3.2}
```

On any row where $E_D$ is injective, bridge and endpoint reconstruction are
equivalent at every transcript:

```math
\boxed{
|E_D(\mathcal B_\tau)|=1
\iff |\mathcal B_\tau|=1
\iff F_\tau=\varnothing.}
\tag{TFT-R3.3}
```

**Proof.** Querying every cell produces one leaf for each $I\in\mathcal J$,
with $A_\tau=B_\tau=I$ and $W_\tau=0$. If $a$ is absent, then
$S_+(I)\notin t_D(a)+D\mathbb Z$ at every leaf, so every leaf rejects. If
$a$ is occupied, a witness $I$ follows one root-to-leaf path and belongs to
every compatible fiber on that path; soundness of (TFT-R2.3) prevents that
path from ending in rejection. This proves (TFT-R3.1). Equation (TFT-R3.2)
follows from TFT-R1.4 and TFT-R2.3. If $E_D$ is injective, its restriction to
every $\mathcal B_\tau$ is injective, proving (TFT-R3.3). $\square$

**Discussion.** Equation (TFT-R3.1) is an exact warning: success obtained
only after singleton leaves is exhaustive occupancy in decision-tree form.
The open problem for this certificate class is the existence and complexity
of a complete cover by intervals satisfying (TFT-R3.2), together with the
full distribution of $|\mathcal B_\tau|$ and
$|E_D(\mathcal B_\tau)|$ at its leaves.

## TFT-R4. Exact Decision--Reconstruction Game

**Status: Proved in the common result context.**

**Bound Result.**

For a consistent interval state $(A,B)$ and target $a$, let
$\mathcal B(A,B):=[A,B]$ and $F:=B\setminus A$. Define
$V_a(A,B)\in\mathbb Z_{\ge0}$ recursively by

```math
\boxed{
V_a(A,B):=
\begin{cases}
|\mathcal B(A,B)|,
&\operatorname{MassMiss}_{(A,B)}(a)=1,\\
0,
&F=\varnothing\text{ and }
  \operatorname{MassMiss}_{(A,B)}(a)=0,\\
\displaystyle
\max_{g\in F}\min\left{
V_a(A\cup\mathord\downarrow g,B),
V_a(A,B\setminus\mathord\uparrow g)
\right},
&\text{otherwise}.
\end{cases}}
\tag{TFT-R4.1}
```

Here each closure is taken inside $P$; because $g\in B\setminus A$, both
children are consistent strict subintervals. For every integer $q\ge1$,

```math
\boxed{
V_a(\varnothing,P)\ge q
\iff
\begin{array}{l}
\text{there exists a complete cell-query tree for target }a\\
\text{whose every leaf is a mass miss and retains at least }q
\text{ legal bridges.}
\end{array}}
\tag{TFT-R4.2}
```

Consequently,

```math
\boxed{
V_a(\varnothing,P)=0\iff a\in E_D(\mathcal J),qquad
V_a(\varnothing,P)=1
\iff
\begin{array}{l}
a\notin E_D(\mathcal J),\text{ but every complete mass-miss}\\
\text{tree has a bridge-reconstructive leaf},
\end{array}}
\tag{TFT-R4.3}
```

while $V_a(\varnothing,P)\ge2$ is equivalent to a complete
bridge-nonreconstructive mass-miss tree.

**Proof.** Querying $g\in F$ partitions $[A,B]$ into the ideals containing
$g$, which form
$[A\cup\mathord\downarrow g,B]$, and the ideals omitting $g$, which form
$[A,B\setminus\mathord\uparrow g]$. At a mass-miss state, stopping retains
the entire current fiber, and no further split can increase the minimum leaf
fiber size. At a nonrejecting singleton, the unique compatible ideal has
endpoint $a$, so no rejecting continuation exists. Backward induction over
$|F|$ proves (TFT-R4.1)--(TFT-R4.2). Equation (TFT-R4.3) then follows from
TFT-R3.1 and the definition of the retained-fiber value. $\square$

**Discussion.** This recurrence is exact but does not assert that the state
space is small. A lower bound is certified by an explicit controller policy;
an upper bound requires an adversarial reply for every available query at
every surviving state. Thus state-space explosion is itself a predeclared
outcome rather than evidence for either target exclusion or reconstruction.

## TFT-R5. Incident-Edge Properness Criterion

**Status: Proved in the common result context.**

**Bound Result.**

For $I\in\mathcal J$, let $\operatorname{Inc}(I)$ be the set of Hasse edges
$J\lessdot K$ of $\mathcal J$ with $I\in\{J,K\}$. Then

```math
\boxed{
\begin{aligned}
&\exists\ A\subseteq I\subseteq B,quad A\ne B,quad
\operatorname{MassMiss}_{(A,B)}(a)=1\\
&\qquad\iff
\exists\ (J\lessdot K)\in\operatorname{Inc}(I),quad
\operatorname{MassMiss}_{(J,K)}(a)=1.
\end{aligned}}
\tag{TFT-R5.1}
```

Writing $K=J\cup\{g\}$ and $m:=S_+(J)$, the edge test is exactly

```math
\boxed{
\operatorname{MassMiss}_{(J,K)}(a)=1
\iff [t_D(a)-m]_D>s_+(g).}
\tag{TFT-R5.2}
```

Consequently, if

```math
\boxed{
\exists I\in\mathcal J\quad
\forall e\in\operatorname{Inc}(I),quad
\operatorname{MassMiss}_e(a)=0,}
\tag{TFT-R5.3}
```

then no complete bridge-nonreconstructive mass-miss tree exists and
$V_a(\varnothing,P)\le1$. If $a$ is absent, equality holds:

```math
\boxed{
a\notin E_D(\mathcal J)\ \wedge\ \text{(TFT-R5.3)}
\Longrightarrow V_a(\varnothing,P)=1.}
\tag{TFT-R5.4}
```

Conversely, every $I$ has some proper mass-miss interval neighborhood iff
the rejecting incident Hasse edges cover all vertices of $\mathcal J$.

**Proof.** Every Hasse edge is itself an ideal-lattice interval and is
realized by querying all cells below its lower endpoint present and all cells
outside its upper endpoint absent. This proves the reverse implication in
(TFT-R5.1).

For the forward implication, let $I\in[A,B]$ with $A\ne B$. If $A\ne I$,
the finite interval $[A,I]$ contains a lower Hasse neighbor $J\lessdot I$.
If $A=I$, then $B\ne I$ and $[I,B]$ contains an upper Hasse neighbor
$I\lessdot K$. In either case the incident edge interval is contained in
$[A,B]$. A subinterval of a mass-miss integer interval is again a mass miss,
which proves (TFT-R5.1). Equation (TFT-R5.2) is TFT-R2.3 with width
$S_+(K)-S_+(J)=s_+(g)$. Statement (TFT-R5.3) excludes every proper
mass-miss leaf containing $I$, hence every complete tree has a reconstructive
leaf on the path of $I$ and has value at most one. If $a$ is absent,
TFT-R4.3 gives value at least one, proving (TFT-R5.4). The final equivalence
is (TFT-R5.1) applied to every vertex. $\square$

**Discussion.** Full rejecting-edge coverage is necessary for a proper
decision-tree partition but is not sufficient: the selected edge
neighborhoods may overlap incompatibly. Failure is therefore a conclusive
reconstruction boundary for this certificate class, while success routes to
the maximin recurrence rather than proving a proper tree exists.

## TFT-R6. Root-Excluded Target Family

**Status: Proved in the common result context.**

Put

```math
W_{u,z}:=S_+(P),\qquad
\rho_{\mathrm{mech}}
:=\sum_{t=0}^{u-1}
2^{t+\lfloor tz/u\rfloor}3^{u-1-t}.
\tag{TFT-R6.1}
```

Then

```math
\boxed{
W_{u,z}
=\frac{\rho_{\mathrm{mech}}-(3^u-2^u)}4.}
\tag{TFT-R6.2}
```

Define the root-excluded target family

```math
\mathcal H_{\mathrm{root}}(u,z)
:=
\left\{
1+\kappa_Dt\pmod D:
t\in\mathbb Z,
W_{u,z}<t<D
\right\}.
\tag{TFT-R6.3}
```

**Bound Result.** This family is exactly the set of targets rejected by the
unqueried root mass interval:

```math
\boxed{
a\in\mathcal H_{\mathrm{root}}(u,z)
\iff
\operatorname{MassMiss}_{(\varnothing,P)}(a)=1.}
\tag{TFT-R6.4}
```

Consequently,

```math
\boxed{
|\mathcal H_{\mathrm{root}}(u,z)|
=D-\min(D,W_{u,z}+1),
\qquad
E_D^{-1}(a)=\varnothing
\quad(a\in\mathcal H_{\mathrm{root}}(u,z)).}
\tag{TFT-R6.5}
```

Every $a\in\mathcal H_{\mathrm{root}}(u,z)$ has the maximum game value

```math
\boxed{V_a(\varnothing,P)=|J(P)|.}
\tag{TFT-R6.6}
```

In particular, no member of $\mathcal H_{\mathrm{root}}(u,z)$ can supply a
neutral descent or a second canonical zero ideal:

```math
\boxed{
a\in\mathcal H_{\mathrm{root}}(u,z)
\Longrightarrow
\nexists I\ne J\in J(P)
\text{ with }E_D(I)=E_D(J)=a.}
\tag{TFT-R6.7}
```

The same remains true after translating the endpoint map by $-a$: the new
zero fiber is empty, rather than multiply occupied.

**Proof.** The maximal legal ideal is $P$. Its canonical bridge has heights
$L_t=\lfloor tz/u\rfloor$ for $0\le t<u$ and terminal height zero. The
rooted numerator formula therefore gives

```math
\rho(P)
=\sum_{t=0}^{u-1}2^t3^{u-1-t}
=3^u-2^u.
```

Equation `EIS-R6.8` applied to $P$ proves (TFT-R6.2). At the unqueried root,
$A=\varnothing$, $B=P$, and the target phase is $t_D(a)$. Thus `TFT-R2.3`
gives a miss exactly when $t_D(a)>W_{u,z}$. Since
$t\mapsto1+\kappa_Dt$ permutes the $D$ target residues, this is precisely
(TFT-R6.3)--(TFT-R6.5). The first branch of `TFT-R4.1` gives (TFT-R6.6),
and an empty fiber gives (TFT-R6.7). Translation changes only the target
label and not the empty preimage. $\square$

**Discussion.** The family is an explicit modular arithmetic progression in
endpoint coordinates and an ordinary terminal interval in absolute-mass
phase. It is generally a proper subset of the missing endpoint targets:
phases inside $[0,W_{u,z}]$ may still fail to be legal ideal masses. If zero
belongs to the family, the row has a depth-zero analytic zero exclusion, but
the family cardinality and its nonzero members prevent that fact alone from
establishing zero-specificity.

## TFT-R7. Single-Cell Incomparability Gap

**Status: Proved in the common result context under the additional
subcritical-width hypothesis $W_{u,z}<D$.**

For $g\in P$, write

```math
\begin{aligned}
P_{\le g}&:=\{h\in P:h\le_P g\},
&P_{\ge g}&:=\{h\in P:g\le_P h\},\\
P_{\parallel g}&:=P\setminus(P_{\le g}\cup P_{\ge g}),
&d_g&:=S_+(P_{\le g}),\\
u_g&:=S_+(P_{\ge g}),
&i_g&:=S_+(P_{\parallel g}).
\end{aligned}
\tag{TFT-R7.1}
```

The two transcript intervals produced by querying whether $g$ belongs to a
hidden legal ideal have positive-mass hulls

```math
\boxed{
[0,W_{u,z}-u_g]
\quad\text{and}\quad
[d_g,W_{u,z}].}
\tag{TFT-R7.2}
```

Define the internal one-cell gap and its target image by

```math
\begin{aligned}
\mathcal G_g
&:=\{t\in\mathbb Z:W_{u,z}-u_g<t<d_g\},\\
\mathcal H_g
&:=\{1+\kappa_Dt\pmod D:t\in\mathcal G_g\}.
\end{aligned}
\tag{TFT-R7.3}
```

**Bound Result.** Every $a\in\mathcal H_g$ is rejected by the complete
depth-one tree that queries $g$, and

```math
\boxed{
|\mathcal G_g|
=\max\{0,d_g+u_g-W_{u,z}-1\}
=\max\{0,s_+(g)-i_g-1\}.}
\tag{TFT-R7.4}
```

Thus a nonempty internal one-cell hole family exists exactly when

```math
\boxed{s_+(g)>i_g+1.}
\tag{TFT-R7.5}
```

Let

```math
q_g:=\min\bigl(
|\{I\in\mathcal J:g\in I\}|,
|\{I\in\mathcal J:g\notin I\}|
\bigr).
\tag{TFT-R7.6}
```

Then

```math
\boxed{
a\in\mathcal H_g
\Longrightarrow
V_a(\varnothing,P)\ge q_g.}
\tag{TFT-R7.7}
```

In particular, $q_g\ge2$ gives a complete bridge-nonreconstructive
one-query exclusion simultaneously for every target in $\mathcal H_g$.
These targets are residual holes inside the root-allowed phase interval, not
members of $\mathcal H_{\mathrm{root}}(u,z)$.

**Proof.** The positive response to the query forces
$P_{\le g}\subseteq I\subseteq P$, while the negative response forces
$\varnothing\subseteq I\subseteq P\setminus P_{\ge g}$. Result `TFT-R1`
therefore gives (TFT-R7.2). Since both hulls lie in $[0,W_{u,z}]$ and
$W_{u,z}<D$, a target phase meets neither hull exactly when it lies in
$\mathcal G_g$. Result `TFT-R2` then proves simultaneous rejection on both
leaves.

The principal lower and upper sets intersect only at $g$, while their
complement is $P_{\parallel g}$. Hence

```math
d_g+u_g-W_{u,z}=s_+(g)-i_g,
```

which proves (TFT-R7.4)--(TFT-R7.5). The two leaves retain precisely the two
populations in (TFT-R7.6), so the displayed tree and `TFT-R4.2` prove
(TFT-R7.7). Finally, every phase in $\mathcal G_g$ lies between $0$ and
$W_{u,z}$, whereas `TFT-R6.3` has phase strictly above $W_{u,z}$. $\square$

**Discussion.** This is an absolute-phase legal separator strictly between
the root hull and full endpoint reconstruction. Its success is controlled by
one cell's mass dominance over every incomparable cell. Its failure preserves
an exact adversarial overlap inequality for every cell rather than merely a
negative search outcome.

## TFT-R8. Frobenius-Top Reconstructive Gap

**Status: Proved in the common result context under $u,z\ge2$ and
$W_{u,z}<D$.**

Let

```math
F_{u,z}:=uz-u-z=\Phi(1,1).
\tag{TFT-R8.1}
```

Then $F_{u,z}$ is the unique maximal cell of $P$, and

```math
\boxed{
s_+(F_{u,z})=2^{u-3},\qquad
P_{\le F_{u,z}}=P,\qquad
P_{\ge F_{u,z}}=\{F_{u,z}\}.}
\tag{TFT-R8.2}
```

Its `TFT-R7` gap is

```math
\boxed{
\mathcal G_{F_{u,z}}
=\{W_{u,z}-2^{u-3}+1,\ldots,W_{u,z}-1\},
\qquad
|\mathcal G_{F_{u,z}}|=\max(0,2^{u-3}-1).}
\tag{TFT-R8.3}
```

The positive query leaf is the singleton $\{P\}$, so

```math
\boxed{q_{F_{u,z}}=1.}
\tag{TFT-R8.4}
```

Thus this universal internal hole family is reconstructive and cannot by
itself establish $V_a(\varnothing,P)\ge2$.

**Proof.** In the reverse-product Frobenius coordinates of `SDP-R18e.2`,
every cell $\Phi(a,b)$ has $a,b\ge1$ and therefore lies below
$\Phi(1,1)$. Uniqueness of the coordinates makes the maximum unique. The
mass formula `EIS-R6.1` at $(a,b)=(1,1)$ gives $2^{u-3}$. Hence the principal
down-set and up-set are as in (TFT-R8.2), and `TFT-R7.3`--`TFT-R7.4` give
(TFT-R8.3). An ideal containing the unique maximum contains its complete
principal down-set $P$, proving (TFT-R8.4). $\square$

## TFT-R9. Bounded-Depth Family Recurrence

**Status: Proved in the common result context for every integer
$q\ge1$ and depth $h\ge0$.**

For a consistent state $(A,B)$ put

```math
\mathcal M_q(A,B)
:=\left\{
a\in\mathbb Z/D\mathbb Z:
\operatorname{MassMiss}_{(A,B)}(a)=1,
\ |\mathcal B(A,B)|\ge q
\right\}.
\tag{TFT-R9.1}
```

Define target families recursively by

```math
\begin{aligned}
\mathcal C_q^{(0)}(A,B)
&:=\mathcal M_q(A,B),\\
\mathcal C_q^{(h)}(A,B)
&:=\mathcal M_q(A,B)\\
&\quad\cup
\bigcup_{g\in B\setminus A}
\left(
\mathcal C_q^{(h-1)}(A\cup\mathord\downarrow g,B)
\cap
\mathcal C_q^{(h-1)}(A,B\setminus\mathord\uparrow g)
\right)
\qquad(h\ge1).
\end{aligned}
\tag{TFT-R9.2}
```

**Bound Result.** For every target $a$,

```math
\boxed{
a\in\mathcal C_q^{(h)}(A,B)
\iff
\begin{array}{l}
\text{there is a complete cell-query tree of depth at most }h\\
\text{rooted at }(A,B),\text{ all of whose leaves are mass misses}\\
\text{and retain at least }q\text{ compatible legal bridges.}
\end{array}}
\tag{TFT-R9.3}
```

Consequently,

```math
\boxed{
\mathcal C_q^{(0)}(A,B)
\subseteq\mathcal C_q^{(1)}(A,B)
\subseteq\cdots,
\qquad
a\in\bigcup_{h\ge0}\mathcal C_q^{(h)}(A,B)
\iff V_a(A,B)\ge q.}
\tag{TFT-R9.4}
```

**Proof.** At depth zero, a valid tree is a single mass-miss leaf retaining
at least $q$ bridges, which is exactly (TFT-R9.1). At positive depth, either
the root itself is such a leaf or the first query is some $g\in B\setminus
A$ and the target must admit a valid tree in both response children. Taking
the intersection for the two adversarial responses and the union over the
controller's possible queries gives (TFT-R9.2). Induction on $h$ proves
(TFT-R9.3). A tree of depth $h$ is also allowed at depth $h+1$, proving
monotonicity. Every finite query tree has finite depth, so `TFT-R4.2` gives
the final equivalence. $\square$

**Discussion.** This is the family-valued dual of the exact maximin game.
It measures how complete target families become decidable as query depth
increases while the retained-fiber floor $q$ prevents reconstruction. A
large residual hole set together with a small $\mathcal C_q^{(h)}$ is an
exact bounded-depth method limitation, not a proof-runtime lower bound.

## TFT-R10. Root Hole--Upper-Filter Duality

**Status: Proved in the common result context under the additional
subcritical-width hypothesis $W_{u,z}<D$.**

Let $\mathcal U(P)$ be the set of upper filters of $P$, including
$\varnothing$ and $P$. For a root-allowed target $a$, define its full-ideal
mass deficit by

```math
t_D(a)\le W_{u,z},
\qquad
r_D(a):=W_{u,z}-t_D(a).
\tag{TFT-R10.1}
```

Complementation gives a bijection

```math
J(P)\longleftrightarrow\mathcal U(P),
\qquad
I\longmapsto P\setminus I,
\tag{TFT-R10.2}
```

and the exact mass identity

```math
\boxed{
S_+(I)=t_D(a)
\iff
S_+(P\setminus I)=r_D(a).}
\tag{TFT-R10.3}
```

Consequently,

```math
\boxed{
a\in E_D(J(P))
\iff
r_D(a)\in S_+(\mathcal U(P)),
\qquad
a\notin E_D(J(P))
\iff
r_D(a)\notin S_+(\mathcal U(P)).}
\tag{TFT-R10.4}
```

Thus the residual root-allowed endpoint holes are exactly the missing
upper-filter masses in $[0,W_{u,z}]$ after the affine reversal
$t\mapsto W_{u,z}-t$.

**Proof.** The complement of an order ideal is an upper filter, and the
complement of an upper filter is an order ideal, proving (TFT-R10.2).
Additivity and $P=I\sqcup(P\setminus I)$ give

```math
S_+(P\setminus I)=W_{u,z}-S_+(I),
```

which proves (TFT-R10.3). Since both $S_+(I)$ and $t_D(a)$ lie in
$[0,W_{u,z}]\subset[0,D-1]$, the endpoint congruence (TFT-C.4) is equivalent
to the integer equality $S_+(I)=t_D(a)$. Applying the complement bijection
proves (TFT-R10.4). $\square$

**Discussion.** The duality turns residual endpoint exclusion into an exact
upper-filter subset-sum avoidance problem. It does not make that problem
easier: zero is distinguished only through the prescribed absolute value
$r_D(0)$, and the theorem supplies neither a bounded-depth certificate nor a
reason that this value should differ structurally from another missing mass.

## TFT-R11. Complemented Deficit-Game Conjugacy

**Status: Proved in the common result context under the additional
subcritical-width hypothesis $W_{u,z}<D$.**

For a consistent ideal-interval state $A\subseteq B$, put

```math
C:=P\setminus B,
\qquad
G:=P\setminus A.
\tag{TFT-R11.1}
```

Then $C\subseteq G$ are upper filters and complementation restricts to a
bijection

```math
\boxed{
\{I\in J(P):A\subseteq I\subseteq B\}
\longleftrightarrow
\{F\in\mathcal U(P):C\subseteq F\subseteq G\},
\qquad F=P\setminus I.}
\tag{TFT-R11.2}
```

The corresponding filter-mass hull is

```math
\boxed{
\min S_+(F)=S_+(C)=W_{u,z}-S_+(B),
\qquad
\max S_+(F)=S_+(G)=W_{u,z}-S_+(A).}
\tag{TFT-R11.3}
```

For every root-allowed target $a$ with deficit $r_D(a)$,

```math
\boxed{
\operatorname{MassMiss}_{(A,B)}(a)=1
\iff
r_D(a)\notin[S_+(C),S_+(G)].}
\tag{TFT-R11.4}
```

A cell query $g\in B\setminus A$ is carried to the same membership query on
$F$, with its two replies interchanged. It preserves the compatible-fiber
population and sends every phase interval $[x,y]\subseteq[0,W_{u,z}]$ to
the reversed deficit interval

```math
[W_{u,z}-y,W_{u,z}-x].
\tag{TFT-R11.5}
```

Therefore complementation conjugates the complete `TFT-R9` recurrence at
every depth $h$ and retained floor $q$ to the upper-filter mass-avoidance
game in the coordinate $r=W_{u,z}-t$.

**Proof.** Complements reverse inclusion, so $A\subseteq I\subseteq B$ is
equivalent to $P\setminus B\subseteq P\setminus I\subseteq P\setminus A$,
proving (TFT-R11.2). The endpoint masses follow from
$S_+(P\setminus I)=W_{u,z}-S_+(I)$ and `TFT-R1.3`, proving
(TFT-R11.3). For $t_D(a)\le W_{u,z}$,

```math
t_D(a)\notin[S_+(A),S_+(B)]
\iff
W_{u,z}-t_D(a)\notin
[W_{u,z}-S_+(B),W_{u,z}-S_+(A)],
```

which is (TFT-R11.4). The query response is interchanged because
$g\in I$ exactly when $g\notin P\setminus I$. Thus both child intervals and
their populations correspond bijectively. Induction in `TFT-R9.2`, together
with the interval reflection (TFT-R11.5), proves the recurrence conjugacy.
$\square$

**Discussion.** This result validates terminal-deficit reach as an exact
bounded-depth complexity statistic. It does not supply a growth law for that
reach; proving such a law requires controlling how adaptive queries split
the weighted upper-filter lattice.

## TFT-R12. Two-Slack Separator And Exact Adversary Recurrence

**Status: Proved in the `TFT-R11` filter-state context.**

Let $C\subseteq G$ be the upper-filter interval corresponding to an
ideal-interval state, and suppose

```math
r\in[S_+(C),S_+(G)].
```

Define its lower and upper target slacks by

```math
\ell_r(C):=r-S_+(C),
\qquad
u_r(G):=S_+(G)-r.
\tag{TFT-R12.1}
```

For every free cell $g\in G\setminus C$, put

```math
\delta_g^+(C,G)
:=S_+(P_{\ge g}\setminus C),
\qquad
\delta_g^-(C,G)
:=S_+(G\cap P_{\le g}).
\tag{TFT-R12.2}
```

Forcing $g$ into the hidden upper filter changes its lower bound to
$C\cup P_{\ge g}$, while forcing $g$ out changes its upper bound to
$G\setminus P_{\le g}$. Hence the two child mass hulls are

```math
\boxed{
[S_+(C)+\delta_g^+(C,G),S_+(G)],
\qquad
[S_+(C),S_+(G)-\delta_g^-(C,G)].}
\tag{TFT-R12.3}
```

**Bound Result.** The query $g$ rejects mass $r$ on both replies exactly
when

```math
\boxed{
\delta_g^+(C,G)>\ell_r(C)
\quad\text{and}\quad
\delta_g^-(C,G)>u_r(G).}
\tag{TFT-R12.4}
```

Define the depth-$h$ survival predicate by

```math
\begin{aligned}
\mathsf A_r^{(0)}(C,G)
&:=\mathbf1_{\{r\in[S_+(C),S_+(G)]\}},\\
\mathsf A_r^{(h)}(C,G)
&:=\mathbf1_{\{r\in[S_+(C),S_+(G)]\}}
\prod_{g\in G\setminus C}
\max\left\{
\mathsf A_r^{(h-1)}(C\cup P_{\ge g},G),
\mathsf A_r^{(h-1)}(C,G\setminus P_{\le g})
\right\}.
\end{aligned}
\tag{TFT-R12.5}
```

The empty product is one. For every root-allowed target $a$,

```math
\boxed{
\mathsf A_{r_D(a)}^{(h)}(\varnothing,P)=1
\iff
a\notin\mathcal C_1^{(h)}(\varnothing,P).}
\tag{TFT-R12.6}
```

When the predicate is one, choosing for each controller query any child with
predicate one is an exact adversary strategy proving that no mass-miss tree
of depth at most $h$ rejects $a$, even with singleton leaves allowed.

**Proof.** Since $C$ is an upper filter omitting the free cell $g$, it is
disjoint from $P_{\le g}$; since $G$ is an upper filter containing $g$, it
contains $P_{\ge g}$. The mass increments and decrements in (TFT-R12.2) are
therefore exact, proving (TFT-R12.3). Because the parent hull contains $r$,
the first child misses $r$ exactly when its lower endpoint exceeds $r$, and
the second misses exactly when its upper endpoint is below $r$. These are
the two inequalities in (TFT-R12.4).

At depth zero, survival is precisely failure of the mass-miss certificate.
At positive depth, the controller chooses $g$ and the adversary chooses a
reply. Survival against every controller choice is therefore the product
over $g$ of the disjunction of the two child survival predicates, which is
(TFT-R12.5). De Morgan duality applied inductively to `TFT-R9.2` at $q=1$
proves (TFT-R12.6). $\square$

**Discussion.** Equation (TFT-R12.4) is the statewise form of the one-cell
gap mechanism; at the root it recovers `TFT-R7`. Equation (TFT-R12.5)
separates a genuine target-specific depth lower bound from failure caused by
enumerating all target families. It remains an exact finite-state recurrence,
not an asymptotic depth bound.

## TFT-R13. Fixed-Pivot Boundary Criterion

**Status: Proved in the common result context under $W_{u,z}<D$.**

Fix a root-allowed target phase $t\in[0,W_{u,z}]$ and a legal ideal
$J\in J(P)$. Let $\operatorname{Max}(J)$ be the maximal-cell antichain of
$J$, and let $\operatorname{Min}(P\setminus J)$ be the minimal-cell
antichain of its complementary upper filter. For $h\ge0$, define

```math
\begin{aligned}
M_h^+(J)
&:=\max_{\substack{X\subseteq\operatorname{Max}(J)\\|X|\le h}}
S_+(\mathord\downarrow X),\\
M_h^-(J)
&:=\max_{\substack{Y\subseteq\operatorname{Min}(P\setminus J)\\|Y|\le h}}
S_+(\mathord\uparrow Y).
\end{aligned}
\tag{TFT-R13.1}
```

The empty-set mass is zero. Consider the fixed-pivot adversary that answers
every cell query $g$ by the legal rule $g\in J$.

**Bound Result.** This adversary keeps $t$ inside the compatible ideal-mass
hull after every query transcript of length at most $h$ if and only if

```math
\boxed{
M_h^+(J)\le t
\qquad\text{and}\qquad
M_h^-(J)\le W_{u,z}-t.}
\tag{TFT-R13.2}
```

In particular, (TFT-R13.2) implies

```math
\boxed{a\notin\mathcal C_1^{(h)}(\varnothing,P),}
\tag{TFT-R13.3}
```

where $t=t_D(a)$. If

```math
h\ge
\max\bigl\{|\operatorname{Max}(J)|,
|\operatorname{Min}(P\setminus J)|\bigr\},
```

then (TFT-R13.2) holds exactly when $S_+(J)=t$. Consequently, an absent
target admits no fixed-pivot adversary at all sufficiently large depths,
even though an adaptive adversary may continue to survive.

**Proof.** Against the fixed pivot, a transcript has queried some
$X\subseteq J$ positively and some $Y\subseteq P\setminus J$ negatively.
Its compatible mass hull is

```math
[S_+(\mathord\downarrow X),
 W_{u,z}-S_+(\mathord\uparrow Y)].
\tag{TFT-R13.4}
```

Thus every transcript of length at most $h$ retains $t$ if the two maxima
over all $|X|,|Y|\le h$ obey (TFT-R13.2). Conversely, the controller may
query a maximizing $X$ or $Y$, so either failed inequality produces a
fixed-pivot path that leaves the target hull.

If $x\in J$ is nonmaximal, replacing it by a maximal $x'\in J$ above it can
only enlarge the generated down-set. Hence the first maximum may be
restricted to $\operatorname{Max}(J)$. Dually, replacing a nonminimal cell
of $P\setminus J$ by a minimal cell below it can only enlarge the generated
up-set. This proves (TFT-R13.1)--(TFT-R13.2), and a pivot satisfying them is
a legal response strategy in `TFT-R12.5`, proving (TFT-R13.3).

At the displayed depth, the two maxima equal $S_+(J)$ and
$S_+(P\setminus J)=W_{u,z}-S_+(J)$. Their simultaneous inequalities force
$S_+(J)=t$, and equality plainly suffices. $\square$

**Discussion.** The criterion tests the strongest one-object compression of
an adversary DAG: a single legal ideal supplies every response. Failure does
not refute `TFT-R12` survival; it proves that any surviving strategy at that
depth must change its effective pivot with the query history.

## TFT-R14. Root-Zero Flag As Ambient Quotient Nonexistence

**Status: Proved in the common result context under the additional
subcritical-width hypothesis $W_{u,z}<D$.**

Put

```math
\mathscr X_{u,z}^{\mathrm{amb}}
:=
\left\{
x\in\mathbb Z_{>0}:
3^u-2^u\le xD\le\rho_{\mathrm{mech}},
\quad x\equiv3\pmod4
\right\}.
\tag{TFT-R14.1}
```

Then

```math
\boxed{
0\in\mathcal H_{\mathrm{root}}(u,z)
\iff
t_D(0)>W_{u,z}
\iff
\mathscr X_{u,z}^{\mathrm{amb}}=\varnothing.}
\tag{TFT-R14.2}
```

Moreover,

```math
\boxed{|\mathscr X_{u,z}^{\mathrm{amb}}|\le1.}
\tag{TFT-R14.3}
```

**Proof.** For $x\equiv3\pmod4$, put

```math
t_x:=\frac{\rho_{\mathrm{mech}}-xD}{4}.
```

The congruence $x\equiv3\pmod4$ makes $t_x$ integral, and
$t_x\equiv4^{-1}\rho_{\mathrm{mech}}=t_D(0)\pmod D$. The two endpoint
inequalities in (TFT-R14.1) are equivalent, by `TFT-R6.2`, to
$0\le t_x\le W_{u,z}$. Since $W_{u,z}<D$, such a representative exists
exactly when $t_D(0)\le W_{u,z}$. Apply `TFT-R6.4` to prove
(TFT-R14.2). The interval of possible $x$ has length
$4W_{u,z}/D<4$, so it contains at most one member of a fixed class modulo
$4$, proving (TFT-R14.3). $\square$

**Discussion.** The root-zero flag is exactly an Archimedean rounding test
for existence of an ambient quotient rung. It does not test whether the
candidate is an actual cycle state or whether its complementary mass is
attained by a legal upper filter.

## TFT-R15. Threshold-Decision Normal Form And Phase-Gap Quotient

**Status: Proved in the common result context under $W_{u,z}<D$ for every
root-allowed missing phase.**

Put

```math
\mathscr M:=S_+(J(P))
```

and fix

```math
t\in[0,W_{u,z}]\cap\mathbb Z\setminus\mathscr M,
\qquad
a_t:=1+\kappa_Dt\pmod D.
\tag{TFT-R15.1}
```

Define the monotone threshold coloring

```math
\chi_t:J(P)\longrightarrow\{0,1\},
\qquad
\chi_t(I):=\mathbf1_{\{S_+(I)>t\}}.
\tag{TFT-R15.2}
```

For every legal interval $[A,B]\subseteq J(P)$,

```math
\boxed{
\operatorname{MassMiss}_{(A,B)}(a_t)=1
\iff
\chi_t\big|_{[A,B]}\text{ is constant}.}
\tag{TFT-R15.3}
```

Hence, if $d_t$ is the deterministic cell-membership decision-tree depth of
$\chi_t$ on $J(P)$, then

```math
\boxed{
d_t=\min\{h:a_t\in\mathcal C_1^{(h)}(\varnothing,P)\}.}
\tag{TFT-R15.4}
```

For $q\ge2$, `TFT-R9` is exactly the same decision problem with the
additional requirement that every monochromatic leaf contain at least $q$
legal ideals.

For two missing phases $t,t'\in[0,W_{u,z}]$, define

```math
t\sim_{\mathscr M}t'
\iff
\{m\in\mathscr M:m<t\}
=\{m\in\mathscr M:m<t'\}.
\tag{TFT-R15.5}
```

Then

```math
\boxed{
t\sim_{\mathscr M}t'
\iff
\operatorname{MassMiss}_{(A,B)}(a_t)
=\operatorname{MassMiss}_{(A,B)}(a_{t'})
\quad\text{for every }A,B\in J(P),\ A\subseteq B.}
\tag{TFT-R15.6}
```

In this case the complete tree sets, values, and target families agree at
every state, retained floor, and depth:

```math
\boxed{
V_{a_t}(A,B)=V_{a_{t'}}(A,B),
\qquad
a_t\in\mathcal C_q^{(h)}(A,B)
\iff
a_{t'}\in\mathcal C_q^{(h)}(A,B).}
\tag{TFT-R15.7}
```

Thus the exact all-depth classes of root-allowed missing targets in the
mass-interval game are the integer gaps between consecutive attained masses,
not individual phases.

**Proof.** Since $0\le S_+(A)\le S_+(B)\le W_{u,z}<D$, the only possible
representative of $t+D\mathbb Z$ in the state hull is $t$. Positivity and
the missing-phase hypothesis give

```math
t\notin[S_+(A),S_+(B)]
\iff
S_+(B)<t\text{ or }S_+(A)>t,
```

which is exactly constancy of the monotone coloring on $[A,B]$. This proves
(TFT-R15.3); `TFT-R9` then proves (TFT-R15.4) and its $q\ge2$ form.

If (TFT-R15.5) holds, $\chi_t=\chi_{t'}$, so (TFT-R15.3), the recurrences
`TFT-R4` and `TFT-R9`, and induction on depth prove (TFT-R15.6)--
(TFT-R15.7). Conversely, if the lower mass sets differ, assume after
interchanging the phases that $t<m<t'$ for some $m=S_+(J)\in\mathscr M$.
The state $[\varnothing,J]$ contains $t$ in its mass hull and misses $t'$,
so (TFT-R15.6) fails. $\square$

**Discussion.** The mass-interval game with adaptive cell-membership queries
sees the Dedekind cut of the target in the attained mass spectrum. It cannot
distinguish zero from any other root-allowed missing phase in the same mass
gap, even with unbounded depth or reconstruction. It may still exclude that
entire gap.

## TFT-R16. Local-Cover, Partition, And Laminar-Tree Hierarchy

**Status: Proved in the `TFT-R15` context for every retained floor
$q\ge1$.**

**Bound Result.**

The minimum number of cell observations realizing an interval $[A,B]$ is

```math
\lambda(A,B)
:=|\operatorname{Max}(A)|
+|\operatorname{Min}(P\setminus B)|.
\tag{TFT-R16.1}
```

Let

```math
\mathscr K_{t,q}
:=\left\{
[A,B]:
t\notin[S_+(A),S_+(B)],\quad |[A,B]|\ge q
\right\}.
\tag{TFT-R16.2}
```

For $J\in J(P)$, put

```math
c_{t,q}(J)
:=\min_{\substack{[A,B]\in\mathscr K_{t,q}\\J\in[A,B]}}
\lambda(A,B),
\tag{TFT-R16.3}
```

with minimum $+\infty$ when no such interval exists. Define
$\mathfrak C_{t,q}$ as the maximum of (TFT-R16.3),
$\mathfrak P_{t,q}$ as the least maximum $\lambda$ in a disjoint
$\mathscr K_{t,q}$-interval partition of $J(P)$, and
$\mathfrak D_{t,q}$ as the least depth of a cell-query tree whose leaves
belong to $\mathscr K_{t,q}$. Then

```math
\boxed{
\mathfrak C_{t,q}
\le\mathfrak P_{t,q}
\le\mathfrak D_{t,q},}
\tag{TFT-R16.4}
```

where any of the three quantities may be infinite. The first inequality is
the local-cover-to-partition gate; the second is the
partition-to-laminar-tree gate.

At $q=1$, write $c_t(J):=c_{t,1}(J)$. Its exact point-certificate formula is

```math
\boxed{
c_t(J)=
\begin{cases}
\displaystyle
\min_{\substack{X\subseteq\operatorname{Max}(J)\\
S_+(\mathord\downarrow X)>t}}|X|,
&S_+(J)>t,\\[4mm]
\displaystyle
\min_{\substack{Y\subseteq\operatorname{Min}(P\setminus J)\\
S_+(\mathord\uparrow Y)>W_{u,z}-t}}|Y|,
&S_+(J)<t.
\end{cases}}
\tag{TFT-R16.5}
```

The fixed-pivot adversary associated with $J$ survives every transcript of
depth at most $h$ exactly when

```math
\boxed{c_t(J)>h.}
\tag{TFT-R16.6}
```

Let $\mathscr L_t^{\max}$ be the inclusion-maximal ideals below $t$ and
$\mathscr H_t^{\min}$ the inclusion-minimal ideals above $t$. For $z\ge2$,

```math
\boxed{
\mathfrak C_{t,1}
=\max\left\{
\max_{L\in\mathscr L_t^{\max}}
|\operatorname{Min}(P\setminus L)|,
\max_{H\in\mathscr H_t^{\min}}
|\operatorname{Max}(H)|
\right\}
\le\operatorname{width}(P)=z-1.}
\tag{TFT-R16.7}
```

Thus every fixed pivot for a missing phase fails by depth $z-1$; adaptive
survival after that depth is a genuinely moving-pivot phenomenon.

Assume $z\ge2$. Let $F_{u,z}$ be the unique maximal gap and put

```math
m_{\min}:=\min_{1\le g<z}s_+(g).
```

At the proper floor $q=2$, the local-cover gate has the scalar form

```math
\boxed{
\mathfrak C_{t,2}<\infty
\iff
m_{\min}<t<W_{u,z}-s_+(F_{u,z}).}
\tag{TFT-R16.8}
```

**Proof.** An interval lower endpoint is generated minimally by its maximal
cells; its excluded upper filter is generated minimally by its minimal
cells. This proves (TFT-R16.1). A partition covers every point by one local
certificate, while the leaves of a decision tree form such a partition and
have $\lambda$ no larger than their path lengths, proving (TFT-R16.4).

If $J$ lies above the cut, a negative observation cannot make its state
monochromatic; positive observations do so exactly when their down-closure
mass exceeds $t$. The dual statement holds below the cut. Replacing a
positive query by a maximal cell of $J$ above it, or a negative query by a
minimal complementary cell below it, can only enlarge the corresponding
forced closure. This proves (TFT-R16.5), and comparison with `TFT-R13.2`
proves (TFT-R16.6).

Every ideal above the cut contains a minimal-high ideal, and every ideal
below it is contained in a maximal-low ideal. At a minimal-high ideal every
maximal cell is necessary in a positive certificate; dually, every minimal
complementary cell is necessary at a maximal-low ideal. This proves the
equality in (TFT-R16.7). In the reverse-product Frobenius coordinates an
antichain has at most one cell at each of the $z-1$ possible first
coordinates, while $\{1,\ldots,z-1\}=\operatorname{Min}(P)$ is an
antichain of that size. Hence $\operatorname{width}(P)=z-1$.

For $q=2$, `TFT-R5` makes finiteness of $\mathfrak C_{t,2}$ equivalent to
rejecting-edge coverage of every ideal. Every nonempty ideal below the cut
has a rejecting downward edge, and every nonfull ideal above it has a
rejecting upward edge. The empty ideal is covered exactly when some minimal
singleton mass is below $t$. The full ideal is covered exactly when its
unique lower cover, of mass $W_{u,z}-s_+(F_{u,z})$, remains above $t$.
This proves (TFT-R16.8). $\square$

**Discussion.** Full incident-edge coverage settles only
$\mathfrak C_{t,2}<\infty$. It does not construct a disjoint interval
partition, and a partition need not be compatible with a hierarchical query
tree. These are two independent global obstructions, not implementation
details of the recurrence.

## TFT-R17. Relevant Boolean-Face Evasiveness

**Status: Proved in the `TFT-R15` context; the separation example is an
abstract positive injective weighted antichain.**

**Bound Result.**

Suppose $L,L\cup H\in J(P)$, $H\cap L=\varnothing$, and $H$ is an
antichain. Then $H=(L\cup H)\setminus L$, the interval $[L,L\cup H]$ is
Boolean, and

```math
\chi_t(L\cup X)
=\mathbf1_{\{S_+(L)+S_+(X)>t\}}
\qquad(X\subseteq H).
\tag{TFT-R17.1}
```

A cell $g\in H$ is relevant on this face when some
$X\subseteq H\setminus\{g\}$ satisfies

```math
S_+(L)+S_+(X)<t
<S_+(L)+S_+(X)+s_+(g).
\tag{TFT-R17.2}
```

Let $e_t(L,H)$ be the number of relevant cells and put

```math
\beta_t:=\max_{[L,L\cup H]}e_t(L,H),
\tag{TFT-R17.3}
```

where the maximum runs over Boolean ideal intervals. Then

```math
\boxed{
\text{the restricted decision depth on }[L,L\cup H]
=e_t(L,H),
\qquad
d_t\ge\beta_t.}
\tag{TFT-R17.4}
```

In particular, one pivotal witness (TFT-R17.2) for a minimum-mass cell of
$H$ makes every cell relevant and proves $d_t\ge|H|$.

The fixed-pivot bound can be strict even with positive weights and injective
subset sums. On a four-cell antichain with weights

```math
(10,4,5,7),\qquad t=13,
\tag{TFT-R17.5}
```

all $16$ masses are distinct and

```math
\boxed{
\mathfrak C_{t,1}=3<d_t=4.}
\tag{TFT-R17.6}
```

Moreover, the cube has a partition into monochromatic edges, each realizable
with three queries, but no query tree all of whose leaves are nonsingleton:

```math
\boxed{
\mathfrak P_{t,2}=3,
\qquad
\mathfrak D_{t,2}=+\infty.}
\tag{TFT-R17.7}
```

**Proof.** On a positive weighted Boolean cube, if $s_+(g)\ge s_+(h)$ and
$h$ is relevant, then $g$ is relevant. Indeed, a pivotal low set for $h$
either omits $g$ and directly witnesses $g$, or contains $g$; replacing
$g$ by $h$ then gives a low set that becomes high when $g$ is restored.
Relevant variables therefore form a heaviest-weight prefix.

Induct on the number of relevant variables. After any first query, the
relevant sets in the two restrictions are prefixes in the same weight
ordering. Their union contains every remaining globally relevant variable,
so one restriction retains all of them. The adversary chooses that branch
and induction forces every relevant query. Irrelevant variables may be
discarded, proving (TFT-R17.4).

For (TFT-R17.5), the three smaller weights have subset masses
$\{0,4,5,7,9,11,12,16\}$, disjoint from their translate by $10$; hence all
subset masses are distinct. With the weight-$10$ cell absent, only the set
of all three smaller cells is high; with it present, every nonempty smaller
set is high. All four coordinates are relevant, so (TFT-R17.4) gives depth
four, while direct certificates give maximum size three.

The two vertical edges at smaller-coordinate strings $000$ and $111$ are
monochromatic. The remaining six vertices in each three-cube layer form a
six-cycle and admit a perfect matching, giving the edge partition in
(TFT-R17.7); the reverse inequality follows from
$\mathfrak C_{t,2}\ge\mathfrak C_{t,1}=3$. A nonsingleton leaf in a
four-cube leaves some coordinate
unqueried, so such a tree would compute the coloring in depth at most three,
contradicting (TFT-R17.4). $\square$

**Discussion.** A relevant Boolean face is a state-DAG-free adaptive lower
bound. It proves $q=1$ query depth, not retained population $q\ge2$ in the
ambient lattice. The example proves that local certificates and even a
proper exact partition do not settle laminarizability.

## TFT-R18. Frobenius-Staircase Reconstruction Bound

**Status: Proved in the common result context for $u,z>1$; the depth
notation is that of `TFT-R15` for root-allowed missing phases.**

**Bound Result.** Every legal ideal can be reconstructed by one
target-independent adaptive cell-query tree of depth at most

```math
\boxed{(u-1)+(z-1)-1=n-3.}
\tag{TFT-R18.1}
```

Consequently,

```math
\boxed{
a\notin E_D(J(P))
\Longrightarrow
a\in\mathcal C_1^{(n-3)}(\varnothing,P),
\qquad
d_t\le n-3.}
\tag{TFT-R18.2}
```

**Proof.** In the reverse-product Frobenius coordinates, $P$ is a Ferrers
downshape of the rectangle
$R=[z-1]\times[u-1]$, and every legal ideal is an ordinary-coordinate upper
set in that shape. Extend $I\in J(P)$ to

```math
\widehat I:=I\cup(R\setminus P).
```

Then $\widehat I$ is an upper set of $R$, and membership at every cell of
$R\setminus P$ is predetermined positive. Run the standard rectangular
staircase policy: querying the current boundary cell advances one coordinate
after either reply, so at most $(z-1)+(u-1)-1=n-3$ cells are queried. Contract
every predetermined query in $R\setminus P$. The resulting target-independent
adaptive policy queries only cells of $P$, reconstructs $I$, and has no
greater depth. This proves (TFT-R18.1). Apply `TFT-R3.1` to a missing target
to obtain (TFT-R18.2). $\square$

**Discussion.** The exponential memoized state count of an exact game
solver is not a query-depth lower bound. The depth is at most linear in the
row length, although a proper $q\ge2$ tree may not exist at any depth.

## TFT-R19. Bottom-Singleton Spectrum And Exact Gap Closure

**Status: Proved for every positive coprime row with $z\ge2$ in the general
statement, and exactly on the displayed row in the closure statement.**

**Bound Result.**

Retain the notation $\mathscr M:=S_+(J(P))$; its definition does not require
$W_{u,z}<D$. Order the bottom-cell masses

```math
\{s_+(g):1\le g<z\}
```

and put $m_{\min}$ for their minimum. Then

```math
\boxed{
\mathscr M\cap
\left[0,\frac53m_{\min}\right)
=\{0\}
\cup
\left\{
s_+(g):1\le g<z,\quad
s_+(g)<\frac53m_{\min}
\right\}.}
\tag{TFT-R19.1}
```

Thus every integer strictly between consecutive displayed singleton masses
below $5m_{\min}/3$ is absent from the ordinary ideal-mass spectrum. When
$W_{u,z}<D$, each such integer in $[0,W_{u,z}]$ is also an excluded endpoint
phase.

On $(n,u,z)=(22,13,9)$,

```math
D=2{,}599{,}981,
\qquad
W_{13,9}=1{,}649{,}727<D,
\qquad
\kappa_D=954{,}367,
\tag{TFT-R19.2}
```

and

```math
954{,}367\cdot96{,}274\equiv-1\pmod{2{,}599{,}981},
\qquad
t_D(0)=96{,}274.
\tag{TFT-R19.3}
```

The labeled bottom-cell masses and their increasing rearrangement are

```math
\begin{aligned}
(s_+(1),\ldots,s_+(8))
&=(78{,}732,93{,}312,110{,}592,131{,}072,\\
&\qquad 59{,}049,69{,}984,82{,}944,98{,}304),\\
\operatorname{sort}\{s_+(1),\ldots,s_+(8)\}
&=(59{,}049,69{,}984,78{,}732,82{,}944,\\
&\qquad 93{,}312,98{,}304,110{,}592,131{,}072).
\end{aligned}
\tag{TFT-R19.4}
```

Since $5\cdot59{,}049/3=98{,}415$, (TFT-R19.1) gives

```math
\boxed{
[93{,}313,98{,}303]\cap\mathscr M=\varnothing,
\qquad
E_D^{-1}(0)=\varnothing.}
\tag{TFT-R19.5}
```

For every phase $t$ in that interval, the ideals below the threshold are
exactly

```math
\boxed{
\mathscr L_t
=\{\varnothing,\{1\},\{2\},\{5\},\{6\},\{7\}\}.}
\tag{TFT-R19.6}
```

The complete adaptive and reconstruction dispositions are

```math
\boxed{
\mathfrak C_{t,1}=8<d_t=9,
\qquad
a_t\in
\mathcal C_1^{(9)}(\varnothing,P)
\setminus\mathcal C_1^{(8)}(\varnothing,P),
\qquad
V_{a_t}(\varnothing,P)=1.}
\tag{TFT-R19.7}
```

At the proper floor,

```math
\boxed{
\mathfrak C_{t,2}<\infty,
\qquad
\mathfrak P_{t,2}=\mathfrak D_{t,2}=\infty.}
\tag{TFT-R19.8}
```

Thus the $4{,}991$ phases in (TFT-R19.5), including zero's phase, form one
all-depth alias class: each is absent, its least ordinary mass-miss decision
depth is nine, every fixed pivot fails at depth eight, and every complete
rejecting tree has a reconstructive leaf.

**Proof.** Every nonempty ideal contains a bottom cell because
$\operatorname{Min}(P)=\{1,\ldots,z-1\}$. If an ideal contains two bottom
cells, its mass is at least $2m_{\min}>5m_{\min}/3$. Otherwise, write any
second cell $g\ge z$ uniquely as $g=r+kz$ with $1\le r<z$ and $k\ge1$.
If some $r+jz$, $0\le j\le k$, belonged to $\Gamma_{u,z}$, then so would
$g$; hence every term is a gap. Successive differences equal
$z\in\Gamma_{u,z}$, so ideal closure contains the chain

```math
r,\ r+z,\ldots,g,
\qquad 1\le r<z,
```

contained in the ideal. Formula `EIS-R6.1` gives
$s_+(r+z)=2s_+(r)/3$, so the first two chain cells already have mass at
least $5m_{\min}/3$. This proves (TFT-R19.1).

Equations (TFT-R19.2)--(TFT-R19.4) follow directly from `TFT-R6.2`,
`EIS-R6.1`--`EIS-R6.2`, and the eight coordinates in `OAC-R19.8`.
Equations (TFT-R19.1)--(TFT-R19.4), together with (TFT-C.4) and
$W_{13,9}<D$, then prove (TFT-R19.5)--(TFT-R19.6).

For example,
$10-1=11-2=9\in\Gamma_{13,9}$. If $x=1+9k\in P$ with $k\ge2$, then
$x-6=13+9(k-2)\in\Gamma_{13,9}$; for $x=2+9k$ the analogous identity is
$x-7=13+9(k-2)$. For $g\in\{5,6,7\}$ and $k\ge1$, the respective
differences from bottom cells $1,2,3$ to $g+9k$ equal
$13+9(k-1)$. These identities and the other residue classes give

```math
\begin{aligned}
\operatorname{Min}(P\setminus\{1\})
&=\{2,3,4,5,6,7,8,10\},\\
\operatorname{Min}(P\setminus\{2\})
&=\{1,3,4,5,6,7,8,11\},\\
\operatorname{Min}(P\setminus\{g\})
&=\{1,\ldots,8\}\setminus\{g\}
\qquad(g\in\{5,6,7\}).
\end{aligned}
\tag{TFT-R19.9}
```

The singleton ideals $\{1\}$ and $\{2\}$ are maximal below every cut in
(TFT-R19.5), so `TFT-R16.5` gives
$c_t(\{1\})=c_t(\{2\})=8$. Equation (TFT-R16.7) gives
$\mathfrak C_{t,1}=8$.

For an upper bound on $d_t$, query the eight bottom cells. A positive reply
at $3,4,$ or $8$, or two positive replies among $1,2,5,6,7$, certifies the
high side. No positive reply gives the empty ideal. A unique positive reply
at $5,6,$ or $7$ gives that singleton ideal. A unique positive reply at
$1$ or $2$ requires only the additional query at $10$ or $11$,
respectively. Equation (TFT-R19.9) proves that a negative reply leaves the
singleton, while a positive reply gives the high side. Hence $d_t\le9$.

For the reverse inequality, answer every query outside $\{1,2\}$
negatively until one of $1,2$ is first queried; the empty ideal and
$\{1,2\}$ keep opposite colors until that event. Answer that first query
positively and all later queries according to its singleton ideal. Any
monochromatic leaf on this path must then query negatively all eight minimal
complementary cells in the corresponding set (TFT-R19.9), by the minimal
transcript formula (TFT-R16.1), equivalently the low certificate formula
(TFT-R16.5). Together with the positive query this forces depth nine. Thus
$d_t=9$.

Finally, every nonsingleton interval contained in the six-element low set
(TFT-R19.6) and containing a low singleton is the edge
$[\varnothing,\{g\}]$. Two such edges intersect at $\varnothing$, so no
disjoint partition by nonsingleton monochromatic intervals can cover the
five low singletons. Equations (TFT-R16.4) and `TFT-R4.3` give
$\mathfrak P_{t,2}=\mathfrak D_{t,2}=+\infty$ and
$V_{a_t}(\varnothing,P)=1$. Here
$s_+(F_{13,9})=2^{10}=1{,}024$ and
$W_{13,9}-s_+(F_{13,9})=1{,}648{,}703$, so throughout the displayed gap

```math
59{,}049=m_{\min}<t<1{,}648{,}703.
```

Equation (TFT-R16.8) therefore gives
$\mathfrak C_{t,2}<\infty$, proving (TFT-R19.8). The all-depth alias
statement follows from `TFT-R15.5`--`TFT-R15.7`. $\square$

**Discussion.** This is an exact zero-fiber and $4{,}991$-target phase-family
exclusion on one algebraic calibration row. On that gap it also sharply
separates local certificates, disjoint proper mass-miss interval partitions,
and proper mass-interval cell-query trees. It does not constrain other
observations or cycle-conditioned policies. The row is independently outside
the surviving cycle domain by `AOP-R1`, and the proof cannot by itself reach
zero phases lying above $5m_{\min}/3$.

## TFT-R20. Low-Star Competing-Pivot Theorem

**Status: Proved in the `TFT-R15` context under the displayed low-sublevel
hypothesis.**

**Bound Result.** Assume $W_{u,z}<D$ and fix
$t\in[0,W_{u,z}]\cap\mathbb Z\setminus\mathscr M$ as in (TFT-R15.1). Put

```math
P_{\min}:=\operatorname{Min}(P),
\qquad k:=|P_{\min}|\ge2,
```

and suppose the ideals below the missing threshold $t$ are exactly

```math
\mathscr L_t
:=\{I\in J(P):S_+(I)<t\}
=\{\varnothing\}
\cup\{\{g\}:g\in\operatorname{LowAtom}_t\},
\qquad
\operatorname{LowAtom}_t\subseteq P_{\min},
\quad |\operatorname{LowAtom}_t|\ge2.
\tag{TFT-R20.1}
```

For $g\in\operatorname{LowAtom}_t$, define

```math
\begin{aligned}
\operatorname{Priv}(g)
&:=\operatorname{Min}(P\setminus\{g\})
\setminus(P_{\min}\setminus\{g\}),\\
\operatorname{priv}(g)
&:=|\operatorname{Priv}(g)|
=|\operatorname{Min}(P\setminus\{g\})|-(k-1).
\end{aligned}
\tag{TFT-R20.2}
```

Here $P_{\min}\setminus\{g\}\subseteq
\operatorname{Min}(P\setminus\{g\})$, so the count is nonnegative. Let
$\operatorname{priv}_{(1)}\ge\operatorname{priv}_{(2)}$ be the two largest
private counts among the low atoms. Then

```math
\boxed{
\mathfrak C_{t,1}
=\max\{2,k-1+\operatorname{priv}_{(1)}\},
\qquad
k+\operatorname{priv}_{(2)}
\le d_t
\le k+\operatorname{priv}_{(1)}.}
\tag{TFT-R20.3}
```

If $\operatorname{priv}_{(1)}=\operatorname{priv}_{(2)}$, the decision
depth is exact:

```math
\boxed{d_t=k+\operatorname{priv}_{(1)}.}
\tag{TFT-R20.4}
```

Every complete $q=1$ rejecting tree has at least
$|\operatorname{LowAtom}_t|-1$ singleton leaves, and no proper tree exists:

```math
\boxed{
\min_{\mathcal T\text{ rejecting }a_t}
\#\{\ell\in\operatorname{Leaf}(\mathcal T):|[A_\ell,B_\ell]|=1\}
\ge |\operatorname{LowAtom}_t|-1,
\qquad
\mathfrak P_{t,2}=\mathfrak D_{t,2}=+\infty,
\qquad
V_{a_t}(\varnothing,P)=1.}
\tag{TFT-R20.5}
```

For the canonical two-generator Frobenius gap poset, this sharpens to

```math
\boxed{
\operatorname{priv}(g)\in\{0,1\},
\qquad
d_t
=k+
\mathbf1_{\{
\#\{g\in\operatorname{LowAtom}_t:\operatorname{priv}(g)=1\}
\ge2\}},
\qquad
0\le d_t-\mathfrak C_{t,1}\le1.}
\tag{TFT-R20.6}
```

**Proof.** The maximal-low ideals are the singletons $\{g\}$ with
$g\in\operatorname{LowAtom}_t$, and their complementary minimal-boundary
sizes are $k-1+\operatorname{priv}(g)$. Any pair of low atoms is minimal
high and has two maximal cells. If $H$ is any minimal-high ideal and
$x\in\operatorname{Max}(H)$, then $H\setminus\{x\}$ is a proper ideal below
$H$ and hence has at most one cell by (TFT-R20.1). Thus $H$ cannot have three
maximal cells. Equation (TFT-R16.7) proves the first equality in
(TFT-R20.3).

For the upper depth bound, query all $k$ minimal cells. Zero positive replies
force $\varnothing$; at least two force the high side; and a unique positive
reply at a cell outside $\operatorname{LowAtom}_t$ also forces the high side.
After a unique positive reply at $g\in\operatorname{LowAtom}_t$, the only
unqueried minimal generators of $P\setminus\{g\}$ are the
$\operatorname{priv}(g)$ cells in $\operatorname{Priv}(g)$. Query them all.
A positive reply forces the high side, while all negative replies force
$\{g\}$. Hence $d_t\le k+\operatorname{priv}_{(1)}$.

Choose $g,h\in\operatorname{LowAtom}_t$ with the two largest private counts.
Until one of them is queried, answer every other query negatively; the low
ideal $\varnothing$ and high ideal $\{g,h\}$ remain compatible. Answer the
first query in $\{g,h\}$ positively and continue according to that singleton
ideal. The positive reply forces the lower endpoint to contain this atom, so
a monochromatic low leaf cannot be $[\varnothing,\{g\}]$ or
$[\varnothing,\{h\}]$; it must reconstruct the selected singleton. By
(TFT-R16.1), the path therefore has length at least
$1+(k-1)+\operatorname{priv}_{(2)}$, proving the lower bound and
(TFT-R20.4).

No monochromatic low interval can contain two distinct singleton ideals:
its lower endpoint would be $\varnothing$ and its upper endpoint would
contain their high union. Only one leaf can contain $\varnothing$, and it can
contain at most one low singleton. At least
$|\operatorname{LowAtom}_t|-1$ low singletons must therefore be singleton
leaves. The same argument forbids a disjoint cover by nonsingleton low
intervals, proving
$\mathfrak P_{t,2}=\mathfrak D_{t,2}=+\infty$. Reconstruction supplies a
$q=1$ tree, so $V_{a_t}(\varnothing,P)=1$.

In the Frobenius poset, (TFT-R16.7) gives
$\operatorname{width}(P)=k$. Since
$\operatorname{Min}(P\setminus\{g\})$ is an antichain containing the other
$k-1$ bottom cells, every private count is zero or one. Formula
(TFT-R20.4) settles the cases with either zero or at least two private low
atoms. If exactly one low atom $g$ has a private cell, first query another
low atom $h$. On a positive reply, query the other $k-1$ bottom cells. On a
negative reply, query the remaining $k-2$ bottom cells other than $g,h$.
At least two positive bottom replies, or one outside
$\operatorname{LowAtom}_t$, force the high side. A sole low positive reply
is settled by querying $g$, while no positive reply is settled by querying
the private cell of $g$. Every branch has depth at most $k$, and the lower
bound in (TFT-R20.3) is $k$. This proves (TFT-R20.6). $\square$

**Discussion.** `TFT-R19` has $k=8$, low atoms
$\{1,2,5,6,7\}$, and private counts one at $1,2$ and zero at $5,6,7$.
Hence `TFT-R20` recovers $d_t=9$ and shows that every complete rejecting
tree on its target gap has at least four distinct reconstructive low leaves.
The extra adaptive level is caused by competing maximal-low pivots, not by a
large state graph.

## TFT-R21. Wrapped Cut-Index Game And Two-Sided Certificates

**Status: The wrapped normal form is proved in the common result context for
every endpoint target; the certificate formula and bound assume the target is
missing. No subcritical-width hypothesis is imposed.**

**Bound Result.** Fix

```math
a\in\mathbb Z/D\mathbb Z,
\qquad t:=t_D(a)=[\kappa_D^{-1}(a-1)]_D,
\tag{TFT-R21.1}
```

and define the monotone integer-valued cut index

```math
\operatorname{cut}_{a,D}(I)
:=2\left\lfloor\frac{S_+(I)-t}{D}\right\rfloor
+\mathbf1_{\{S_+(I)\notin t+D\mathbb Z\}}
\qquad(I\in J(P)).
\tag{TFT-R21.2}
```

For every legal interval $[A,B]\subseteq J(P)$,

```math
\boxed{
\operatorname{MassMiss}_{(A,B)}(a)=1
\iff
\operatorname{cut}_{a,D}(A)=\operatorname{cut}_{a,D}(B)
\in2\mathbb Z+1.}
\tag{TFT-R21.3}
```

Thus an unrestricted-width $q=1$ mass-miss tree is exactly a deterministic
cell-query tree whose leaves are odd monochromatic intervals for
(TFT-R21.2). At retained floor $q\ge2$, every such leaf must additionally
contain at least $q$ legal ideals. An even cut index marks an attained target
lift and cannot belong to a rejecting leaf.

Now assume $a\notin E_D(J(P))$. Then every cut index is odd, and the monotone
gap index

```math
\operatorname{gap}_{a,D}(I)
:=\left\lfloor\frac{S_+(I)-t}{D}\right\rfloor
=\frac{\operatorname{cut}_{a,D}(I)-1}{2}
\tag{TFT-R21.4}
```

is constant on a legal interval exactly when that interval rejects $a$.

For a fixed $J\in J(P)$, put

```math
\begin{aligned}
b^-_{a,D}(J)
&:=t+D\operatorname{gap}_{a,D}(J),\\
b^+_{a,D}(J)&:=b^-_{a,D}(J)+D,
\end{aligned}
\qquad
b^-_{a,D}(J)<S_+(J)<b^+_{a,D}(J).
\tag{TFT-R21.5}
```

The least transcript cost of a rejecting interval containing $J$ is

```math
\boxed{
\begin{aligned}
c^{\mathrm{wrap}}_a(J)
={}&
\min_{\substack{X\subseteq\operatorname{Max}(J)\\
S_+(\mathord\downarrow X)>b^-_{a,D}(J)}}|X|\\
&+
\min_{\substack{Y\subseteq\operatorname{Min}(P\setminus J)\\
S_+(\mathord\uparrow Y)>W_{u,z}-b^+_{a,D}(J)}}|Y|.
\end{aligned}}
\tag{TFT-R21.6}
```

Both minima are finite, with the empty set allowed. Consequently,

```math
\boxed{
\max_{J\in J(P)}c^{\mathrm{wrap}}_a(J)
\le2\operatorname{width}(P)=2(z-1).}
\tag{TFT-R21.7}
```

The fixed-pivot adversary associated with $J$ survives every transcript of
depth at most $h$ exactly when

```math
\boxed{c^{\mathrm{wrap}}_a(J)>h.}
\tag{TFT-R21.8}
```

**Proof.** The cut index labels each lift in $t+D\mathbb Z$ by an even
integer and each open strip between consecutive lifts by the intervening odd
integer. It is monotone in $S_+$. Therefore
$[S_+(A),S_+(B)]$ avoids $t+D\mathbb Z$ exactly when its endpoint masses
have one common odd label. This proves (TFT-R21.3) and the decision-tree
statement. Under missingness, (TFT-C.4) removes every even label and gives
(TFT-R21.4).

An interval $[A,B]$ containing $J$ rejects $a$ exactly when

```math
S_+(A)>b^-_{a,D}(J),
\qquad
S_+(B)<b^+_{a,D}(J).
```

Its lower endpoint is generated minimally by positive observations at
$\operatorname{Max}(A)$, and its excluded upper filter by negative
observations at $\operatorname{Min}(P\setminus B)$. As in (TFT-R16.5), each
side may be moved to the corresponding boundary antichain of $J$ without
weakening its inequality. The two choices are independent because
$A\subseteq J\subseteq B$, proving (TFT-R21.6). Taking all maximal cells of
$J$ and all minimal cells of its complement is feasible by (TFT-R21.5).
Each is an antichain of size at most $\operatorname{width}(P)=z-1$, proving
(TFT-R21.7). Comparing the minimum transcript cost with depth gives
(TFT-R21.8), exactly as in (TFT-R16.6). $\square$

**Discussion.** When $W_{u,z}<D$ and $0\le t\le W_{u,z}$, the gap index has
only the two values $-1,0$. One term in (TFT-R21.6) vanishes on each side of
the cut, recovering `TFT-R15`--`TFT-R16`. For $W_{u,z}>D$, the exact game is
instead a multi-cut problem. For a missing target, the two-sided bound
controls every fixed pivot; it does not build a compatible global tree or
prevent moving-pivot survival.

## TFT-R22. Cycle-Facing Subcritical-Width Separation

**Status: The row-width implication is proved in the common result context;
its hypothetical-cycle corollary imports the cycle-facing bottom-support
floor of `OAC-R19.11`.**

**Bound Result.** If

```math
z-1\ge934,
\qquad
\varepsilon_{n,u}
\le\log_2\!\left(1+\frac{934}{36}\right).
\tag{TFT-R22.1}
```

Then

```math
\boxed{W_{u,z}>D.}
\tag{TFT-R22.2}
```

Under the complete cycle-facing imports of `SDP-R18l` and `OAC-R19.11`, every
coprime row supporting a hypothetical positive-cycle profile has
$z-1\ge934$. Hence any
such profile in the closest-row regime $0<\varepsilon_{n,u}<1$ lies on a row
with $W_{u,z}>D$. The binary threshold normal form `TFT-R15` and its low-star
specialization `TFT-R20` therefore cannot directly contain that profile; any
mass-interval exclusion must retain the wrapped cuts and equality states of
`TFT-R21`.

**Proof.** Since $P$ has the $z-1$ bottom cells in (OAC-R19.7), the first
$934$ of them exist. Equation (OAC-R19.10) gives

```math
W_{u,z}
\ge\widetilde{\mathcal E}^{\mathrm S}_{934}(n,u)
>\frac{934}{36}3^u.
```

On the other hand,

```math
D=3^u(2^{\varepsilon_{n,u}}-1)
\le\frac{934}{36}3^u
```

by (TFT-R22.1), proving (TFT-R22.2). The cycle-facing bottom-support floor in
`OAC-R19.11` forces at least $934$ distinct bottom cells and hence
$z-1\ge934$; also $1<\log_2(1+934/36)$. This proves the corollary. $\square$

**Discussion.** This is a paradigm boundary, not a cycle exclusion. Small
$W<D$ rows remain exact discovery and calibration domains, but direct
cycle-facing transport must retain all lifts $t+D\mathbb Z$ and the actual
cycle restrictions. Increasing the binary-game depth cannot cross this
width transition.

## Open Boundary

The results do not give a cycle-facing proper zero cover or an intractability
theorem. `TFT-R19`--`TFT-R20` close the binary low-star game on one complete
calibration row, but `TFT-R22` proves that any closest row supporting the
imported cycle-facing bottom floor has $W_{u,z}>D$. Thus that closure does not
transport to the infinite prime-row cycle window.

`TFT-R21` gives the exact surviving wrapped game. Every missing-target fixed
pivot then fails by depth $2(z-1)$, but no global laminar-tree bound, proper
$q\ge2$ partition theorem, or lower bound for a moving-pivot adversary is
proved. `TFT-R18` supplies the target-independent reconstruction cap $n-3$,
not a runtime or complexity lower bound. Nor is there a theorem correlating
the absolute zero cut with the cycle-restricted legal domain before
reconstruction. `TFT-R15` only rules out zero uniqueness inside one
subcritical attained-mass gap; it gives no analogous wrapped target quotient.
`TFT-R6`
does not prove that zero belongs to the root-excluded family on every prime
row; `TFT-R14` characterizes each flag exactly but gives no uniform row law.
`TFT-R7` does
not prove that zero lies in a one-cell gap, that bounded-depth gap families
exhaust the residual holes, or that a finite-row cell-dominance pattern
persists on prime rows in the Archimedean window.
`TFT-R10` does not bound the generator complexity required to distinguish a
missing upper-filter mass, and it does not prove that zero is special among
them. `TFT-R11`--`TFT-R22` do not give an infinite-row deficit-frontier law,
a wrapped moving-pivot bound, or a proper $q\ge2$ survival theorem in the
cycle-facing domain.

## Source Map

- canonical endpoint and injective positive mass: `EIS-R6`;
- legal ideal model: `SDP-R18.5`--`SDP-R18.9`;
- Frobenius reverse-product coordinates: `SDP-R18e`;
- bottom cells and their exact masses: `OAC-R19.7`--`OAC-R19.9` and
  `EIS-R6.1`;
- cycle-facing bottom-support floor and width transition: `SDP-R18l`,
  `OAC-R19.10`--`OAC-R19.11`, and `TFT-R22`;
- ambient quotient interpretation: [IA 16 open-return audit](../../../archive/intake-through-2026-09-09/IA16-open-return-audit.md),
  `TFT-R6.2`--`TFT-R6.4`, and direct four-adic arithmetic (`TFT-R14`);
- adopted local strategy and reconstruction semantics:
  [`TFT Directions 02`](../directions/tft-directions-02.md).
