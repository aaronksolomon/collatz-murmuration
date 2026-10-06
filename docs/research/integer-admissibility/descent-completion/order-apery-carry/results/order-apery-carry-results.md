# Order-Apéry Carry Results

Date: 2026-08-04; maintained through 2026-10-01

Status: active standalone results layer; no complete positive-cycle
exclusion claimed

This file follows the
[`Research Results File Standard`](../../../../results-file-standard.md), including
its stable-label, status, scope, derivation, and reusable-named-subresult
rules. It distills the common positive full-$D$ order-ideal consequences of
the coprime SDP and noncoprime SDN theorem libraries. Chronology and rejected
overstatements are recorded in the
[`work ledger`](../work/order-apery-carry-work.md) and
the proof audits, most recently the
[`coprime-boundary audit`](../archive/audits/OAC-coprime-boundary-audit.md), and the
[`IA 16 open-return audit`](../../../archive/intake-through-2026-09-09/IA16-open-return-audit.md).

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
s_{+}(x):=\frac{\operatorname{wt}_{+}(x)}{24}
=2^{u+a-b-3}3^{b-1}.
```

For a finite cell set $A$, put

```math
W_{+}(A):=\sum_{x\in A}\operatorname{wt}_{+}(x),
\qquad
S_{+}(A):=\sum_{x\in A}s_{+}(x)=\frac{W_{+}(A)}{24}.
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
s_{+,\min}^{\mathrm{bot}}(I)
:=
\min_{m\in\operatorname{Min}(I)}s_{+}(m).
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
with exact locators in [`sources.md`](../references/sources.md). All common triangle,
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
S_{+}(I)-s_{+,\min}^{\mathrm{bot}}(I).}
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
$S_{+}(F)\le S_{+}(I)-s_{+,\min}^{\mathrm{bot}}(I)$. If $m$ is a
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
S_{+}(F)-s_{+}(c)<D,
```

so $s_{+}(c)>S_{+}(F)-D$. Sum this strict inequality over the $r$ minimal
generators and use $\sum_cs_{+}(c)\le S_{+}(F)$:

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
\vartheta_k:=s_{+}(\beta_k)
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
s_{+}(a,b)=\frac{2^n}{24}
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

## OAC-R7b. Exact Second Bottom-Stratum Value

**Status: Proved for every finite positive row in the OAC strip.**

Retain the notation of `OAC-R7`.  Let $K_m$ be the indices of the $m$
smallest weights, put $T_m:=\{\tau_k:k\in K_m\}$, and let
$L^{(m)}$ be the unique height-one minimizer supported on $T_m$.  Define

```math
\widetilde{\mathcal E}^{\mathrm S,(2)}_m(n,u)
:=
\min\left\{
S_+(I):b_{\min}(I)=m, I\ne I(L^{(m)})
\right\},
```

when that set is nonempty.  Write an unavailable candidate as $+\infty$.
The three one-step costs are

```math
\delta_m^{\mathrm{swap}}
:=
\begin{cases}
\vartheta_{[m+1]}-\vartheta_{[m]},&m<z-1,\\
+\infty,&m=z-1,
\end{cases}
```

```math
\delta_m^{\rightarrow}
:=
\min\left\{
\frac23\vartheta_k:k\in K_m, a_{\tau_k}=0
\right\},
\qquad
\delta_m^{\uparrow}
:=
\min\left\{
\frac12\vartheta_k:k\in K_m, \tau_k-1\in T_m
\right\}.
```

If at least one candidate is finite, then

```math
\boxed{
\widetilde{\mathcal E}^{\mathrm S,(2)}_m
-\widetilde{\mathcal E}^{\mathrm S}_m
=
\min\left\{
\delta_m^{\mathrm{swap}},
\delta_m^{\rightarrow},
\delta_m^{\uparrow}
\right\}.}
\tag{OAC-R7b.1}
```

If all three candidates are unavailable, the stratum has only its unique
minimizer and no second value.

**Proof.** An ideal with a different bottom set has mass at least the second
smallest sum of $m$ distinct ambient-minimum weights.  This replaces the
largest selected weight by the smallest unselected one, and is realized by
the corresponding bottom-only ideal.

Now keep the bottom set $T_m$ and let $x$ be minimal in
$I\setminus I(L^{(m)})$.  Every strict predecessor of $x$ is already in
$I(L^{(m)})$, so adjoining $x$ alone is legal and gives the least possible
same-bottom increase.  Since $L^{(m)}$ has only heights zero and one, there
are exactly two forms.  A new height-one phase $t+1$ is legal without adding
a bottom exactly when $t\in T_m$ and $a_t=0$; its normalized weight is
$s_{+}(t+1,1)=\tfrac23\vartheta_k$ for $t=\tau_k$.  Raising a selected
phase $t=\tau_k$ to height two is legal exactly when $t-1\in T_m$; its
cost is $s_{+}(t,2)=\tfrac12\vartheta_k$.  These are the two displayed
costs, and combining them with the bottom-swap case proves the formula.
$\square$

**Normalization note.** The statement is in $S_+$ units.  Every displayed
gap is multiplied by $24$ in $W_+$ units.

## OAC-R8. Integral State Envelope And Zero-Gap Corridor

**Status: Proved for every positive integer-admissible profile in the OAC
strip; the polynomial form additionally imports `CC-R11`.**

Let $H:=\max_tL_t$, and let $x_t$ denote the positive odd state at temporal
phase $t$ of the profile.  The cyclic transfer expansion and mechanical
balance give

```math
\boxed{
x_t
\le
\frac{2^{L_t+1}}
{3\left(2^{\varepsilon_{n,u}/u}-1\right)}.}
\tag{OAC-R8.1}
```

If
$a_t+L_t-L_{t+1}=0$ for $s\le t<s+\ell$ on a nonwrapping interval, define
the OAC-local quantity

```math
\Gamma_{\mathrm{zg}}(n,u)
:=
\log_2\left(
1+\frac{2}{3\left(2^{\varepsilon_{n,u}/u}-1\right)}
\right).
```

Then

```math
\boxed{\ell\le L_s+\Gamma_{\mathrm{zg}}(n,u).}
\tag{OAC-R8.2}
```

Moreover `CC-R11` implies

```math
\Gamma_{\mathrm{zg}}(n,u)
<
\log_2\left(1+\frac{2000}{3}n^{14.3}\right).
\tag{OAC-R8.3}
```

**Proof.** In the cyclic transfer identity, a length-$j$ mechanical block
has binary exponent below $jn/u+1$.  Bounding the transfer heights by
$2^H$ and summing the resulting geometric progression of ratio
$2^{n/u}/3=2^{\varepsilon_{n,u}/u}$ yields (OAC-R8.1).

On the zero-gap interval,

```math
2x_{t+1}=3x_t+1,
\qquad
x_{s+\ell}+1=\left(\frac32\right)^\ell(x_s+1).
```

Integrality makes $2^\ell\mid x_s+1$.  Substitute (OAC-R8.1) at $s$ and
use $L_s\ge0$ to obtain (OAC-R8.2).  Finally, with
$D/2^n=1-2^{-\varepsilon_{n,u}}\le
u(2^{\varepsilon_{n,u}/u}-1)$, `CC-R11` gives
$2^{\varepsilon_{n,u}/u}-1>10^{-3}u^{-1}n^{-13.3}$; use $u<n$ to get
(OAC-R8.3). $\square$

## OAC-R9. Principal Exact Carries Are Excluded At Cycle Scale

**Status: Proved for every comparable pair of cycle-facing decoded positive
rungs, on both gcd branches; imports `OAC-R8`, the exact SDP/SDN carry
corridors, `CC-R11`, and `IA-R9.0`.**

Let $M<L$ be decoded profiles on rungs $i<j$, put $h:=j-i$, and suppose the
removed filter $I(L)\setminus I(M)$ is principal.  If it is exact, so that
its normalized mass is $hD$, then

```math
\boxed{
u
\le
2\nu_2(h)+\nu_3(h)+\Gamma_{\mathrm{zg}}(n,u)+3.}
\tag{OAC-R9.1}
```

Consequently no such principal exact carry exists on a hypothetical
nontrivial positive cycle.

**Proof.** Let $p,q$ be the first and last phases on which $L$ and $M$
differ.  The exact carry corridor gives

```math
p\le\nu_2(h)+2,
\qquad
q\ge u-\nu_3(h)-1.
```

At the first difference the lower height is at most $\nu_2(h)$.  The
one-generator filter criterion says that $M$ has zero gaps throughout the
single support interval $[p,q)$, so OAC-R8 gives
$q-p\le\nu_2(h)+\Gamma_{\mathrm{zg}}$.  Combining the three inequalities
proves (OAC-R9.1).

For the cycle-facing consequence, the established decoded-rung window gives
$h<P(n,u):=1+\frac{250}{3}un^{13.3}$.  Since $n<2u$ and $u\ge
1.375\times10^{11}$ by `IA-R9.0`, the right side of (OAC-R9.1) is less
than $53\log_2u+83<u$: use $P(n,u)<2^{21}u^{14.3}$ and (OAC-R8.3).  This
contradicts (OAC-R9.1). $\square$

## OAC-R10. Parity Pin And Paired Low-Rung Separation

**Status: Proved on the stated decoded cycle-facing low-rung domain.**

For any nonzero decoded legal profile, odd normalized mass forces its first
occupied phase and height to be

```math
\boxed{p=2,\qquad L_2=1.}
\tag{OAC-R10.1}
```

Equivalently it contains the ambient bottom cell
$\beta_1=(1,u-2)$, of weight $\vartheta_1=3^{u-3}$.  Since $D$ is odd,
exactly one of the ground and rung-one targets $G,G+D$ is odd, so this pins
one of the two targets.

If both a cycle-facing ground ideal $I_0$ and a cycle-facing no-wrap rung-one
ideal $I_1$ decode on the same row, then

```math
\boxed{I_0\cap I_1=\varnothing.}
\tag{OAC-R10.2}
```

**Proof.** The column expansion in OAC-R3 has a unique least dyadic term.
If its sum is odd, that term has dyadic exponent zero.  Legality excludes
phase one and forces (OAC-R10.1) at phase two.  For (OAC-R10.2), every
bottom of $I_0$ has weight strictly below $G$, while OAC-R4 no-wrap gives
every bottom of $I_1$ weight strictly above $G$.  Thus they have no common
ambient minimum.  A nonempty intersection of finite order ideals contains
an ambient minimum, a contradiction. $\square$

## OAC-R11. Comparable Carry Components Force Growing Corner Rank

**Status: Proved for every comparable pair $M<L$ of distinct positive
integer-admissible decoded profiles on one row.  The cycle-scale calibration
imports `CC-R11`, `IA-R9.0`, and the existing SDP/SDN rung window.**

Put $R_t:=L_t-M_t$ and let

```math
r:=\operatorname{fgen}_L(M),
\qquad
c_1<\cdots<c_r
```

be the filter-generator phases.  If the decoded rung drop is $h\ge1$, set
$\alpha:=\nu_2(h)$ and $\beta:=\nu_3(h)$.  Then

```math
\boxed{
u
<
2\cdot4^{r-1}
\left(\alpha+\Gamma_{\mathrm{zg}}(n,u)+3\right)
+\beta+1.}
\tag{OAC-R11.1}
```

In particular, no fixed filter-generator rank can occur along a
hypothetical positive-cycle sequence with $u\to\infty$.  At the imported
cycle floor $u\ge1.375\times10^{11}$, every such comparable exact carry
has $r\ge14$.

**Proof.** `SDP-R18d.4` and its sheet analogue say that after a generator
$c_i$, every continued positive phase of $R$ before the next generator has
zero gap in the lower profile $M$.  OAC-R8 gives a zero-gap excursion length
below $c_i+\Gamma_{\mathrm{zg}}$.  Between two support components, $L=M$
on a common block.  If that block starts at $s$ and has $\ell$ transitions,
its nonzero state difference satisfies

```math
2^N\delta_{s+\ell}=3^\ell\delta_s,
\qquad N\ge\ell.
```

The endpoints are integral, so $2^N\mid\delta_s$; since the profiles have
the same height at $s$, OAC-R8.1 bounds
$|\delta_s|<2^{L_s+\Gamma_{\mathrm{zg}}}<2^{s+\Gamma_{\mathrm{zg}}}$.
Thus the common block also has length below $s+\Gamma_{\mathrm{zg}}$.
These two interval bounds give the safe recurrence

```math
c_{i+1}\le4c_i+3\Gamma_{\mathrm{zg}}+3.
```

The comparable-rung contact corridor gives
$c_1\le\alpha+2$ and $q\ge u-\beta-1$, while the final excursion gives
$q<2c_r+\Gamma_{\mathrm{zg}}$.  Iterating the recurrence yields
(OAC-R11.1).

For the asymptotic conclusion, the existing decoded-rung window makes
$\alpha,\beta=O(\log n)$ and OAC-R8.3 gives
$\Gamma_{\mathrm{zg}}=O(\log n)$.  For the displayed calibration, use
$P(n,u)<2^{21}u^{14.3}$ and the same estimates as in OAC-R9: rank
$r\le13$ makes the right side of (OAC-R11.1) strictly below $u$ at
$u=1.375\times10^{11}$, and the gap increases thereafter. $\square$

**Scope note.** This is a comparable-filter theorem.  It does not cover two
incomparable decoded profiles through their meet: that meet need not decode
or have integral repayment.

## OAC-R12. Noncoprime No-Wrap Rung-One Transverse Residue

**Status: Proved for a decoded noncoprime no-wrap rung-one profile with a
nonempty repeated minimum core.  It imports the SDN-R5 sorted-layer theorem,
SDN-R7e cofactor ladder, and OAC-R4.1.**

Let $(u,z)=d(u_0,z_0)$ with $d>1$.  For a full-row profile $L$, define the
minimum sorted reduced layer and its full repetition by

```math
H_r^{\min}:=\min_{0\le s<d}L_{su_0+r},
\qquad
L^{\mathrm{rep}}_{su_0+r}:=H_r^{\min}.
```

The SDN-R5 sorted-layer theorem makes $H^{\min}$ legal on the reduced row,
and $L^{\mathrm{rep}}\le L$.  Let $S_+^{(0)}$ denote normalized positive
mass on that reduced row and define the OAC-local transverse residue

```math
\operatorname{def}_{\mathrm{tr}}(L)
:=
G_0^{\mathrm{red}}+D_{\mathrm{red}}
-S_+^{(0)}\left(I(H^{\min})\right).
```

For a decoded rung-one $L$, the transverse upper filter
$F_{\mathrm{tr}}:=I(L)\setminus I(L^{\mathrm{rep}})$ has exact mass

```math
S_+(F_{\mathrm{tr}})
=D_{\mathrm{cof}}\operatorname{def}_{\mathrm{tr}}(L).
\tag{OAC-R12.1}
```

If $L$ is nonrepeated, no-wrap, and $H^{\min}\ne0$, then

```math
\boxed{
1\le\operatorname{def}_{\mathrm{tr}}(L)<D_{\mathrm{red}}.}
\tag{OAC-R12.2}
```

**Proof.** Repeat the reduced minimum layer across sheets.  The geometric
sheet-weight sum factors its full mass as

```math
S_+\left(I(L^{\mathrm{rep}})\right)
=D_{\mathrm{cof}}S_+^{(0)}\left(I(H^{\min})\right).
```

Subtract this from the rung-one identity
$S_+(I(L))=D_{\mathrm{cof}}(G_0^{\mathrm{red}}+D_{\mathrm{red}})$ to get
(OAC-R12.1).  Under the three displayed hypotheses,
$F_{\mathrm{tr}}$ is nonempty and proper.  OAC-R4.1 therefore gives
$0<S_+(F_{\mathrm{tr}})<D=D_{\mathrm{cof}}D_{\mathrm{red}}$.  Its exact
cofactor factorization and integrality prove (OAC-R12.2). $\square$

**Boundary.** The conclusion is not claimed for an exposed rung-one profile,
a core-free profile ($H^{\min}=0$), or a one-sheet repeated profile.  The
source notation $\Xi(L)$ is not used because the central glossary already
reserves $\Xi(U,V)$ for a contact-factor prefix numerator.

## OAC-R13. Strict Binary-Seam Obstruction To Unit Carry

**Status: Proved for every removable filter on a cycle-facing nontrivial
positive row, on both gcd branches.  The row strip imports the signed
minimum-state identity `NDC-R7.4`--`NDC-R7.6`; the cell model and convexity
are internal to OAC-R1.**

Every cycle-facing nontrivial positive row satisfies

```math
\boxed{\frac12<\frac zu<\frac23,}
\tag{OAC-R13.1}
```

and hence $1/3<z/n<2/5$.  For a cell $x=(a,b)$, write its normalized weight
as

```math
s_{+}(x)=2^{A_2(x)}3^{B_3(x)},
\qquad
A_2(x):=u+a-b-3,
\qquad
B_3(x):=b-1.
```

The first three binary layers each contain exactly one cell:

```math
c_0=(1,u-2),
\quad
c_1=(1,u-3),
\quad
c_2=(1,u-4),
```

with

```math
s_{+}(c_0)=3^{u-3},
\qquad
s_{+}(c_1)=2\cdot3^{u-4},
\qquad
s_{+}(c_2)=4\cdot3^{u-5},
```

and $c_0\prec c_1\prec c_2$.  Every other cell weight is divisible by
$8$.

Let $F=I(L)\setminus I(M)$ be any removable filter and put

```math
e(F):=S_+(F)-D.
```

Order convexity makes $F\cap\{c_0,c_1,c_2\}$ an interval in the displayed
chain.  If $\epsilon_i=\mathbf 1_{c_i\in F}$, then

```math
3^{5-u}e(F)
\equiv
3+\epsilon_0+6\epsilon_1+4\epsilon_2
\pmod8.
\tag{OAC-R13.2}
```

Among the eight binary incidence words, only $101$ gives residue zero, and
that word is not convex.  Therefore

```math
\boxed{8\nmid\bigl(S_+(F)-D\bigr).}
\tag{OAC-R13.3}
```

In particular, if $S_+(F)=mD$ for an exact carry, then

```math
\boxed{m\not\equiv1\pmod8,}
\tag{OAC-R13.4}
```

so an exact unit carry $S_+(F)=D$ is impossible.

**Proof.** Reduce a hypothetical cycle to least parity period; repetition
does not change $z/u$.  At its minimum odd state $x_{\min}$,
`NDC-R7.4` gives $x_{\min}\equiv3\pmod4$.  The cases below $7$ lie in the
trivial basin, so `NDC-R7.6` gives

```math
\frac{2^{n/u}}3
\le1+\frac1{3x_{\min}}
\le\frac{22}{21},
```

and therefore $z/u<2/3$.  The inequality $D>0$ gives
$z/u>\log_2 3-1>1/2$, proving (OAC-R13.1).

Solving the definition of $A_2$ for $b$ turns the triangle inequality into
$an\le(A_2+3)z$.  Thus the number of cells at fixed $A_2=A$ is
$\lfloor(A+3)z/n\rfloor$.  The strip gives one cell for each
$A=0,1,2$, namely $c_0,c_1,c_2$, and all remaining cells have $A_2\ge3$.
The difference of nested ideals is order-convex, so its incidence word on
the chain cannot be $101$.  Reducing its mass modulo $8$ proves
(OAC-R13.2)--(OAC-R13.3).  Finally $D$ is odd, so
$S_+(F)-D=(m-1)D$ proves (OAC-R13.4). $\square$

## OAC-R14. Four-State Seam And Binary Descent Compression

**Status: Proved on the OAC-R13 cycle-facing strip.  The final
$O((\log n)^2)$ consequence additionally assumes a complete nested descent
and the established polynomial decoded-rung window.**

For a legal ideal $I$, define its low-binary seam state

```math
h_2(I):=\left|I\cap\{c_0,c_1,c_2\}\right|\in\{0,1,2,3\}.
```

Its normalized mass modulo $8$ determines $h_2(I)$ uniquely:

| parity of $u$ | $h_2=0$ | $h_2=1$ | $h_2=2$ | $h_2=3$ |
|---|---:|---:|---:|---:|
| even | $0$ | $3$ | $5$ | $1$ |
| odd | $0$ | $1$ | $7$ | $3$ |

If $I(M)\subset I(L)$ and $S_+(I(L)\setminus I(M))=mD$, the possible
state transitions are independent of the parity of $u$:

| $m\bmod8$ | forced transition $h_2(M)\to h_2(L)$ |
|---:|---:|
| $0$ | $h\to h$ |
| $1$ | impossible |
| $2$ | $1\to3$ |
| $3$ | $0\to2$ |
| $4$ | $2\to3$ |
| $5$ | $0\to1$ |
| $6$ | $1\to2$ |
| $7$ | $0\to3$ |

If adjacent arithmetic rungs $I_{j-1}$ and $I_j$ both decode, comparability
is not assumed and their masses differ by $D$.  The residue table forces

```math
\boxed{h_2(I_{j-1})=3,
\qquad
h_2(I_j)=0.}
\tag{OAC-R14.1}
```

They are therefore incomparable, and no three consecutive arithmetic rungs
can all decode.

For $1\le K\le u-3$, put

```math
\mathcal B_K^{(2)}:=\{x\in\mathcal T_{u,z}^{\mathrm{cl}}:A_2(x)<K\}.
```

Then

```math
\boxed{
|\mathcal B_K^{(2)}|
=
\sum_{A=0}^{K-1}
\left\lfloor\frac{(A+3)z}{n}\right\rfloor
=
\frac{z}{2n}K^2+O(K).}
\tag{OAC-R14.2}
```

If an exact skip-$m$ carry changes no cell of $\mathcal B_K^{(2)}$, then

```math
\boxed{2^K\mid m.}
\tag{OAC-R14.3}
```

Consequently, for any nested exact-carry chain
$I^{(0)}\supsetneq\cdots\supsetneq I^{(s)}$ with rung skips
$m_1,\ldots,m_s$,

```math
\boxed{
\#\{i:2^K\nmid m_i\}
\le|\mathcal B_K^{(2)}|.}
\tag{OAC-R14.4}
```

For a complete descent from rung $j$ to rung zero, take
$K=\lceil\log_2(j+1)\rceil$.  The cycle-scale polynomial rung window makes
$K\le u-3$ and $K=O(\log n)$, while every $m_i\le j<2^K$.  Hence

```math
\boxed{s=O((\log n)^2),
\qquad
\max_i m_i\ge\frac{j}{O((\log n)^2)}.}
\tag{OAC-R14.5}
```

**Proof.** The two residue rows are the four initial-segment sums of the
weights of $c_0,c_1,c_2$.  Subtracting two seam residues and using
$D\equiv-3^u\pmod8$ gives the transition table.  Without nesting, the
unique ordered pair of seam residues differing by $D$ proves
(OAC-R14.1).

Equation (OAC-R14.2) follows from the fixed-$A_2$ count in OAC-R13.  If the
two endpoints agree on $\mathcal B_K^{(2)}$, every removed weight contains
$2^K$, proving (OAC-R14.3) because $D$ is odd.  Along a nested chain each
cell can disappear at most once, which proves (OAC-R14.4).  A complete
descent has $\sum_i m_i=j$; the displayed choice of $K$ and the rung window
then give (OAC-R14.5). $\square$

## OAC-R15. First-Crossing Cover-Star Trap And Discrete Budget

**Status: Proved for every inclusion-minimal first crossing inside a decoded
OAC parent.  It brackets a lower-rung target but does not make that target
decode.**

Let $I_j$ be a decoded parent, and let $F\subsetneq I_j$ be an
inclusion-minimal upper filter with

```math
S_+(F)=D+e,
\qquad
e>0.
```

Put $M:=I_j\setminus F$, let $c_1,\ldots,c_r$ be the minimal generators of
$F$, and write $w_i:=s_{+}(c_i)$ and $d_i:=w_i-e$.  Then each $d_i$ is a
distinct positive integer, every $M_i:=M\cup\{c_i\}$ is a legal cover of
$M$, and the rung-$(j-1)$ target $T_{j-1}:=G+(j-1)D$ is bracketed by

```math
\boxed{
S_+(M)=T_{j-1}-e,
\qquad
S_+(M_i)=T_{j-1}+d_i.}
\tag{OAC-R15.1}
```

Equivalently, define the local mechanical numerator coordinate

```math
\operatorname{num}_{\mathrm{mech}}(J)
:=
\rho_{\mathrm{mech}}(n,u)-4S_+(J).
```

If $N_{j-1}:=\rho_{\mathrm{mech}}(n,u)-4T_{j-1}$, then

```math
\boxed{
\operatorname{num}_{\mathrm{mech}}(M)=N_{j-1}+4e,
\qquad
\operatorname{num}_{\mathrm{mech}}(M_i)=N_{j-1}-4d_i.}
\tag{OAC-R15.2}
```

The corner data obey the discrete bounds

```math
\boxed{
(r-1)e+\frac{r(r+1)}2\le D,}
\tag{OAC-R15.3}
```

and, for some $i$,

```math
\boxed{
\min\{e,d_i\}\le\frac{D}{2r-1}.}
\tag{OAC-R15.4}
```

**Proof.** Inclusion minimality gives $S_+(F)-w_i<D$, hence $w_i>e$.
Minimality of $c_i$ inside the upper filter makes $M_i$ a legal ideal.
The mass ladder proves (OAC-R15.1), and OAC-R1.3 translates it to
(OAC-R15.2).  Unique factorization makes distinct cell weights distinct, so
the positive integers $d_i$ are distinct.  Since
$\sum_iw_i\le D+e$,

```math
\sum_i d_i\le D-(r-1)e.
```

The lower bound $\sum_i d_i\ge r(r+1)/2$ proves (OAC-R15.3).  If
$e>D/(2r-1)$, averaging the preceding upper bound gives some
$d_i<D/(2r-1)$; otherwise $e$ itself proves (OAC-R15.4). $\square$

## OAC-R16. Exact Higher Carries Admit An Apéry Defect Walk

**Status: Proved as a decomposition of any already-existing exact higher
carry.  It does not prove higher-carry existence or return from an arbitrary
first defect. The final first-step exclusion additionally assumes the
cycle-facing hypotheses of OAC-R13.**

Let $\widehat F$ be an upper filter with $S_+(\widehat F)=mD$.  Starting
from $P_0=\varnothing$, suppose

```math
S_+(P)=qD+e,
\qquad
0\le e<D.
```

If $q<m$, then in the remaining induced poset
$R:=\widehat F\setminus P$, choose an inclusion-minimal upper filter $C$
with $S_+(C)\ge D-e$, and set

```math
q':=q+\left\lfloor\frac{e+S_+(C)}D\right\rfloor,
\qquad
e':=[e+S_+(C)]_D.
\tag{OAC-R16.1}
```

Then $P\cup C$ is again an upper filter in $\widehat F$.  Repetition
terminates at $(q,e)=(m,0)$ and gives a finite defect walk

```math
\boxed{
(0,0)\longrightarrow(q_1,e_1)
\longrightarrow\cdots\longrightarrow(m,0).}
\tag{OAC-R16.2}
```

If $r:=|\operatorname{Min}(C)|\ge2$, the move advances exactly one
determinant level and satisfies

```math
\boxed{
q'=q+1,
\qquad
0\le e'<\frac{D-e}{r-1},}
\tag{OAC-R16.3}
```

with the discrete sharpening

```math
\boxed{
e+(r-1)e'+\frac{r(r+1)}2\le D.}
\tag{OAC-R16.4}
```

If $r=1$, the move may cross several determinant levels and is a principal
leap. If $\widehat F$ is a removable filter on a cycle-facing nontrivial
positive row, OAC-R13 additionally excludes $(q_1,e_1)=(1,0)$:
the first move has either a nonzero intermediate defect or a principal
leap to a level at least two. This exclusion uses OAC-R13's hypotheses;
the general defect-walk identities above do not require them.

**Proof.** The remaining mass is $(m-q)D-e\ge D-e$, so $C$ exists.  An
upper filter in the remaining induced poset joins the already removed upper
filter $P$ to give another upper filter.  Each step removes positive mass,
and the total mass is $mD$, so the process terminates at (OAC-R16.2).

For $r\ge2$, apply the OAC-R5 proof at shifted threshold $D-e$:

```math
D-e\le S_+(C)<\frac r{r-1}(D-e).
```

This makes $D\le e+S_+(C)<2D$, proving (OAC-R16.3).  For a minimal
generator of $C$, subtracting the new defect $e'$ from its distinct weight
gives a distinct positive integer.  Repeating the proof of OAC-R15.3 at the
shifted threshold proves (OAC-R16.4). The principal-leap claim follows
from (OAC-R16.1). Under the additional cycle-facing hypotheses, the first
chosen filter is removable on the same row, so OAC-R13 excludes its mass
being $D$ and proves the first-step exclusion. $\square$

## OAC-R17. Coprime Support/Rung Floor And Closest-Row Exposure

**Status: Proved for every coprime positive full-zero legal profile; the rung
conclusions additionally require decoding, and the cycle-facing numerical
conclusions import the exact `SDP-R18l` support floor and its hypotheses.**

Put

```math
\Lambda_{n,u}:=\frac{2^n}{3^u},
\qquad
\sigma(L):=\left|\{0\le t<u:L_t>0\}\right|.
```

**Bound Result.** Every such legal profile satisfies

```math
\boxed{
S_+(I(L))>\frac{\sigma(L)}{48}3^u.}
\tag{OAC-R17.1}
```

If $I(L)$ is decoded on rung $j$, then

```math
\boxed{
(j+1)(\Lambda_{n,u}-1)>\frac{\sigma(L)}{48}.}
\tag{OAC-R17.2}
```

Consequently, a cycle-facing profile obeys

```math
\boxed{
j\ge
\left\lfloor
\frac{1867}{48(\Lambda_{n,u}-1)}
\right\rfloor.}
\tag{OAC-R17.3}
```

On every closest positive coprime row
$n=\lceil u\log_2 3\rceil$, this gives

```math
\boxed{j\ge38,}
\tag{OAC-R17.4}
```

so every cycle-facing decoded coprime profile is exposed rather than
no-wrap. On the upper-record row

```math
(n,u)=(217976794617,137528045312),
```

the sharper exact integer conclusion is

```math
\boxed{j\ge43{,}282{,}281{,}768{,}545.}
\tag{OAC-R17.5}
```

**Proof.** By OAC-R3.3,

```math
S_+(I(L))
=
\frac14\sum_{t:L_t>0}
2^{t+U_t}3^{u-1-t}(1-2^{-L_t}).
```

For every occupied phase, $1-2^{-L_t}\ge1/2$. Moreover,
$n/u>\log_2 3$ and

```math
t+U_t=\left\lfloor\frac{tn}{u}\right\rfloor
>t\log_2 3-1,
```

so $2^{t+U_t}>3^t/2$. Each occupied summand, including the outside factor
$1/4$, is therefore strictly larger than $3^u/48$. This proves
(OAC-R17.1).

On rung $j$, OAC-R2.1 gives

```math
S_+(I(L))=G+jD<(j+1)D
=(j+1)3^u(\Lambda_{n,u}-1),
```

which proves (OAC-R17.2). The cycle-facing support floor
$\sigma(L)\ge1867$ from `SDP-R18l` gives (OAC-R17.3).

For $n=\lceil u\log_2 3\rceil$, irrationality of $\log_2 3$ gives
$0<\varepsilon_{n,u}<1$ and hence
$0<\Lambda_{n,u}-1<1$. Thus (OAC-R17.3) implies (OAC-R17.4).
OAC-R4.3 restricts a cycle-facing decoded coprime no-wrap profile to rung
zero or one, so every such closest-row profile is exposed. Direct
high-precision evaluation of the integer floor in (OAC-R17.3) on the stated
record row gives (OAC-R17.5). $\square$

**Scope note.** Exposure is not exclusion. Equations (OAC-R17.3)--
(OAC-R17.5) apply only with the complete cycle-facing `SDP-R18l` imports;
they are not consequences of legality alone.

## OAC-R18. Comparable Rungs In Ballot And Two-Adic Normal Form

**Status: Proved for every supplied comparable pair of distinct decoded
coprime full-zero rungs on one positive row. Existence of such a pair and
monotone carry completion remain open.**

Let $I(L_j)$ and $I(L_{j-m})$ be decoded rung profiles with
$m\in\mathbb Z_{>0}$ and

```math
x_j:=X_\star(n,u)-4j.
```

Write $w_j$ and $w_{j-m}$ for their length-$n$ physical parity words, and
let $\operatorname{ones}_{<N}(w)$ count one-bits in physical positions
$0,\ldots,N-1$. Then

```math
\boxed{x_{j-m}=x_j+4m.}
\tag{OAC-R18.1}
```

The following conditions are equivalent:

```math
\boxed{
I(L_{j-m})\subsetneq I(L_j)
\iff
L_{j-m,t}\le L_{j,t}\quad(0\le t<u)
\iff
j_t(L_{j-m})\ge j_t(L_j)\quad(0\le t<u).}
\tag{OAC-R18.2}
```

```math
\boxed{
I(L_{j-m})\subsetneq I(L_j)
\iff
\operatorname{ones}_{<N}(w_{j-m})
\le
\operatorname{ones}_{<N}(w_j)
\quad(0\le N\le n).}
\tag{OAC-R18.3}
```

Whenever these conditions hold, the removed upper filter is automatically
an exact neutral carry:

```math
\boxed{
S_+\bigl(I(L_j)\setminus I(L_{j-m})\bigr)=mD.}
\tag{OAC-R18.4}
```

The two physical parity words have exact common-prefix length

```math
\boxed{
\operatorname{lcp}(w_j,w_{j-m})=2+\nu_2(m),}
\tag{OAC-R18.5}
```

and, at the first differing physical position $r=2+\nu_2(m)$,

```math
\boxed{(w_j(r),w_{j-m}(r))=(1,0).}
\tag{OAC-R18.6}
```

**Proof.** Equation (OAC-R18.1) is the coprime loss ladder
`SDP-R18g.10`. The order-ideal column encoding gives the first equivalence
in (OAC-R18.2), while
$j_t(L)=t+U_t-L_t$ gives the second. For equal-length words of equal weight,
coordinatewise delay of every one position is equivalent to the prefix-count
inequalities in (OAC-R18.3). Subtracting the two OAC-R2.1 rung masses proves
(OAC-R18.4).

Put $r:=\nu_2(4m)=2+\nu_2(m)$. While the two roots follow the same first
$k$ physical branches, their state difference is

```math
T^k(x_j+4m)-T^k(x_j)=\frac{3^{s_k}}{2^k}4m,
```

where $s_k$ is their common one-count. Its dyadic valuation is $r-k$.
Hence the states have equal parity for $k<r$ and opposite parity at $k=r$.
The two decoded roots cannot have the same full word, so the
[finite parity-cylinder theorem](../../../direct-exclusion/wall-unification/results/closure-gap-results.md)
gives $r<n$ and proves (OAC-R18.5). At the first
difference, (OAC-R18.3) and equality of all preceding prefix counts force
the parent bit to be one and the child bit to be zero, proving
(OAC-R18.6). $\square$

**Scope note.** This theorem classifies a pair once both decoded rungs and
their containment are supplied. It does not produce a comparable lower rung,
prove `MCC`, or treat incomparable rung pairs.

## OAC-R19. Coprime Quotient--Filter Spectrum And Bottom-Mass Exclusion

**Status: The complement and bottom-spectrum statements are proved on every
positive coprime row. The cycle quotient sieve and row-exclusion consequences
are proved under the complete cycle-facing hypotheses of `AOP-R8` and
`SDP-R18l`, including the imported Hercher--Bařina chain and the verified
basin below $2^{71}$.**

Assume $d=1$. Let $\mathcal L_{u,z}$ be the normalized legal-profile set,
let $w(L)$ be the associated rooted word, and put

```math
\mathcal Z_{u,z}
:=\{L\in\mathcal L_{u,z}:D\mid\rho(w(L))\}.
```

Also put

```math
P:=P_{u,z}=\mathbb Z_{\ge0}\setminus\langle u,z\rangle,
\qquad
W_{u,z}:=S_+(P),
```

and let $\mathcal U(P)$ be the family of upper filters of $P$, including
$\varnothing$ and $P$. Put
$S_+(\mathcal U(P)):=\{S_+(F):F\in\mathcal U(P)\}$. For
$L\in\mathcal L_{u,z}$ put $F_L:=P\setminus I(L)$. Then `TFT-R6.2` and the
positive endpoint-difference identity give

```math
\boxed{
\rho(w(L))=3^u-2^u+4S_+(F_L).}
\tag{OAC-R19.1}
```

For $x\in\mathbb Z_{>0}$ define the theorem-local filter target

```math
\operatorname{FiltMass}_{u,z}(x)
:=\frac{xD-(3^u-2^u)}4.
\tag{OAC-R19.2}
```

If $D\mid\rho(w(L))$ and $x=\rho(w(L))/D$, then

```math
\boxed{x\equiv3\pmod4,}
\tag{OAC-R19.3}
```

so $\operatorname{FiltMass}_{u,z}(x)\in\mathbb Z$. Conditional on the
cycle-facing imports, put

```math
B:=2^{71},
\qquad
U:=\left\lfloor\frac{\rho_{\mathrm{mech}}(n,u)}D\right\rfloor,
```

```math
\mathscr X_{u,z}^{\mathrm{cyc}}
:=
\left\{
x\in\mathbb Z_{>0}:
B\le x\le U,
\ xD\ge3^u-2^u,
\ x\equiv3\pmod4,
\ 3\nmid x
\right\}.
\tag{OAC-R19.4}
```

The map $L\mapsto\rho(w(L))/D$ restricts to a bijection

```math
\boxed{
\mathcal Z_{u,z}
\longleftrightarrow
\left\{
x\in\mathscr X_{u,z}^{\mathrm{cyc}}:
\operatorname{FiltMass}_{u,z}(x)
\in S_+(\mathcal U(P))
\right\}.}
\tag{OAC-R19.5}
```

For each $x$ on the right, integer-mass injectivity gives at most one upper
filter. Moreover,

```math
\boxed{x\equiv7\text{ or }11\pmod{12},
\qquad x\ge B+3.}
\tag{OAC-R19.6}
```

The ambient minimal elements of the gap poset are

```math
\boxed{\operatorname{Min}_{\Gamma}(P)=\{1,\ldots,z-1\}.}
\tag{OAC-R19.7}
```

For $1\le g<z$, let $(a_g,b_g)$ be the canonical Frobenius coordinates,

```math
g=uz-a_gu-b_gz,
\qquad
a_g\equiv-u^{-1}g\pmod z,
\qquad
1\le a_g<z,
```

```math
b_g=u-\frac{a_gu+g}{z}.
\tag{OAC-R19.8}
```

**Bound Result.** With $\varepsilon_{n,u}=n-u\log_2 3$,

```math
\boxed{
24s_+(g)
=3^u\,2^{
\left(a_g\varepsilon_{n,u}-g\log_2(3/2)\right)/z},
\qquad
\frac{3^u}{36}<s_+(g)<\frac{2^n}{24}.}
\tag{OAC-R19.9}
```

For $1\le k\le z-1$, the exact bottom-spectrum minimum
$\widetilde{\mathcal E}_k^{\mathrm S}$ of `OAC-R7` satisfies

```math
\boxed{
\widetilde{\mathcal E}_k^{\mathrm S}(n,u)
>
\frac{3^u}{36}
\sum_{r=1}^{k}2^{r\log_2(3/2)/z}
>
\frac{k3^u}{36}.}
\tag{OAC-R19.10}
```

Every cycle-facing ideal therefore satisfies

```math
\boxed{
S_+(I)\ge\widetilde{\mathcal E}_{934}^{\mathrm S}(n,u),
\qquad
E(I)\ge\widetilde{\mathcal E}_{933}^{\mathrm S}(n,u).}
\tag{OAC-R19.11}
```

In particular,

```math
\boxed{
\begin{aligned}
\widetilde{\mathcal E}_{933}^{\mathrm S}(n,u)\ge D
&\Longrightarrow\mathrm{ER}\text{ on row }(n,u),\\
\varepsilon_{n,u}
\le
\log_2\!\left(1+\frac{933}{36}\right)
=4.750427853\ldots
&\Longrightarrow\mathrm{ER}\text{ on row }(n,u).
\end{aligned}}
\tag{OAC-R19.12}
```

Define

```math
X_{u,z}^{\mathrm{cyc,lo}}
:=
\min\left\{
x\in\mathbb Z_{>0}:
xD\ge3^u-2^u,
\ x\ge B,
\ x\equiv3\pmod4,
\ 3\nmid x
\right\}.
\tag{OAC-R19.13}
```

**Bound Result.** The row-exclusion criteria are

```math
\boxed{
\rho_{\mathrm{mech}}-X_{u,z}^{\mathrm{cyc,lo}}D
<4\widetilde{\mathcal E}_{934}^{\mathrm S}(n,u)
\Longrightarrow
\text{no cycle-facing full-zero legal profile exists},}
\tag{OAC-R19.14}
```

and the coarser explicit sufficient condition

```math
\boxed{
9\left(\rho_{\mathrm{mech}}-(2^{71}+3)D\right)
\le934\,3^u
\Longrightarrow
\text{no cycle-facing full-zero legal profile exists}.}
\tag{OAC-R19.15}
```

**Proof.** Equation (OAC-R19.1) follows by writing
$\rho_{\mathrm{mech}}=(3^u-2^u)+4W_{u,z}$ and using
$P=I(L)\sqcup F_L$. Reduction modulo $4$ gives
$D\equiv-3^u$ and $3^u-2^u\equiv3^u$, so
$xD\equiv3^u\pmod4$ is equivalent to (OAC-R19.3). The verified basin gives
$x\ge B$, `AOP-R8` gives $3\nmid x$, and the mechanical ceiling gives
$x\le U$. Conversely, an upper-filter mass in (OAC-R19.5) has legal ideal
complement and (OAC-R19.1) gives its positive zero numerator $xD$.
Coprimality makes every length-$n$, weight-$u$ word primitive. This proves
the bijection. Combining (OAC-R19.3) with $3\nmid x$ gives the two residue
classes modulo $12$; since $B\equiv8\pmod{12}$, it also gives
$x\ge B+3$.

Every $1\le g<z$ has no positive $u$- or $z$-predecessor and is minimal.
If $g\ge z$ is a gap, then $g-z$ is a nonnegative gap and is a predecessor,
which proves (OAC-R19.7). From (OAC-R19.8),

```math
\log_2(24s_+(g))
=u+a_g+b_g\log_2(3/2)
=u\log_2 3
+\frac{a_g\varepsilon_{n,u}-g\log_2(3/2)}z.
```

This proves the identity in (OAC-R19.9). Its bounds use
$a_g\varepsilon_{n,u}>0$, $0<g<z$, and $a_g<z$. Dropping the positive
$a_g\varepsilon_{n,u}$ term shows that the smallest possible sum of $k$
distinct lower bounds occurs at $g=z-k,\ldots,z-1$, proving
(OAC-R19.10).

The `SDP-R18l` floor gives at least $934$ ambient bottom cells in every
cycle-facing ideal. Their mass and `OAC-R4.1` prove (OAC-R19.11).
Since $D=3^u(2^{\varepsilon_{n,u}}-1)$, (OAC-R19.10) proves
(OAC-R19.12). Finally, a cycle quotient $x\ge X_{u,z}^{\mathrm{cyc,lo}}$
would give

```math
\rho_{\mathrm{mech}}-X_{u,z}^{\mathrm{cyc,lo}}D
\ge\rho_{\mathrm{mech}}-xD
=4S_+(I)
\ge4\widetilde{\mathcal E}_{934}^{\mathrm S}(n,u),
```

contradicting (OAC-R19.14). The strict lower bound
$S_+(I)>934\,3^u/36$ and $x\ge2^{71}+3$ prove the coarser condition.
$\square$

**Discussion.** The complement identity is target-covariant. Its
zero-specific content enters only through the actual-state restrictions and
the cycle-facing bottom-count floor. The theorem does not prove `MCC` or
exclude rows outside its displayed inequalities.

## OAC-R20. Abstract Exposure Does Not Force Neutral Descent

**Status: Proved for finite weighted distributive lattices; this is a method
countertheorem, not a counterexample to `MCC` on the Collatz legal lattice.**

For each $b\ge3$, take an antichain with weights
$2,4,\ldots,2^b$ and put

```math
D_b:=2^{b+1}-5,
\qquad
G_b:=3.
\tag{OAC-R20.1}
```

Its full ideal has mass $D_b+G_b$ and exposure $D_b+1\ge D_b$. Every atom
is a distinct unit modulo the odd integer $D_b$, but no nonempty proper upper
filter has mass divisible by $D_b$. Consequently,

```math
\boxed{
\text{exposure}
+\text{arbitrarily many distinct unit atoms}
\not\Longrightarrow
\text{neutral descent}.}
\tag{OAC-R20.2}
```

For $b=3$, the same witness has prime modulus $D_b=11$ and weights
$\{2,4,8\}$.

**Proof.** The full mass is $2^{b+1}-2=D_b+3$, and deleting the least atom
leaves $D_b+1$. Every proper filter mass is even and at most
$D_b+1<2D_b$. The only possible positive multiple of $D_b$ in that interval
is the odd number $D_b$, so none occurs. $\square$

## OAC-R21. Legal Exposure Alone Does Not Force Bottom-Minimal Descent

**Status: Proved by an explicit positive coprime Collatz-legal ideal. This is
an ambient legal-geometry counterexample; the ideal is neither asserted
cycle-facing nor full zero, so it does not refute `BMC` or `MCC`.**

On the row

```math
(n,u,z)=(13,8,5),
\qquad
D=2^{13}-3^8=1631,
```

the legal bridge

```math
L=(0,0,1,1,2,2,2,3,0)
```

has gap composition $(0,0,0,0,1,0,0,4)$ and ideal

```math
I=\{1,2,3,4,6,7,9,11,12,14,19\}.
```

Its normalized positive cell masses, in the displayed ideal order, are

```math
(288,243,256,216,192,162,144,128,108,96,64),
```

and hence

```math
S_+(I)=1897,
\qquad
\operatorname{Min}(I)=\{1,2,3,4\},
\qquad
E(I)=1897-216=1681>D.
\tag{OAC-R21.1}
```

Nevertheless,

```math
\boxed{
\nexists X\subseteq\operatorname{Min}(I):
0<S_+(X)<S_+(I),
\quad
S_+(X)\equiv S_+(I)\pmod D.}
\tag{OAC-R21.2}
```

**Proof.** Here $S_+(I)\equiv266\pmod{1631}$, while the total bottom mass
is $1003<1631$. Thus any qualifying $X$ would have $S_+(X)=266$. No
singleton bottom mass is $266$, and every subset of size at least two has
mass at least $216+243=459$. Hence no such subset exists. $\square$

**Compute Support.** The exact bridge, ideal, mass, minima, and all $15$
nonempty bottom subsets were independently replayed in
[`oac-bs-c1-20260905-counterexample.json`](../../../../../../working_data/oac-bs-c1-20260905-counterexample.json);
the complete finite operational record is
[`oac-bs-c1-20260905-manifest.md`](../../../../../../working_data/oac-bs-c1-20260905-manifest.md).

## OAC-R22. First Basin-Surviving Row Is Exposed But Generator-Unexcluded

**Status: Proved for the displayed first basin-surviving strict upper-record
row. The row is not asserted to have prime determinant.**

**Bound Result.** On the `CCA-R11` row

```math
(n,u,z)=(217976794617,137528045312,80448749305),
```

let $delta:=2^{\varepsilon_{n,u}}-1=D/3^u$ and
$X_{\mathrm{lo}}:=2^{71}+3$. Then

```math
X_{\mathrm{lo}}\delta>2.1218888209\times10^9>1,
\qquad
m_{\mathrm{mech}}-X_{\mathrm{lo}}
>34436597417287077393149,
\tag{OAC-R22.1}
```

so $X_{\mathrm{lo}}=X_{u,z}^{\mathrm{cyc,lo}}$ and the actual quotient
window is nonempty. Moreover,

```math
\varepsilon_{n,u}<1.296484925664\times10^{-12}
<\log_2\!\left(1+\frac{933}{36}\right),
\tag{OAC-R22.2}
```

hence ER holds, while

```math
\boxed{
\frac{\rho_{\mathrm{mech}}-X_{\mathrm{lo}}D-4
\widetilde{\mathcal E}^{\mathrm S}_{934}}D
>34436597244065219131305.58>0.}
\tag{OAC-R22.3}
```

Thus the exact generator-window exclusion `OAC-R19.14` does not fire on this
row.

**Proof.** Directed evaluation of the continued-fraction row gives

```math
8.9865487086219626068977559542\times10^{-13}
<\delta
<8.9865487086219626068977559543\times10^{-13}.
```

Since $X_{\mathrm{lo}}\equiv11\pmod{12}$ and
$X_{\mathrm{lo}}D>3^u>3^u-2^u$, it is the least admissible cycle quotient.
The established strict bound
$m_{\mathrm{mech}}>3.67977806587219\times10^{22}$ gives (OAC-R22.1).
Equation (OAC-R22.2) and `OAC-R19.12` give ER. Finally, `OAC-R19.9` yields

```math
\frac{4\widetilde{\mathcal E}^{\mathrm S}_{934}}D
<\frac{934}{6}\frac{2^{\varepsilon_{n,u}}}
{2^{\varepsilon_{n,u}}-1}
<173221858261843.414.
```

Subtracting this from the first margin in (OAC-R22.1) proves
(OAC-R22.3). $\square$

**Compute Support.** The $512$-bit outward-rounded certificate and all
endpoints are
[`oac-hg1-20260905-certificate.json`](../../../../../../working_data/oac-hg1-20260905-certificate.json);
the operational scope is
[`oac-hg1-20260905-manifest.md`](../../../../../../working_data/oac-hg1-20260905-manifest.md).

## OAC-R23. Exact Two-Run Resultant Frontier

**Status: Proved on every positive coprime row satisfying the displayed
threshold hypothesis, with an exhaustive directed specialization on the
first basin-surviving strict upper-record row.**

For

```math
X_\ell:=\{1\}\cup[\ell,z-1]_{\mathbb Z},
\qquad
3\le\ell\le z-1,
```

put

```math
\begin{aligned}
B_{u,z}&:=1+2^{-2/u}+2^{-4/u}+2^{-2z/u},\\
T_{n,u}&:=\left(\frac D{2^z}\right)^{2/u},\\
A_{n,u}&:=T_{n,u}-B_{u,z}.
\end{aligned}
```

**Bound Result.** If $0<A_{n,u}<1$, then the exact real transition is

```math
\theta_{n,u}:=-\frac u2\log_2 A_{n,u},
```

and

```math
\boxed{
2^z\operatorname{SqAv}_u(X_\ell)^{u/2}\ge D
\iff
\ell\le\theta_{n,u}.}
\tag{OAC-R23.1}
```

On

```math
(n,u,z)=(217976794617,137528045312,80448749305),
```

the complete integer frontier is

```math
\boxed{
\begin{aligned}
2^z\operatorname{SqAv}_u(X_\ell)^{u/2}&\ge D,
&&3\le\ell\le58311678777,\\
2^z\operatorname{SqAv}_u(X_\ell)^{u/2}&<D,
&&58311678778\le\ell\le z-1.
\end{aligned}}
\tag{OAC-R23.2}
```

More generally, let $(n_k,u_k,z_k,D_k)$ be positive coprime rows such that

```math
u_k\longrightarrow\infty,
\qquad
\frac{z_k}{u_k}\longrightarrow
\alpha:=\log_2\!\left(\frac32\right),
\qquad
D_k^{1/u_k}\longrightarrow3.
```

If $\ell_k/z_k\to s\in(0,1)$, then

```math
\lim_{k\to\infty}\frac1{u_k}
\log_2\!\left(
\frac{2^{z_k}\operatorname{SqAv}_{u_k}(X_{\ell_k})^{u_k/2}}
{D_k}
\right)
=\frac12\log_2\!\left(3+2^{-2\alpha s}+\frac49\right)-1.
\tag{OAC-R23.3}
```

Its unique zero is

```math
s_*
=\frac{\log_2(9/5)}{2\log_2(3/2)}
=0.724830143393\ldots.
\tag{OAC-R23.4}
```

Thus the `TB-R8` bound is asymptotically non-firing for $s<s_*$ and strictly
excludes a zero of this two-run form for $s>s_*$. No conclusion is asserted
at $s=s_*$.

**Proof.** Here

```math
\operatorname{SqAv}_u(X_\ell)=B_{u,z}+2^{-2\ell/u}.
```

Taking the positive power $2/u$ shows that the left side of (OAC-R23.1) is
at least $D$ exactly when $2^{-2\ell/u}\ge A_{n,u}$, proving the threshold
formula and monotonicity. On the displayed row, $512$-bit outward rounding
gives

```math
\log_2\!\left(
\frac{2^z\operatorname{SqAv}_u(X_{58311678777})^{u/2}}D
\right)>0.03986725839755499807,
```

and

```math
\log_2\!\left(
\frac{2^z\operatorname{SqAv}_u(X_{58311678778})^{u/2}}D
\right)<-0.09902163015128415224.
```

Monotonicity proves (OAC-R23.2). Under the asymptotic hypotheses,
$T_{n_k,u_k}\to4$, $B_{u_k,z_k}\to31/9$, and hence
$A_{n_k,u_k}\to5/9$. Direct division by $u_k$ gives (OAC-R23.3); solving
its zero gives (OAC-R23.4). $\square$

**Compute Support.** The complete directed certificate is
[`oac-rf1-20260905-certificate.json`](../../../../../../working_data/oac-rf1-20260905-certificate.json),
and the exact run scope is
[`oac-rf1-20260905-manifest.md`](../../../../../../working_data/oac-rf1-20260905-manifest.md).

**Discussion.** The non-firing side of the frontier consists of ambient
minimal-layer ideals, not proved zeros. It is a sharp method-capacity
boundary for `TB-R8`, not evidence that such zero ideals exist.

## OAC-R24. Full-Lattice Neutrality Barrier And Residual Target

**Status: Proved.** The counterexample below is on an ambient positive coprime
legal ideal, not a full-zero parent. The extension identity applies to every
legal ideal in the common positive-$D$ domain.

For the ideal $I$ in OAC-R21, the entire nonempty upper-filter lattice is
nonneutral:
```math
F\subseteq I,\quad F\ne\varnothing,\quad F\text{ upper in }I
\quad\Longrightarrow\quad D\nmid S_+(F).
\tag{OAC-R24.1}
```

**Proof.** OAC-R21 gives $D=1631$, $S_+(I)=1897<2D$, minimum-element
masses $288,243,256,216$, and every cell mass at least $64$.
A neutral nonempty filter would have mass $D$, so its complementary
down-set $J$ would have mass $266$. A nonempty $J$ contains a minimum.
A minimum of mass $288$ is too large. Each other minimum alone has mass
different from $266$, while adding any second cell gives at least
$216+64=280$. Thus no such $J$ exists. Every upper filter is a union
of its principal upper cones, so closing all principal cones under union
and intersection still produces no nonempty neutral filter. $\square$

For an arbitrary legal ideal $I$, let $F\subsetneq I$ be upper, write
$S_+(F)=qD+e$ with $q\ge0$ and $0\le e<D$, and put $M=I\setminus F$.
Let $\mathcal U(M)$ denote its upper-filter lattice, including the empty
filter. Then
```math
\Psi_F:\mathcal U(M)\longrightarrow
\{H\in\mathcal U(I):F\subseteq H\},\qquad
A\longmapsto F\cup A
\tag{OAC-R24.2}
```
is a lattice isomorphism, and
```math
\begin{aligned}
S_+(\Psi_F(A))&=qD+e+S_+(A),\\
D\mid S_+(\Psi_F(A))
&\iff S_+(A)\equiv-e\pmod D,\\
S_+(\Psi_F(A))=mD
&\iff S_+(A)=(m-q)D-e.
\end{aligned}
\tag{OAC-R24.3}
```

**Proof.** If a point lies above a point of $A$, it either belongs to $F$
or remains in $M$ and hence in $A$. Thus $F\cup A$ is upper in $I$.
Conversely, removing $F$ from an upper $H\supseteq F$ leaves an upper filter
in $M$. These operations are inverse and preserve union and intersection.
Disjointness of $F$ and $A$ gives the mass identity and both equivalences.
$\square$

**Scope.** OAC-R24.1 retains exact Collatz weights, legal order and exposure
$E(I)>D$, but omits full-zero arithmetic. It does not refute positive
integer-parent descent. OAC-R24.3 translates an extension target; it supplies
no filter attaining it. In particular OAC-R16 decomposes a supplied exact
higher carry and is not an existence theorem for that carry. The same
translation applies to the upper interval of any supplied generated
union/intersection sublattice.

**Provenance.** CR08 FALC8/03 F5/F6, independently accepted by KITE7/07
D8-C and WOLF8/03 C4. Existing reviews and pruning disposition are linked
in the [CR08 closeout](../../../coordination/rounds/cr08/2026-09-30-cr08-LOP8-31-int.md).


## OAC-R25. Principal Multi-Leap First-Crossing Shapes

**Status: Proved.** Work on a coprime row in the common positive domain.
Let $I$ be a legal ideal and let $F=U_I(c)\subsetneq I$ be a principal upper
filter inclusion-minimal among upper filters of mass at least $D$. Assume

```math
S_+(F)=qD+e,\qquad q\in\mathbb Z_{\ge2},\qquad 0<e<D,
\qquad c=(a,b),\quad w=s_+(c)=2^\alpha3^\beta,
\quad \alpha=u+a-b-3,\quad\beta=b-1.
\tag{OAC-R25.1}
```

The complete list of possible shapes and necessary arithmetic is

```math
\begin{array}{c|c|c}
\text{shape}&\text{mass}&\text{additional condition}\\ \hline
\{c\}&qD+e=2^\alpha3^\beta&q\ge2\\
\{(a,b),(a,b-1)\}&2D+e=5\cdot2^\alpha3^{\beta-1}
&\beta\ge1,\quad 2e<D\\
\{(a-j,b):0\le j<R\}&2D+e=(2^R-1)2^{\alpha-R+1}3^\beta
&2\le R\le a,\quad\alpha\ge R-1,\quad(2^{R-1}-1)e<D.
\end{array}
\tag{OAC-R25.2}
```

In particular $q\ge3$ forces $F=\{c\}$. The second shape is the two-phase
ribbon; the third is a single temporal-column stack, whose length has no
uniform bound here.

**Proof.** OAC-R5's deletion argument gives

```math
S_+(F\setminus\{c\})<D,\qquad w>(q-1)D+e.
\tag{OAC-R25.3}
```

In reverse product order the immediate possible upper neighbors of $c$ are
$(a-1,b)$ of weight $w/2$ and $(a,b-1)$ of weight $2w/3$. Every more distant
point of $U_I(c)$ forces the intermediate points into $I$, because $I$ is an
ideal. For $q\ge3$ either neighbor alone exceeds the tail budget $D$.
Thus $F$ is a singleton.

For $q=2$, both neighbors together have mass $7w/6>D$, so at most one axis
can continue. Continuation in the $b$ direction for two steps contributes
$(2/3+4/9)w>D$; hence that direction gives at most the two-cell ribbon.
Its mass is $5w/3=2D+e$, and its tail $2w/3<D$ is equivalent to $2e<D$.
Continuation only in the $a$ direction is a stack with weights
$w,w/2,\ldots,w/2^{R-1}$. Summing them gives the third mass formula.
Its tail is $(2^{R-1}-1)(2D+e)/(2^R-1)$; comparison with $D$ gives
$(2^{R-1}-1)e<D$. Integrality of the top cell gives $\alpha\ge R-1$.
No off-axis cell can occur without both immediate neighbors. $\square$

**Scope.** These are necessary shape/arithmetic conditions on a supplied
principal first crossing, not assertions that every listed parameter choice
is legal or realized. The quotient $q$ here describes the core mass and is
not the return quotient in RR-R63/R64. No residual target attainment follows:
an exact neutral extension still requires
$(m-q)D-e\in S_+(\mathcal U(I\setminus F))$ by OAC-R24.

**Provenance.** QVR9A/07 F1.34, independently accepted by NOVA9/06;
[CR09 integration and retained boundaries](../../../coordination/rounds/cr09/2026-10-01-cr09-LOP8-17-int.md).

## OAC-R26. Clipped Residual Paths And Forced-Mass Certificates

**Status: Proved.** Let $P=\mathcal T_{u,z}^{\mathrm{cl}}$ on a coprime
row, let $M\subseteq P$ be a supplied legal ideal, and put $K=P\setminus M$.
For $c\in P$ define $U_M(c)=\{y\in M:c\preceq y\}$ and
$\kappa_M(c)=S_+(U_M(c))$. If $c\notin M$ these are empty and zero.
Then

```math
\kappa_M(c)=\kappa_P(c)-S_+(K\cap U_P(c)).
\tag{OAC-R26.1}
```

For a nonempty upper filter $A\subseteq M$ with minimal generators
$c_i=(a_i,b_i)$ ordered by $a_1<\cdots<a_k$, $b_1>\cdots>b_k$,
the join is $c_i\vee c_j=(\min(a_i,a_j),\min(b_i,b_j))$, and

```math
S_+(A)=\sum_{i=1}^k\kappa_M(c_i)
-\sum_{i=1}^{k-1}\kappa_M(c_i\vee c_{i+1}).
\tag{OAC-R26.2}
```

The empty filter has mass zero and uses no terms. For a supplied nonempty
generator antichain, (OAC-R26.2) verifies its mass with at most $2k-1$
clipped-cone values. The same identity in $P$ gives

```math
S_+(A)=\operatorname{Path}_P(K\cup A)-\operatorname{Path}_P(K),
\qquad \operatorname{Path}_P(\varnothing)=0,
\tag{OAC-R26.3}
```

where $\operatorname{Path}_P$ is the right side of (OAC-R26.2) using ambient
cones. If $M=I\setminus H$ for an upper filter $H$ in a legal parent $I$,
OAC-R24 identifies this with the residual target problem on that same parent.
Two residual targets must use the same $M$ and its boundary.

**Proof.** The disjoint split of $U_P(c)$ between $M$ and $K$ proves
(OAC-R26.1). For any fixed cell, the set of indices $i$ with $c_i\preceq x$
is an interval. If that interval has $h>0$ members, the first sum in
(OAC-R26.2) counts its weight $h$ times, and consecutive intersections count
it $h-1$ times. If the interval is empty both counts vanish. This proves
the path identity after summing weights. Since $K$ and $K\cup A$ are upper
in $P$, their mass difference proves (OAC-R26.3). $\square$

**Bound Result.** More generally let $M$ be any finite positively weighted
poset, $A$ an upper filter with prescribed mass $T$, and let $M_0\subseteq M$
have inherited order and weights. If $\mathcal C_{\rm req}\subseteq M_0$
is required to lie in $A$, define
$U_{M_0}(\mathcal C_{\rm req})=\{y\in M_0:\exists c\in\mathcal C_{\rm req},\ c\preceq y\}$.
Then

```math
U_{M_0}(\mathcal C_{\rm req})\subseteq A,\qquad
S_+\bigl(U_{M_0}(\mathcal C_{\rm req})\bigr)\le T.
\tag{OAC-R26.4}
```

Thus a forced mass $>T$ rejects the target. If $T<B$ is the available cap,
forced mass $\ge B$ suffices. Equality with the exact target requires $A$
to equal the charged set. The bound is uniform over unspecified completions
only when $M_0$, its inherited weights/order and the required membership hold
in every completion under consideration.

**Proof.** Upper closure gives the inclusion; positivity gives the mass bound.
No antichain or minimality assumption is needed. Count each cell in the union
once. Apply the bound separately to alternative branches; their mutually
exclusive forced memberships cannot be pooled. $\square$

**Scope.** Clipped-cone values themselves can depend on the whole residual
boundary. These formulas verify supplied witnesses and give sufficient
rejection certificates; they do not bound the effort to find a witness,
guarantee proper local boundary compression, or imply target attainment.
For the full ambient triangle every nonempty upper cone contains $(1,1)$,
so ambient intersection alone does not identify a smaller complement boundary.
Nor is maximal mass below a target equivalent to one-cell cover inequalities.
No such equivalence or compression assertion is imported here.

**Provenance.** SDP-R18e's path identity specialized in HERON9/06 C1/C2 and
VLT9A/05 C27; LOP8/16 G1 independently accepted by OTTR9. The
[CR09 integration receipt](../../../coordination/rounds/cr09/2026-10-01-cr09-LOP8-17-int.md)
records the restricted uptake of HERON's stronger wording and preserves
the earlier source reviews.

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
S_{+}(F)=D+e,
\qquad
e\in\mathbb Z_{>0},
\qquad
8\nmid e,
```

and, for $r\ge2$,

```math
0<e<\frac{D}{r-1}.
```

The OAC path uses at most $2r-1$ principal-cone tokens.  The exact unit
endpoint is absent.  Any full-zero descent must instead use an exact higher
skip $mD$ with $m\ge2$ and $m\not\equiv1\pmod8$.

On noncoprime rows, `SDN-R7a` additionally proves that a decoded reduced
target lifts only to the repeated reduced word. Thus a least-period survivor
must be a genuinely new cofactor decoding. `SDN-R7c` charges every such
symmetry-breaking profile a uniform transverse loss, while `SDN-R3b`
excludes every nonempty seam-only neutral subset. Mixed seam--interior
cancellation remains open.

The following statements are not proved here:

1. coprime ground and no-wrap rung-one extremal rigidity;
2. noncoprime order-atom rigidity on rungs zero and one;
3. exclusion of isolated or seam-inverted adjacent low-rung decoders;
4. higher-skip promotion or direct decoder exclusion from a positive first
   defect;
5. residual attainment or contradiction for the principal shapes classified
   in OAC-R25, and return or contradiction for nonprincipal defect transitions;
6. a bounded-corner resultant theorem beyond current scoped families;
7. a large-corner stability or exchange theorem; or
8. the noncoprime longitudinal/transverse compatibility theorem for a defect
   return.

The stronger assertion that every decoded noncoprime full-zero profile of
mass below $2D$ is sheet-periodic is only a sufficient conjectural target.
At rung one, mass below $2D$ does not imply no-wrap.

## 4. Source Map And Compact Bibliography

The only external logical imports enter through the cycle-facing coprime
support floor in OAC-R4. Exact editions, links, locators, and verification
dates are recorded in [`sources.md`](../references/sources.md).

| Key | Compact bibliography | Exact imported role |
|---|---|---|
| [OAC-S1](../references/sources.md) | Thomas Brox, “Collatz Cycles with Few Descents,” *Acta Arithmetica* 92(2) (2000), 181--188, doi:10.4064/aa-92-2-181-188. | Descent-source bound used through NDC-R10.8. |
| [OAC-S2](../references/sources.md) | Georges Rhin, “Approximants de Padé et mesures effectives d'irrationalité,” *Séminaire de Théorie des Nombres, Paris 1985--86*, Progress in Mathematics 71 (1987), 155--164, doi:10.1007/978-1-4757-4267-1_11. | Original attribution for the effective determinant estimate specialized by OAC-S3. |
| [OAC-S3](../references/sources.md) | John Simons and Benne M. M. de Weger, “Theoretical and Computational Bounds for $m$-Cycles of the $3n+1$ Problem,” *Acta Arithmetica* 117(1) (2005), 51--70, doi:10.4064/aa117-1-3. | Lemma 12 specialization yielding the CC-R11 lower bound for $D$. |
| [OAC-S4](../references/sources.md) | Christian Hercher, “There Are No Collatz $m$-Cycles with $m\le91$,” *Journal of Integer Sequences* 26 (2023), Article 23.3.5. | Corollary 29 odd-member lower bound used through IA-R9.0. |
| [OAC-S5](../references/sources.md) | David Bařina, “Improved Verification Limit for the Convergence of the Collatz Conjecture,” *Journal of Supercomputing* 81 (2025), Article 810, doi:10.1007/s11227-025-07337-0. | Table 10 verification below $2^{71}$ used with OAC-S4. |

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
| OAC-R7a | Direct algebraic rewrite from $s_{+}(a,b)$ and mechanical-depth calculus |
| OAC-R7b | Direct finite-poset cover classification on the OAC-R7 minimizer |
| OAC-R8 | Direct cyclic-transfer estimate and integral zero-gap recurrence; polynomial form imports CC-R11 |
| OAC-R9 | OAC-R8 plus the existing SDP-R18k/SDN-R7f comparable-rung corridor and cycle-scale imports |
| OAC-R10 | Direct dyadic-leading-term argument and OAC-R4 no-wrap separation |
| OAC-R11 | OAC-R8, the exact comparable filter-generator criterion, and the SDP-R18k/SDN-R7f carry corridor |
| OAC-R12 | SDN-R5 sorted minimum layer, SDN-R7e rung cofactor identity, and OAC-R4.1 no-wrap exposure |
| OAC-R13 | NDC-R7.4--NDC-R7.6 row strip plus direct three-cell OAC convexity and residue proof |
| OAC-R14 | OAC-R13 seam cells, direct residue table, binary divisibility filtration, and decoded-rung window |
| OAC-R15 | OAC-R2 mass ladder, OAC-R5 inclusion minimality, and direct discrete corner counting |
| OAC-R16 | OAC-R5 at the shifted threshold and OAC-R13 unit-carry obstruction |
| OAC-R17 | OAC-R3 normalized column expansion, OAC-R2 rung ladder, SDP-R18l support floor, OAC-R4.3 no-wrap bound, and CCA-R11.1 record row |
| OAC-R18 | SDP-R18g.10 root ladder, OAC column containment, physical prefix counts, and the finite parity-cylinder theorem R1 |
| OAC-R19 | [IA 16 open-return audit](../../../archive/intake-through-2026-09-09/IA16-open-return-audit.md); TFT-R6.2, the positive endpoint-difference identity, OAC-R4/OAC-R7, AOP-R8, and the complete SDP-R18l cycle-facing imports |
| OAC-R20 | [IA 16 open-return audit](../../../archive/intake-through-2026-09-09/IA16-open-return-audit.md); direct finite-antichain construction and parity |
| OAC-R21 | Exact legal bridge/ideal/mass construction and exhaustive bottom-subset certificate |
| OAC-R22 | CCA-R11.1, OAC-R19.9/OAC-R19.12--OAC-R19.14, and directed MPFR arithmetic |
| OAC-R23 | TB-R8.2--TB-R8.3, direct monotonic threshold algebra, and directed MPFR arithmetic |
| OAC-R24 | OAC-R21 explicit ideal, legal upper-filter interval isomorphism; FALC F5/F6 independently accepted by KITE7/07 and WOLF8/03 |
| OAC-R25 | OAC-R5 deletion inequality and exact neighboring weights; QVR9A/07 F1.34, accepted by NOVA9/06 |
| OAC-R26 | SDP-R18e ordered path identity, OAC-R24 residual translation, HERON/VLT clipped cones; LOP8/16 G1 forced upper-closure mass bound |

The cycle-facing coprime clause of OAC-R4 transitively uses Brox's descent
bound, the Rhin/Simons--de Weger determinant estimate, Hercher's odd-member
bound, and Bařina's verified basin. Complete bibliographic data, exact
locators, lawful full-text records, and the local translation are in
[`sources.md`](../references/sources.md). No external source is used for OAC-R1--OAC-R3
or OAC-R5.
