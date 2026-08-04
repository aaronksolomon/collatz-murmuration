# Order-Apéry Carry Results

Date: 2026-08-04

Status: active standalone results layer; no complete positive-cycle
exclusion claimed

This file follows the
[`Research Results File Standard`](../../results-file-standard.md), including
its stable-label, status, scope, derivation, and reusable-named-subresult
rules. It distills the common positive full-$D$ order-ideal consequences of
the coprime SDP and noncoprime SDN theorem libraries. Chronology and rejected
overstatements are recorded in the
[`work ledger`](./order-apery-carry-work.md) and
[`proof audit`](./order-apery-unification-proof-audit-2026-08-03.md).

## 1. Setting And Notation

Work on the positive loss-ladder domain

```math
n>u>0,
\qquad
z:=n-u,
\qquad
0<z<u,
\qquad
D:=2^n-3^u>1,
\qquad
d:=\gcd(u,z).
```

Write

```math
(n,u,z)=d(n_0,u_0,z_0),
\qquad
D_{\mathrm{red}}:=2^{n_0}-3^{u_0},
\qquad
D_{\mathrm{cof}}:=\frac{D}{D_{\mathrm{red}}}.
```

The closed full-row Frobenius triangle is

```math
\mathcal T_{u,z}^{\mathrm{cl}}
:=
\left\{
(a,b)\in\mathbb Z_{>0}^2:
a<z,
\ b<u,
\ au+bz\le uz
\right\},
```

with reverse product order

```math
(a,b)\preceq(c,e)
\iff
a\ge c
\quad\text{and}\quad
b\ge e.
```

Give a cell $x=(a,b)$ the full positive weight and normalized weight

```math
\operatorname{wt}_{+}(x):=2^{u+a-b}3^b,
\qquad
\kappa(x):=\frac{\operatorname{wt}_{+}(x)}{24}
=2^{u+a-b-3}3^{b-1}.
```

For a finite cell set $A$, put

```math
W_{+}(A):=\sum_{x\in A}\operatorname{wt}_{+}(x),
\qquad
S_{+}(A):=\sum_{x\in A}\kappa(x)=\frac{W_{+}(A)}{24}.
```

On a noncoprime row these symbols denote the scalar weights of the uniquely
coordinatized sheet gaps; they do not erase the sheet labels from the
underlying semimodule.

For $0\le t\le u$, put

```math
U_t:=\left\lfloor\frac{tz}{u}\right\rfloor,
\qquad
a_t:=U_{t+1}-U_t\quad(0\le t<u),
\qquad
\varepsilon_{n,u}:=n-u\log_2 3.
```

A normalized legal profile has $L_0=L_u=0$, $L_t\ge0$, and
$a_t+L_t-L_{t+1}\ge0$ for $0\le t<u$; $I(L)$ denotes its associated
full-row order ideal. Here **cycle-facing** means that the profile is assumed
to encode a hypothetical nontrivial positive integer cycle. Any use of the
coprime support floor under that label retains the exact `SDP-R18l`
imports—`IA-R8.0c`, the `IA-R9.0` Hercher--Bařina bound, and the displayed
positive-row hypotheses—not merely legality of the profile.

For a nonempty legal ideal $I$, let $\operatorname{Min}(I)$ be its global
minimal, or bottom, cells and define

```math
\kappa_{\min}^{\mathrm{bot}}(I)
:=
\min_{m\in\operatorname{Min}(I)}\kappa(m).
```

This bottom-cell minimum is the quantity used below. It is not an untyped
minimum over arbitrary cells.

## 2. Imported Foundations

The following results are imported only under their exact source
hypotheses.

1. `SDP-R18e` and `SDN-R1a` give the coprime and sheet Frobenius coordinate
   orders.
2. `SDP-R18f`--`SDP-R18g` and `SDN-R3a` give the positive full-$D$ weight,
   the identity $W_{+}(I(L))=6\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)$,
   $24$-divisibility, and the quotient ladder.
3. `SDP-R18j` and `SDN-R7e`--`SDN-R7f` give the typed ground residues and
   zero-atom reformulations.
4. `SDP-R18k` and `SDN-R7f` give the comparable-rung front/rear carry
   corridor; `SDN-R7d` separately gives the exact binary carry at an internal
   sheet seam.
5. `SDP-R18l` gives the cycle-facing coprime support and bottom-gap floor.
   `SDN-R7g` gives the exact noncoprime one-bottom exclusion.
6. `SDN-R7`, `SDN-R7a`, `SDN-R7c`, and `SDN-R3b` give proper-period
   reduction, the new-decoding gate, transverse loss, and pure-seam
   exclusion.

The external chain behind the cycle-facing coprime support floor is recorded
with exact locators in [`sources.md`](./sources.md). All common triangle,
weight, atom, and first-crossing arguments below are project-specific.

## OAC-R1. Common Positive Weighted-Ferrers Model

**Status: Proved from SDP-R18e--SDP-R18g and SDN-R1a/SDN-R3a on every
positive row in the setting above.**

If $d=1$, the inequality $au+bz\le uz$ is automatically strict and
$\mathcal T_{u,z}^{\mathrm{cl}}$ is the coprime Frobenius gap poset. If
$d>1$, the equality points are exactly

```math
(a,b)=\bigl(\ell z_0,(d-\ell)u_0\bigr),
\qquad
1\le\ell<d,
\tag{OAC-R1.1}
```

and form the distinguished sheet-seam antichain. Every strict-interior cell
on either gcd branch obeys the same reverse-product order and the same
weight $\operatorname{wt}_{+}$.

For every removable upper filter $F$ in a legal ideal,

```math
\boxed{
F\text{ is full-}D\text{ neutral}
\iff
D\mid W_{+}(F)
\iff
D\mid S_{+}(F).}
\tag{OAC-R1.2}
```

Moreover,

```math
\boxed{
S_{+}(I(L))
=
\frac14\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u).}
\tag{OAC-R1.3}
```

**Proof.** `SDP-R18e` gives the strict coprime coordinate set and order.
`SDN-R1a` gives the weak sheet coordinate set, the same order, and the
complete equality list (OAC-R1.1). `SDP-R18f` and `SDN-R3a` give the common
weight and the first equivalence in (OAC-R1.2). Every displayed cell has
$u+a-b\ge3$: the only possible value below three would be attained at
$(a,b)=(1,u-1)$ and would force $u\le z$, contrary to the standing strip.
Together with $b\ge1$, this makes every weight divisible by $24$ and makes
$S_{+}$ integral. Since $D$ is coprime to $24$, the second equivalence
follows. The two source mass identities give
$W_{+}(I(L))=6\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)$; divide by
$24$ to obtain (OAC-R1.3). $\square$

**Scope note.** This is a common scalar neutrality model, not an
identification of a full noncoprime row with its reduced coprime row. The
sheet semimodule remains necessary for decoding and period.

## OAC-R2. Full-Row Loss Ladder And Order-Apéry Atoms

**Status: Proved from SDP-R18g/SDP-R18j and SDN-R3a/SDN-R7e--SDN-R7f on
every decoded positive rung.**

Whenever the arithmetic candidate class is nonempty, let $G$ denote the
typed normalized ground mass. Explicitly, for any positive row $(N,U)$ in
the domain, put $Z:=N-U$, $U_t^{(N,U)}:=\lfloor tZ/U\rfloor$, and

```math
\rho_{\mathrm{mech}}(N,U)
:=
\sum_{t=0}^{U-1}2^{t+U_t^{(N,U)}}3^{U-1-t},
```

```math
X_\star(N,U)
:=
\max\left\{
x\in\mathbb Z_{>0}:x\equiv3\pmod4,
\quad
(2^N-3^U)x<\rho_{\mathrm{mech}}(N,U)
\right\},
```

and

```math
G_0(N,U)
:=
\frac{\rho_{\mathrm{mech}}(N,U)-(2^N-3^U)X_\star(N,U)}4.
```

Then

```math
G_0^{\mathrm{red}}:=G_0(n_0,u_0),
\qquad
G_0^{\mathrm{full}}:=D_{\mathrm{cof}}G_0^{\mathrm{red}},
\qquad
G=
\begin{cases}
G_0(n,u),&d=1,\\
G_0^{\mathrm{full}},&d>1.
\end{cases}
```

Then

```math
0<G<D,
\qquad
\boxed{S_{+}(I_j)=G+jD}
\tag{OAC-R2.1}
```

for every decoded rung $j\ge0$, and each rung contains at most one rooted
parity word.

Call a nonzero full-zero legal ideal $A$ an **order-Apéry atom** if it has
no proper nonzero full-zero legal subideal. Equivalently,

```math
\boxed{
\nexists\,F\subsetneq A
\text{ nonempty upper filter with }
S_{+}(F)=rD,
\quad r\in\mathbb Z_{>0}.}
\tag{OAC-R2.2}
```

For a decoded parent $I_j$, a proper legal child ideal $J\subsetneq I_j$ is
full zero
exactly when

```math
S_{+}(I_j\setminus J)=rD,
\qquad
1\le r\le j,
\tag{OAC-R2.3}
```

and then $J$ is the decoded rung $j-r$. Consequently every nonzero
full-zero ideal contains an order-Apéry atom, and

```math
\boxed{
A\text{ is an order-Apéry atom with }S_{+}(A)<D
\iff
A\text{ lies on rung }0.}
\tag{OAC-R2.4}
```

**Proof.** The two source ladders give (OAC-R2.1), with the noncoprime
cofactor content supplied by `SDN-R7e`. Subtracting parent and child masses
and applying OAC-R1 gives (OAC-R2.3), hence (OAC-R2.2). The legal-ideal
lattice is finite, so every nonzero full-zero ideal contains an
inclusion-minimal such ideal. Finally, $0<G<D$ in (OAC-R2.1) makes mass
below $D$ equivalent to rung zero. $\square$

**Terminology boundary.** Order-Apéry atomicity implies primitiveness along
every special nested cap family. The converse is not asserted.

## OAC-R3. Mixed-Radix First/Last Contact

**Status: Proved as an elementary decoder lemma. Its comparable-rung
application is already proved in SDP-R18k and SDN-R7f.**

Let

```math
N(\mathbf e):=\sum_{t=0}^{u-1}2^{e_t}3^{u-1-t},
\qquad
N(\mathbf e'):=\sum_{t=0}^{u-1}2^{e'_t}3^{u-1-t},
```

where both exponent sequences are strictly increasing in
$\mathbb Z_{\ge0}$ and the two codes are distinct. Let $p$ and $q$ be their
first and last differing indices. Then

```math
\boxed{
\nu_2\!\left(N(\mathbf e)-N(\mathbf e')\right)
=\min\{e_p,e'_p\},}
\tag{OAC-R3.1}
```

and

```math
\boxed{
\nu_3\!\left(N(\mathbf e)-N(\mathbf e')\right)
\ge u-q-1.}
\tag{OAC-R3.2}
```

Equality holds in (OAC-R3.2) when $e_q-e'_q$ is odd.

For a legal profile, the normalized loss has the column expansion

```math
S_{+}(I(L))
=
\sum_{t:L_t>0}
2^{e_t(L)-2}(2^{L_t}-1)3^{u-t-1},
\qquad
e_t(L):=t+\left\lfloor\frac{tz}{u}\right\rfloor-L_t,
\tag{OAC-R3.3}
```

and legality makes the corresponding one-position exponents strictly
increasing. Thus OAC-R3.1--OAC-R3.2 recover the all-row comparable-rung
front/rear corridor of `SDP-R18k` and `SDN-R7f`. The exact internal-seam
binary prefix carry of `SDN-R7d` is a separate compatible specialization;
it does not itself prove a ternary rear contact.

**Proof.** All indices before $p$ cancel. At $p$,
$2^{e_p}-2^{e'_p}$ has dyadic order $\min\{e_p,e'_p\}$, while strict
increase puts every later term at larger dyadic order. This proves
(OAC-R3.1). All terms through the last difference $q$ contain
$3^{u-q-1}$, proving (OAC-R3.2). After division by that power, the last term
is $2^{e_q}-2^{e'_q}$ modulo $3$; it is nonzero precisely when
$e_q-e'_q$ is odd. Equation (OAC-R3.3) is OAC-R1.3 with each column's
geometric sum evaluated. $\square$

## OAC-R4. Exact Exposure Dichotomy And All-Row No-Wrap Reduction

**Status: Proved on every finite positive legal ideal for the exposure
identity. The rung conclusion is proved for cycle-facing coprime profiles
and for every decoded noncoprime profile.**

For every nonempty legal ideal $I$,

```math
\boxed{
\max_{\substack{F\subsetneq I\\F\text{ upper filter}}}S_{+}(F)
=
S_{+}(I)-\kappa_{\min}^{\mathrm{bot}}(I).}
\tag{OAC-R4.1}
```

Call $I$ **no-wrap** when the right side is below $D$, and **exposed** when
it is at least $D$. Every no-wrap full-zero ideal is automatically an
order-Apéry atom.

For a legal profile, put

```math
\sigma(L):=|\{t:L_t>0\}|,
\qquad
b_{\min}(I):=|\operatorname{Min}(I)|.
```

On every positive gcd branch,

```math
\boxed{
b_{\min}(I)
=
\left|
\left\{
t:L_t>0,\ L_{t-1}=0\text{ or }a_{t-1}=1
\right\}
\right|,
\qquad
\sigma(L)\le2b_{\min}(I).}
\tag{OAC-R4.2}
```

If $b_{\min}(I)=1$, then $L=e_p$ or $L=e_p+e_{p+1}$; both profiles have
height one. No decoded noncoprime full-zero ideal has this form.

Consequently,

```math
\boxed{
I_j\text{ is cycle-facing, decoded, and no-wrap}
\Longrightarrow
j\in\{0,1\}}
\tag{OAC-R4.3}
```

on every positive gcd branch. On the noncoprime branch, the conclusion does
not require the cycle-scale support import.

**Proof.** If $F\subsetneq I$ is upper, its nonempty complementary ideal
contains a global minimal cell of $I$, so
$S_{+}(F)\le S_{+}(I)-\kappa_{\min}^{\mathrm{bot}}(I)$. If $m$ is a
bottom cell of least weight, $I\setminus\{m\}$ is an upper filter and
attains equality, proving (OAC-R4.1).

The sheet predecessor relation, specialized at height one, says that the
bottom cell at phase $t$ is nonminimal exactly when $L_{t-1}>0$ and
$a_{t-1}=0$. Since $D>0$ gives $z/u>1/2$, the mechanical word has no
consecutive zeros. Every nonbottom occupied phase is therefore the immediate
successor of a distinct bottom phase. This proves (OAC-R4.2), and one bottom
permits only a singleton or one adjacent zero-increment pair.

For $d>1$, the normalized masses of those two shapes are respectively a
$2,3$-monomial and five times a $2,3$-monomial. Every decoded sheet mass is
divisible by $D_{\mathrm{cof}}$, whereas
$\gcd(D_{\mathrm{cof}},6)=1$ and $D_{\mathrm{cof}}>5$. Thus neither shape
is full zero.

Now let $S_{+}(I_j)=G+jD$ be no-wrap. Every bottom weight is greater than
$S_{+}(I_j)-D=G+(j-1)D$. If $j\ge2$ and there are at least two bottoms,
their weights alone sum to more than

```math
2G+2(j-1)D\ge G+jD=S_{+}(I_j),
```

a contradiction. Hence $j\ge2$ would force one bottom. The noncoprime
cofactor argument excludes it exactly. On a coprime cycle-facing row,
`SDP-R18l` gives at least $934$ bottoms and excludes it. This proves
(OAC-R4.3). $\square$

**Noncoprime near-critical corollary.** For a least-period noncoprime
full-zero profile, `SDN-R7c` gives

```math
(j+1)(2^{\varepsilon_{n,u}}-1)>\frac{55}{384}.
```

Combining this with (OAC-R4.3) yields

```math
2^{\varepsilon_{n,u}}-1\le\frac{55}{768}
\Longrightarrow
\text{the profile is exposed}.
\tag{OAC-R4.4}
```

For $d=2$, the sharper `SDN-R7c` constant replaces $55/768$ by $3/32$.

## OAC-R5. First-Crossing Corner Bound

**Status: The mass bound and the below-$2D$ consequence are proved for every
finite positively weighted ideal. The token, divisibility, and integrality
consequences are scoped to the OAC full-row triangle and import SDP-R18e and
SDN-R2.**

Assume $I$ has a proper upper filter of mass at least $D$. Choose such a
filter $F\subsetneq I$ inclusion-minimal and put

```math
\operatorname{corn}(F):=|\operatorname{Min}(F)|.
```

If $r:=\operatorname{corn}(F)\ge2$, then

```math
\boxed{
D\le S_{+}(F)<\frac{r}{r-1}D.}
\tag{OAC-R5.1}
```

Equivalently, either $S_{+}(F)=D$, which is already an exact carry, or

```math
\boxed{
0<S_{+}(F)-D<\frac{D}{r-1}.}
\tag{OAC-R5.2}
```

For every finite positively weighted ideal, each nonprincipal first-crossing
core has $S_{+}(F)<2D$. When $I$ is a legal ideal in the OAC full-row
triangle, every such $r$-corner filter additionally has an exact ordered path
expression with at most $2r-1$ principal-cone tokens. In that OAC setting:

1. if $D\mid S_{+}(F)$, then $S_{+}(F)=D$; and
2. since normalized masses are integral, $r\ge D+1$ forces
   $S_{+}(F)=D$.

**Proof.** If $c\in\operatorname{Min}(F)$, then
$F\setminus\{c\}$ remains an upper filter: an element above a retained
element cannot equal the minimal element $c$. Inclusion minimality therefore
gives

```math
S_{+}(F)-\kappa(c)<D,
```

so $\kappa(c)>S_{+}(F)-D$. Sum this strict inequality over the $r$ minimal
generators and use $\sum_c\kappa(c)\le S_{+}(F)$:

```math
r(S_{+}(F)-D)<S_{+}(F).
```

Rearrangement proves (OAC-R5.1). Splitting the equality case gives
(OAC-R5.2), rather than the erroneous strict lower bound in the received
return. The token count is `SDP-R18e.7` and `SDN-R2.6`. The three
consequences follow from $r/(r-1)\le2$, divisibility, and integrality.
$\square$

**Scope note.** OAC-R5 does not prove that bounded corner rank is uniformly
solvable by resultants or that large corner rank permits a legal corner
exchange. Those are open mechanisms for carry completion.

## OAC-R6. Conditional ER/MCC Positive-Closure Criterion

**Status: Proved conditional. The two displayed master hypotheses are open.**

Assume the following statements on the exact cycle-facing positive full-zero
domain.

**Extremal rigidity (ER).** No decoded no-wrap legal ideal represents a
hypothetical nontrivial positive integer cycle.

**Monotone carry completion (MCC).** Every decoded exposed legal ideal
$I_j$ representing such a cycle is either directly excluded under the same
cycle-facing hypotheses or has a proper upper filter $F$ with

```math
S_{+}(F)=rD,
\qquad
1\le r\le j.
```

Then no nontrivial positive integer cycle exists.

**Proof.** Suppose otherwise and choose a hypothetical cycle minimizing the
lexicographic pair

```math
(\text{least parity period},\ \text{decoded rung}).
```

Its ideal is either no-wrap or exposed by OAC-R4.1. ER excludes the first
case. In the second, MCC either excludes the parent directly or, with
OAC-R2.3, produces a nonzero positive full-zero child on lower rung $j-r$.
If the child's least period equals the parent's, the rung decreases. If its
least period is smaller, its full word is a proper power, and
`SDN-R7.3`--`SDN-R7.4` reduce it to the shorter positive integer-admissible
word with the same rational integer orbit. The shorter word is nontrivial:
the standing strip has $n/u<2$, whereas the trivial positive cycle has ratio
$n/u=2$. Either outcome contradicts the chosen minimal pair. $\square$

The criterion does not assert ER or MCC. In particular, carry-locked parents
still require direct decoder exclusion, carry-open parents require legal
order completion, and the noncoprime no-wrap residue retains the new-decoding
and sheet-symmetry constraints.

## OAC-R7. Exact Bottom-Spectrum Variational Minimizer

**Status: Proved for every finite positive row in the OAC strip
$0<z=n-u<u$.**

For each $k\in\{1,\dots,z-1\}$ define

```math
\tau_k:=\left\lceil\frac{ku}{z}\right\rceil,
\quad
\beta_k:=(k,u-\tau_k),
\quad
\vartheta_k:=\kappa(\beta_k)
=2^{\tau_k+k-3}3^{u-\tau_k-1}.
```

Let

```math
\vartheta_{[1]}<\vartheta_{[2]}<\cdots<\vartheta_{[z-1]}
```

be the increasing order of ambient bottom weights.

For

```math
\widetilde{\mathcal E}_m^{\mathrm S}(n,u):=
\min\left\{S_+(I):I\text{ legal},\ b_{\min}(I)=m\right\},
\quad
1\le m\le z-1,
```

there is an exact formula

```math
\boxed{
\widetilde{\mathcal E}_m^{\mathrm S}(n,u)=
\sum_{i=1}^m\vartheta_{[i]}.
}
\tag{OAC-R7.1}
```

and the minimizer is the height-one profile supported on the `m` smallest bottom
phases.

**Proof.** The bottom boundary of the triangle is obtained by taking, for each
$1\le k<z$, the largest admissible positive second coordinate is
$b=u-\lceil ku/z\rceil$, giving exactly the displayed $\beta_k$.  These are
the ambient minimal cells in reverse product order.  Their weights are
pairwise distinct because the exponents $u-\tau_k-1$ of $3$ are distinct.

Now apply the finite-poset minimum argument.

1. By the canonical definition
   $b_{\min}(I)=|\operatorname{Min}_{\Gamma}(I)|$, an ideal of bottom-gap
   count $m$ contains $m$ ambient minimal cells, so its total mass is at least
   the sum of its lightest $m$ ambient minima.
2. The selected ambient minima themselves form an order ideal and attain the
   lower bound.

Hence the minimum is the stated ordered prefix, with uniqueness from distinct
weights.  This is an unconstrained legal-ideal result; it does not assert the
same bottom set for a decoded cycle-facing profile.

## OAC-R7a. Critical-Slope Bottom Geometry

**Status: Proved on every positive row in the OAC strip.**

Set Frobenius depth

```math
g(x):=uz-au-bz,
\qquad
\Phi_\varepsilon(x):=g(x)+\varepsilon_{n,u}b,
\qquad
\varepsilon_{n,u}=n-u\log_23.
```

Then

```math
\boxed{
\kappa(a,b)=\frac{2^n}{24}
\cdot
2^{-\Phi_\varepsilon(a,b)/u}
}
\tag{OAC-R7a.1}
```

Hence the ambient bottom values form a multiplicative Sturmian walk with step
ratios

```math
\frac{\vartheta_{k+1}}{\vartheta_k}
=
\begin{cases}
4/3,&\tau_{k+1}-\tau_k=1,\\
8/9,&\tau_{k+1}-\tau_k=2.
\end{cases}
\tag{OAC-R7a.2}
```

for $1\le k\le z-2$. Because $D>1$ and $n/u<2$ give $1<u/z<2$,
$\tau_{k+1}-\tau_k\in\{1,2\}$.  This gives a closed geometric
interpretation of the exact variational minimizer.

## 3. Consequences And Exact Remaining Boundary

The proved common spine is

```math
\text{cycle-facing full-zero profile}
\Longrightarrow
\begin{cases}
\text{no-wrap atom on rung }0\text{ or }1,\\
\text{exposed parent with an inclusion-minimal first-crossing core }F.
\end{cases}
```

Writing $r=\operatorname{corn}(F)$, the exposed alternative is exactly
parameterized: $r=1$ is principal, while $r\ge2$ gives

```math
D\le S_{+}(F)<\frac{r}{r-1}D,
\qquad
0\le S_{+}(F)-D<\frac{D}{r-1},
```

and the OAC path uses at most $2r-1$ principal-cone tokens.

On noncoprime rows, `SDN-R7a` additionally proves that a decoded reduced
target lifts only to the repeated reduced word. Thus a least-period survivor
must be a genuinely new cofactor decoding. `SDN-R7c` charges every such
symmetry-breaking profile a uniform transverse loss, while `SDN-R3b`
excludes every nonempty seam-only neutral subset. Mixed seam--interior
cancellation remains open.

The following statements are not proved here:

1. coprime ground and no-wrap rung-one extremal rigidity;
2. noncoprime order-atom rigidity on rungs zero and one;
3. direct exclusion of carry-locked exposed parents;
4. exact carry completion for carry-open parents;
5. a bounded-corner resultant theorem beyond current scoped families; or
6. a large-corner stability or exchange theorem.

The stronger assertion that every decoded noncoprime full-zero profile of
mass below $2D$ is sheet-periodic is only a sufficient conjectural target.
At rung one, mass below $2D$ does not imply no-wrap.

## 4. Source Map And Compact Bibliography

The only external logical imports enter through the cycle-facing coprime
support floor in OAC-R4. Exact editions, links, locators, and verification
dates are recorded in [`sources.md`](./sources.md).

| Key | Compact bibliography | Exact imported role |
|---|---|---|
| [OAC-S1](./sources.md) | Thomas Brox, “Collatz Cycles with Few Descents,” *Acta Arithmetica* 92(2) (2000), 181--188, doi:10.4064/aa-92-2-181-188. | Descent-source bound used through NDC-R10.8. |
| [OAC-S2](./sources.md) | Georges Rhin, “Approximants de Padé et mesures effectives d'irrationalité,” *Séminaire de Théorie des Nombres, Paris 1985--86*, Progress in Mathematics 71 (1987), 155--164, doi:10.1007/978-1-4757-4267-1_11. | Original attribution for the effective determinant estimate specialized by OAC-S3. |
| [OAC-S3](./sources.md) | John Simons and Benne M. M. de Weger, “Theoretical and Computational Bounds for $m$-Cycles of the $3n+1$ Problem,” *Acta Arithmetica* 117(1) (2005), 51--70, doi:10.4064/aa117-1-3. | Lemma 12 specialization yielding the CC-R11 lower bound for $D$. |
| [OAC-S4](./sources.md) | Christian Hercher, “There Are No Collatz $m$-Cycles with $m\le91$,” *Journal of Integer Sequences* 26 (2023), Article 23.3.5. | Corollary 29 odd-member lower bound used through IA-R9.0. |
| [OAC-S5](./sources.md) | David Bařina, “Improved Verification Limit for the Convergence of the Collatz Conjecture,” *Journal of Supercomputing* 81 (2025), Article 810, doi:10.1007/s11227-025-07337-0. | Table 10 verification below $2^{71}$ used with OAC-S4. |

The repository-result dependency map is:

| Result | Repository proof sources |
|---|---|
| OAC-R1 | SDP-R18e--SDP-R18g; SDN-R1a, SDN-R3a |
| OAC-R2 | SDP-R18g, SDP-R18j; SDN-R3a, SDN-R7e--SDN-R7f |
| OAC-R3 | Direct proof here; all-row rung applications SDP-R18k and SDN-R7f; separate seam identity SDN-R7d |
| OAC-R4 | Direct synthesis here; SDP-R18l and SDN-R7g; near-critical corollary SDN-R7c |
| OAC-R5 | Direct proof here; path imports SDP-R18e and SDN-R2 |
| OAC-R6 | Direct conditional reduction here; proper-period import SDN-R7 |
| OAC-R7 | Direct combinatorial proof on the full-row ambient poset and its ambient minima |
| OAC-R7a | Direct algebraic rewrite from $\kappa(a,b)$ and mechanical-depth calculus |

The cycle-facing coprime clause of OAC-R4 transitively uses Brox's descent
bound, the Rhin/Simons--de Weger determinant estimate, Hercher's odd-member
bound, and Bařina's verified basin. Complete bibliographic data, exact
locators, lawful full-text records, and the local translation are in
[`sources.md`](./sources.md). No external source is used for OAC-R1--OAC-R3
or OAC-R5.
