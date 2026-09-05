# Target-Fiber Testing Results

Date: 2026-09-03

Status: active standalone theorem layer for decision-independent canonical
target certificates; no zero-fiber or positive-cycle exclusion claimed

This file follows the
[`Research Results File Standard`](../../results-file-standard.md), including
its stable-label, status, scope, derivation, and reusable-named-subresult
rules. Chronology and program interpretation remain in the
[`work ledger`](./target-fiber-testing-work.md).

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

## Open Boundary

The results do not prove that zero has a proper mass-interval cover, that it
lacks one, or that its optimal cover differs from a nonzero missing target.
They do not bound decision-tree size or depth uniformly in $(u,z)$ and do not
import finite target-atlas behavior into an infinite-row claim. `TFT-R6`
does not prove that zero belongs to the root-excluded family on every prime
row or characterize the rows on which that membership holds. `TFT-R7` does
not prove that zero lies in a one-cell gap, that bounded-depth gap families
exhaust the residual holes, or that a finite-row cell-dominance pattern
persists on prime rows in the Archimedean window.
`TFT-R10` does not bound the depth, rank, or generator complexity required
to distinguish a missing upper-filter mass, and it does not prove that zero
is special among them. `TFT-R11`--`TFT-R13` do not bound the deficit
frontier or adaptive adversarial survival depth as functions of the row
parameters.

## Source Map

- canonical endpoint and injective positive mass: `EIS-R6`;
- legal ideal model: `SDP-R18.5`--`SDP-R18.9`;
- adopted local strategy and reconstruction semantics:
  [`TFT Directions 02`](./directions/tft-directions-02.md).
