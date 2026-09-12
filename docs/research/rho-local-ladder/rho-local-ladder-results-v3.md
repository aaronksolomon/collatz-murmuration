# $\rho$ Local Ladder Results v3

Notation repair (2026-07-17): the odd-step zero-gap word is written
$\boldsymbol\gamma=(\gamma_i)_i$, and its minimum rooted numerator is
$\rho_{\min}([\boldsymbol\gamma])$. Earlier RLL work notes and archived result
citations use $g=(g_i)_i$ and $R(g)$ for the same objects. The symbols $g_j$
and $R_j$ are reserved for the closure gap and cylinder residue.
The local-ladder shifted numerator is now
$\widetilde F_i=F_i-3^{u-1}$; earlier RLL sources use $A_i$ for this quantity,
but $A_i$ is reserved in current IA notation for the mechanical rooted
numerator.

Date: 2026-07-14  
Active work ledger: [`rho-ll-work.md`](./rho-ll-work.md)

Namespace: canonical external result codes are `RLL-R1`--`RLL-R33` and
`RLL-F1`--`RLL-F6`.  The former bare codes `R*` and `F*` remain legacy
aliases for historical packets, ledgers, and snapshots.  Here `F*` is the
file's legacy falsified-claim family; any future status-code normalization is
a separate migration.

Historical work and result ledgers:
[`../rho-cascade/rho-monodromy-work.md`](../rho-cascade/rho-monodromy-work.md),
[`rho-local-ladder-results.md`](./rho-local-ladder-results.md) and
[`rho-local-ladder-results-v2.md`](./rho-local-ladder-results-v2.md)

This document is the standalone theorem-facing result file for the $\rho$
local-ladder (RLL) program.  It collects the relevant proved identities,
closed subcases, conditional reductions, falsified routes, computational
evidence, and open targets from the two earlier result files, the completed
monodromy ledger, and the active RLL work ledger.

RLL is a structural layer inside the larger Integer Admissibility (IA)
program.  Its fixed-row comparisons help describe the extremal, return, and
gluing structure of words that could remain admissible after the earlier IA
filters.  It is not an immediate integer-cycle exclusion theorem, and an RLL
ladder is not intended to be a path through words all satisfying
$D\mid\rho$.  Divisibility, parity-cylinder supply, and integer closure remain
conditions on the original IA candidate.  The canonical placement is
[`../integer-admissibility/integer-admissibility-directions.md`](../integer-admissibility/directions/integer-admissibility-directions.md),
and the current RLL strategy is
[`rho-ll-directions.md`](./rho-ll-directions.md).

The main local-ladder statement is **not proved**.  In particular, the exact
monodromy reduction does not by itself prove positivity of the remaining
forcing inequality.  Results below are labeled individually so that a proved
coordinate identity is not confused with an open sign or classification
claim.

## 1. Problem And Scope

The accelerated one-division Collatz branches are

```math
T_0(x)=\frac{x}{2},
\qquad
T_1(x)=\frac{3x+1}{2}.
```

For a rooted binary word $w$ of length $n$ with $u$ one-bits,

```math
T_w(x)=\frac{3^u x+\rho(w)}{2^n}.
```

Set

```math
z=n-u,
\qquad
D=2^n-3^u,
\qquad
\Lambda_{n,u}=\frac{2^n}{3^u}.
```

The RLL program works in the positive-denominator regime

```math
D>0
\quad\Longleftrightarrow\quad
\Lambda_{n,u}>1.
```

A cyclic word with $u$ one-bits is encoded by its zero-gap word

```math
\boldsymbol\gamma=(\gamma_0,\ldots,\gamma_{u-1}),
\qquad
\gamma_i\in\mathbb Z_{\ge0},
\qquad
\sum_i \gamma_i=z,
```

where $\gamma_i$ is the number of zero-bits after the $i$-th one.  Rotations are
distinct rooted presentations of the same necklace.  Define

```math
P_i(t)=\sum_{h=0}^{t-1}\gamma_{i+h},
\qquad
F_i(\boldsymbol\gamma)=\sum_{t=0}^{u-1}2^{t+P_i(t)}3^{u-1-t},
```

with cyclic indices, and set

```math
\rho_{\min}([\boldsymbol\gamma])=\min_iF_i(\boldsymbol\gamma),
\qquad
B=3^{u-1},
\qquad
\widetilde F_i=F_i-B.
```

The centered gap walk is

```math
S_0=0,
\qquad
S_{k+1}=S_k+\gamma_k-\frac zu.
```

### Main RLL conjecture

Let $\boldsymbol\gamma$ be a primitive, mixed, nonbalanced cyclic gap word in a row with
$D>0$.  Then there is an index $q$ with $\gamma_q>0$ such that the oriented unit
transfer

```math
\gamma_q\mapsto \gamma_q-1,
\qquad
\gamma_{q-1}\mapsto \gamma_{q-1}+1
```

strictly increases $\rho_{\min}([\boldsymbol\gamma])$.

**Status:** Open.  The global maximizer, the exact local-transfer criterion,
coprime and zero-free cases, the terminal-full $N=2$ case, and the known
$N=4$ exceptional family are proved.  General mixed zero-return repayment is
not closed.

### Why this is a local statement

The balanced mechanical necklace is the global maximizer of $R$ in each row.
The RLL conjecture asks for a monotone one-unit ascent from every other
primitive necklace.  It is a statement about fixed-row $\rho_{\min}$
geometry; by itself it is not a Collatz cycle-exclusion theorem and does not
supply the integer divisibility condition $D\mid\rho(w)$.

### Role inside the IA program

The intended interface is

```math
\text{original potential IA word}
\longrightarrow
\text{AB-relative floor / near-equality classification}
\longrightarrow
\text{return, contact, or affine family}
\longrightarrow
\text{RLL comparison and rigidity results}.
```

The transfer in RLL-R3 is a comparison operation on the fixed-row word space.
There is no claim that applying it to a divisible word produces another
divisible word.  What IA imports from RLL is structural information about the
candidate's location and neighboring comparison geometry, together with
proved closure modules for families identified by the IA entrance theorem.

### Status vocabulary

- **Proved:** the stated claim follows algebraically from the displayed
  hypotheses.
- **Conditional reduction:** the algebra is proved, but a named hypothesis or
  subsequent inequality remains open.
- **Closed subcase:** the local-ladder inequality is proved for the stated
  family.
- **Empirical:** verified only on the cited audited data.
- **Conjectural / open:** a live theorem target.
- **Falsified:** ruled out by an exact counterexample or audited computation.

## 2. Foundational Fixed-Row Results

### RLL-R1 — Rooted $\rho$ Formula And Adjacent-Root Recurrence

For the binary word represented by $\boldsymbol\gamma$, rooted at its $i$-th one-bit,

```math
F_i(\boldsymbol\gamma)=\rho_i(w).
```

The rooted values obey

```math
2^{\gamma_i+1}F_{i+1}=3F_i+D.
```

Equivalently, for

```math
X_i=\frac{F_i}{D},
```

one has

```math
2^{\gamma_i+1}X_{i+1}=3X_i+1.
```

**Proof.**  From root $i$, the $t$-th one-bit occurs at position
$t+P_i(t)$, which gives the displayed positional sum for $\rho_i$.  Moving
the first one-bit and its following $\gamma_i$ zeros from the front to the cyclic
end and collecting powers of $2$ and $3$ gives the adjacent-root recurrence.
Division by $D$ gives the normalized form.

**Status:** Proved.  This combines historical RLL-1 and RLL-2.

### RLL-R2 — Balanced Mechanical Necklace Is The Global Endpoint

If $r\in\arg\max S$, then for $1\le t<u$,

```math
P_r(t)\le\left\lfloor\frac{tz}{u}\right\rfloor.
```

Consequently,

```math
\rho_{\min}([\boldsymbol\gamma])
\le
\sum_{t=0}^{u-1}
2^{t+\lfloor tz/u\rfloor}3^{u-1-t},
```

and the lower-mechanical balanced necklace attains equality.

**Proof.**  The identity

```math
P_r(t)=\frac{tz}{u}+S_{r+t}-S_r
```

and maximality of $S_r$ give the prefix bound.  The rooted sum $F_r$ is
increasing in every prefix sum.  The mechanical word realizes all the floor
prefixes simultaneously.

**Status:** Proved.  Historical RLL-3.

### RLL-R3 — Exact Oriented-Transfer Criterion

Suppose $\gamma_q>0$, and let $\boldsymbol\gamma'$ be obtained by moving one zero from after the
$q$-th one to before it:

```math
\gamma_q\mapsto \gamma_q-1,
\qquad
\gamma_{q-1}\mapsto \gamma_{q-1}+1.
```

Then

```math
F_q(\boldsymbol\gamma')=B+\frac{F_q(\boldsymbol\gamma)-B}{2},
```

while every other rooted value strictly increases.  Therefore

```math
\rho_{\min}([\boldsymbol\gamma'])>\rho_{\min}([\boldsymbol\gamma])
\quad\Longleftrightarrow\quad
\widetilde F_q>2\min_i\widetilde F_i.
```

If $q\in\arg\min S$ in a nontrivial row, then $\gamma_q>0$.

**Proof.**  At root $q$, the transfer shifts every noninitial one-position
left by one and halves $F_q-B$.  At every other root it shifts a one-bit to a
strictly more valuable position.  The minimum therefore rises exactly when
the new value at $q$ remains above the old minimum.  Finally,
$S_{q+1}-S_q=\gamma_q-z/u\ge0$ and integrality imply $\gamma_q\ge1$.

**Status:** Proved.  Historical RLL-4 and RLL-5.

### RLL-R4 — Extremal-Pair Slack Identity

Choose the plateau-optimized extremal pair

```math
q\in\arg\max_{S_i=\min S}\widetilde F_i,
\qquad
r\in\arg\min_{S_i=\max S}\widetilde F_i.
```

Define

```math
\Delta_t=P_q(t)-P_r(t),
\qquad
W_t=2^t3^{u-1-t}2^{P_r(t)}.
```

Then $\Delta_t\ge0$ and

```math
\boxed{
\widetilde F_q-2\widetilde F_r
=
\sum_{t=1}^{u-1}W_t(2^{\Delta_t}-2).
}
```

Thus $\Delta_t=0$ creates debt, $\Delta_t=1$ is neutral, and
$\Delta_t\ge2$ creates surplus.

**Proof.**  Extremality of $q$ and $r$ gives
$P_q(t)\ge\lceil tz/u\rceil$ and
$P_r(t)\le\lfloor tz/u\rfloor$, hence $\Delta_t\ge0$.  Expand $\widetilde F_q$ and
$\widetilde F_r$, substitute $P_q(t)=P_r(t)+\Delta_t$, and factor out $W_t$.

**Status:** Proved.  Historical RLL-6.

### RLL-R5 — Zero-Free And Coprime Rows Close

If

```math
\Delta_t\ge1
\qquad(1\le t<u),
```

then every nonbalanced word satisfies

```math
\widetilde F_q-2\widetilde F_r>0.
```

In particular, this holds whenever $\gcd(u,z)=1$.

**Proof.**  Under the zero-free hypothesis every summand in RLL-R4 is
nonnegative.  Equality would force $\Delta_t=1$ for every $t$, which is the
tight balanced corridor.  In a coprime row, $tz/u$ is nonintegral for
$1\le t<u$, so the extremal prefix bounds differ by at least one and give
$\Delta_t\ge1$.

**Status:** Closed subcase.  Historical RLL-7 and RLL-8.

### RLL-R6 — Primitive-Root Descent

If a cyclic gap word is an exact repetition $\boldsymbol\gamma=v^k$ with $k>1$, then its
primitive root belongs to the lower row

```math
\left(\frac uk,\frac zk\right).
```

The centered walk, rooted profile, and zero-return structure of $\boldsymbol\gamma$ are
periodic lifts of the corresponding objects for $v$.

**Proof.**  Decompose each prefix into complete copies of $v$ plus a residual
prefix.  Rooted sums then factor into a geometric lift of the lower-row
profile, and every cyclic structure repeats with the quotient period.

**Status:** Proved structural reduction.  Imprimitive words are not new
primitive cases in the higher row.  Historical RLL-9.

## 3. Mixed Zero-Return Coordinates

The remaining hard case has both zero returns $\Delta_t=0$ and active sites
$\Delta_t\ge2$.

### RLL-R7 — Exact Zero-Return Block Ledger

Let

```math
0=a_0<a_1<\cdots<a_{\ell-1}<u,
\qquad
a_\ell=u
```

be the zero-return phases.  For

```math
I_j=\{a_j+1,\ldots,a_{j+1}-1\},
```

define

```math
C_j
=
\sum_{t\in I_j}W_t(2^{\Delta_t}-2)
-\mathbf 1_{j\ge1}W_{a_j}.
```

Then

```math
\widetilde F_q-2\widetilde F_r=\sum_{j=0}^{\ell-1}C_j.
```

Equivalently, if

```math
\widehat W_{j,s}=\frac{W_{a_j+s}}{W_{a_j}},
\qquad
E_j=\sum_{s=1}^{a_{j+1}-a_j-1}
\widehat W_{j,s}(2^{\Delta_{a_j+s}}-2),
```

then

```math
C_j=W_{a_j}(E_j-\mathbf 1_{j\ge1}).
```

**Proof.**  Partition the exact sum in RLL-R4 into the open intervals between
successive zero returns and assign each noninitial zero-return debt to the
block that follows it.

**Status:** Proved identity.  Individual $C_j$ need not be positive;
pointwise block repayment is falsified.  Historical RLL-10.

### RLL-R8 — Shifted Returns And Barycentric Transport

If $a$ is a zero return, then $(q+a,r+a)$ is again a simultaneous extremal
pair and plateau optimization gives

```math
\widetilde F_{q+a}\le \widetilde F_q,
\qquad
\widetilde F_{r+a}\ge \widetilde F_r.
```

Set

```math
Z_t=W_t(2^{\Delta_t}-1),
\qquad
T_Z=\sum_{t=1}^{u-1}Z_t,
\qquad
F_Z(a)=\sum_{t<a}Z_t.
```

Then every nontrivial zero return satisfies

```math
\boxed{
F_Z(a)
\le
\frac{\Lambda_{n,u}^{a/u}-1}{\Lambda_{n,u}-1}T_Z.
}
```

Equivalently, the barycentric slack

```math
\sigma_a
=
\frac{\Lambda_{n,u}^{a/u}-1}{\Lambda_{n,u}-1}T_Z-F_Z(a)
```

is nonnegative.

**Proof.**  Rotate the rooted $A$-sum by $a$.  With
$\eta=\Lambda_{n,u}^{-a/u}$, the wrapped terms acquire one factor of
$\Lambda_{n,u}$:

```math
A_{i+a}=\eta\bigl(U_i(a)+\Lambda_{n,u}(B+L_i(a))\bigr),
\qquad i\in\{q,r\}.
```

Subtract the two plateau inequalities.  The endpoint terms cancel because
$\Delta_a=0$, leaving

```math
(1-\Lambda_{n,u}^{-a/u})\sum_{t>a}Z_t
\ge
(\Lambda_{n,u}^{1-a/u}-1)\sum_{t<a}Z_t,
```

which rearranges to the stated bound.

**Status:** Proved.  Historical RLL-11 through RLL-13.

### RLL-R9 — Barrier Coordinates And Support-Level Sufficient Criterion

Define the distances above and below the two extremal plateaus by

```math
h_t=S_{q+t}-S_q,
\qquad
k_t=S_r-S_{r+t}.
```

Then $\Delta_t=h_t+k_t$ and

```math
\frac{\widetilde F_q-2\widetilde F_r}{B}
=
\sum_{t=1}^{u-1}
\Lambda_{n,u}^{t/u}
\left(2^{h_t}-2^{1-k_t}\right).
```

Writing $\theta=\Lambda_{n,u}^{1/u}$, the support inequality

```math
\sum_{\Delta_t\ge2}\theta^t
>
2\sum_{\Delta_t=0,\ 0<t<u}\theta^t
```

is sufficient for $\widetilde F_q-2\widetilde F_r>0$.

**Proof.**  Substitute
$P_q(t)=tz/u+h_t$ and $P_r(t)=tz/u-k_t$ in RLL-R4.  On every active site,
$Z_t\ge(3/4)B\theta^t$; the displayed support inequality makes this active
mass exceed the total zero-return debt.

**Status:** Proved sufficient criterion.  It is not necessary and is not a
universal theorem.  Historical RLL-14 through RLL-16.

### RLL-R10 — Corridor-Defect And Binary-Endpoint Forms

Define

```math
C_t=\mathbf 1_{\Delta_t>0},
\qquad
E_t=\Delta_t-C_t.
```

Then $E_t\ge0$, and with cyclic differences

```math
c_t=C_{t+1}-C_t,
\qquad
e_t=E_{t+1}-E_t,
```

one has

```math
\gamma_i-\gamma_{i+\tau}=c_{i-q}+e_{i-q},
\qquad
\tau=r-q\pmod u.
```

If $E_t\in\{0,1\}$ and its active intervals are $[b_\alpha,c_\alpha)$,
then

```math
\sum_{E_t\ge1}\theta^t
=
\frac{1}{\theta-1}
\sum_\alpha(\theta^{c_\alpha}-\theta^{b_\alpha}).
```

Thus the support-level sufficient condition becomes

```math
\sum_\alpha(\theta^{c_\alpha}-\theta^{b_\alpha})
>
2(\theta-1)\sum_{j=1}^{\ell-1}\theta^{a_j}.
```

**Proof.**  Take cyclic differences of $\Delta=C+E$ and use
$\Delta_{t+1}-\Delta_t=\gamma_{q+t}-\gamma_{r+t}$.  The endpoint formula is the
geometric sum over each active interval.

**Status:** The coordinate identities are proved.  The universal endpoint
inequality is open and, as a support-only route, cannot cover every primitive
case.  Historical RLL-17 and RLL-18.

## 4. Terminal-Full Return Geometry

The **terminal-full all-active** subfamily has

```math
\Delta_t\in\{0,2\},
```

with value $2$ throughout every nonempty open zero-return corridor.

Let

```math
m=\gcd(u,\tau),
\qquad
u=mN,
\qquad
\tau=md,
\qquad
\gcd(d,N)=1.
```

The $\tau$-orbits are the residue columns modulo $m$.

### RLL-R11 — Terminal-Full Cohomology And Plateau Filter

In terminal-full form,

```math
\gamma_i-\gamma_{i+\tau}=2c_{i-q}.
```

All solutions have orbit-constant freedom

```math
\gamma_i=\gamma_i^{(0)}+K_{i\bmod m}.
```

Legal choices of $K$ must preserve the simultaneous zero-return equalities
and the plateau barriers:

```math
S_{q+a_j}=S_q,
\qquad
S_{r+a_j}=S_r,
\qquad
S_i\ge S_q,
\qquad
S_i\le S_r.
```

These are affine-linear constraints in $K$.

**Proof.**  Terminal-full means $E=C$, so the corridor equation in RLL-R10 gives
$\gamma_i-\gamma_{i+\tau}=2c_{i-q}$.  Integrating this cyclic difference equation
leaves one additive constant on each $\tau$-orbit.  Every walk difference is
affine-linear in these constants.

**Status:** Proved reduction.  Primitive or positive-multiplier filtering
alone is insufficient; plateau realizability is essential.  Historical
RLL-19 and RLL-20.

### RLL-R12 — Return-Equality Matrix

For a zero return $a$ and $x\in\{q,r\}$, the equality
$S_{x+a}=S_x$ becomes

```math
\sum_{s=0}^{m-1}
\left(
N_s(x,x+a)-\frac{a}{m}
\right)K_s
=
-\left(S^{(0)}_{x+a}-S^{(0)}_x\right),
```

where $N_s(x,x+a)$ counts indices in $[x,x+a)$ belonging to residue column
$s$.  Writing $a=hm+s'$ with $0\le s'<m$, the coefficient row is the
centered cyclic-interval indicator

```math
\mathbf 1_{\{s\in I_m(x,s')\}}-\frac{s'}{m}.
```

The $q$- and $r$-rows for the same zero return coincide.

**Proof.**  Substitute the orbit-constant form of $\boldsymbol\gamma$ and
$z=z_0+N\sum_sK_s$ into

```math
S_{x+a}-S_x
=
\sum_{i=x}^{x+a-1}\gamma_i-\frac au z.
```

Translation by $\tau$ preserves residue columns, and $\Delta_a=0$ makes the
two right-hand sides equal.

**Status:** Proved linear reduction.  Historical RLL-21.

### RLL-R13 — Orbitwise Defect Conservation, Residue Coverage, And Rank

Translate so $q=0$ and $r=\tau$, and write

```math
H=S_\tau-S_0.
```

Then

```math
\Delta_a=H+S_a-S_{a+\tau}.
```

For every $\tau$-orbit

```math
\Gamma_s=\{s+k\tau:0\le k<N\},
```

one has

```math
\boxed{
\sum_{a\in\Gamma_s}\Delta_a=NH.
}
```

Hence every column contains the same number of positive phases.  Because
$\Delta_0=0$, every column contains a zero return.  The return-equality matrix
therefore has rank $m-1$, with kernel equal to the all-ones line.

**Proof.**  Sum $H+S_a-S_{a+\tau}$ around a $\tau$-orbit; the $S$-terms
cancel.  Since $\Delta_a\in\{0,2\}$, the number of $2$'s is $NH/2$ in every
column.  Residue coverage supplies every centered cyclic-interval row, which
spans the codimension-one zero-sum subspace.

**Status:** Proved in the terminal-full all-active subfamily.  Historical
RLL-22 and v2 Result 5.

### RLL-R14 — Zero-Transversal Stabilizer Descent

Let the genuine simultaneous-return transversal be

```math
Z=
\{a:S_a=S_0,\ S_{a+\tau}=S_\tau\}.
```

In terminal-full form,

```math
\Delta_a=2(1-\mathbf 1_Z(a)),
```

and therefore

```math
\gamma_a-\gamma_{a+\tau}
=
2\bigl(\mathbf 1_Z(a)-\mathbf 1_Z(a+1)\bigr).
```

If $Z+p=Z$ for some $0<p<u$, then

```math
\gamma_{a+p}=\gamma_a
\qquad\text{for every }a.
```

Thus $\boldsymbol\gamma$ is imprimitive.

**Proof.**  Stabilizer invariance makes
$h_a=\gamma_{a+p}-\gamma_a$ constant on each $\tau$-orbit.  Translation by $p$ also
preserves all simultaneous-return equalities, so the vector of orbit
constants lies in the return-matrix kernel.  RLL-R13 makes this the all-ones
line.  Summing $h_a$ around the word forces the common constant to be zero.

**Status:** Proved.  A stabilizer is a sufficient descent mechanism; its
existence is not universal.  Historical RLL-25 and RLL-27; v2 Result 6.

### RLL-R15 — Long-Orbit Baseline Coordinates

In the one-zero-per-column long-orbit normal form, assume

```math
N>2,
\qquad
H=2-\frac2N,
\qquad
h=\frac2N.
```

If $\zeta_s$ is the zero-return phase in column $s$, the column walk has the
form

```math
S_{s+k\tau}=B_s+hL(k-\zeta_s),
```

where $B_s$ is its floor and $L$ is the common sawtooth ladder.  There are
integers $n_s$ such that

```math
B_{s+1}-B_s
=
h\left(n_s-\frac{z}{2m}\right),
\qquad
\sum_sn_s=\frac z2.
```

If $B_s$ is constant, then

```math
z=2mt
```

for an integer $t$, and the row reduces to

```math
u=mN,
\qquad
z=2mt,
\qquad
2^{N+2t}>3^N.
```

If $B$ is nonconstant and $v=z/2$, then with

```math
m'=\frac{m}{\gcd(m,v)},
```

one has

```math
\operatorname{range}(B)\ge\frac{h}{m'}.
```

In particular, $m\mid z/2$ implies the stronger overshoot bound
$\operatorname{range}(B)\ge h$.

**Proof.**  Divide adjacent column-floor differences by $h$; the unit-step
equation makes the result integral and cyclic summation gives the mass
identity.  Constant floors force $n_s=z/(2m)$.  Otherwise the normalized
floor walk lies on the lattice $(1/m')\mathbb Z$.

**Status:** Conditional reduction in the stated long-orbit normal form.  The
fractional-center narrow-strip case remains open.  Historical RLL-23 and
RLL-26.

### RLL-R16 — Ordinary Translation Is A Skew/Carry Action

Write every phase uniquely as $i=s+k\tau$ with
$0\le s<m$, $0\le k<N$.  For an ordinary translation

```math
p=a+mq,
\qquad
0\le a<m,
```

the orbit coordinates transform as

```math
(s,k)
\longmapsto
\left(
s+a\bmod m,
k+b_s\bmod N
\right),
```

where

```math
b_s
=
\left(q+\left\lfloor\frac{s+a}{m}\right\rfloor\right)d^{-1}
\pmod N.
```

**Proof.**  Expand $s+a$ into its residue modulo $m$ and its wrap carry, then
convert the resulting multiple of $m$ to a multiple of $\tau=md$ modulo
$u=mN$.

**Status:** Proved coordinate action.  A raw constant shift in product
coordinates is not the correct form of ordinary periodicity.  Historical
RLL-24.

### RLL-R17 — Constant-Baseline Two-Level Columns

In the constant-baseline branch with $z=2mt$, every column has the form

```math
\gamma_{s+k\tau}=K_s+2\mathbf 1_{I_s}(k),
```

where $I_s\subseteq\mathbb Z/N\mathbb Z$ is a cyclic interval of length
$\ell_s$, and

```math
NK_s+2\ell_s=2t.
```

On the locus $t=N-1$:

- if $N$ is odd, every column is
  $(K_s,\ell_s)=(0,N-1)$;
- if $N=2M$ is even, every column is either

```math
A_N=(0,N-1)
```

or

```math
B_N=\left(1,\frac N2-1\right).
```

**Proof.**  The reconstruction in RLL-R14 has one $+2$ event and one $-2$
event per column; integrating gives a low level plus one high cyclic
interval.  Summing the column gives $NK_s+2\ell_s=2t$.  At $t=N-1$, solve
$N\mid2(N-1-\ell_s)$ in the ranges $K_s\ge0$ and
$0\le\ell_s<N$.

**Status:** Proved in the terminal-full constant-baseline normal form.
Historical RLL-28 and RLL-29.

### RLL-R18 — Signed Events: Odd Closure And Even Antipodal Reduction

Let $z_s=s+\zeta_s\tau$ be the zero return in column $s$.  Keeping the
residue-wrap carry, define the signed event displacement $r_s\pmod N$.  Then

```math
\sum_sr_s\equiv-d^{-1}\pmod N,
```

and on $t=N-1$ the simultaneous-return condition gives

```math
N\mid2(1+mdr_s).
```

For odd $N>2$, all columns must have one common orientation.  This gives a
nontrivial translation stabilizer of $Z$, so RLL-R14 implies that $\boldsymbol\gamma$ is
imprimitive.

For even $N=2M\ge6$, after a possible reversal the ordinary zero-return
steps reduce to

```math
\delta_s\in\left\{p,p+\frac u2\right\}.
```

**Proof.**  The carry-corrected column transition yields the local
congruence.  For odd $N$, invert $2$ and observe that both orientations would
force $md\equiv1$ and $md\equiv-1\pmod N$.  For even $N=2M\ge6$, reduction
modulo $M$ similarly forces one sign class and leaves only the antipodal
choice.

**Status:** Odd $N>2$ closed by imprimitive descent.  Even $N\ge6$ is reduced
to an open binary antipodal-step problem.  Historical RLL-30 and RLL-31.

## 5. Closed Terminal-Full Low-Order Families

### RLL-R19 — Terminal-Full $N=2$ Pair-Mass Rigidity

Let

```math
u=2m,
\qquad
\tau=m,
\qquad
H=1,
\qquad
\Delta_t\in\{0,2\}.
```

Write

```math
z_t=\mathbf 1_{\{\Delta_t=0\}},
\qquad
z_{t+m}=1-z_t,
```

and define

```math
p_t=\frac{\gamma_t+\gamma_{t+m}}2.
```

Every plateau-realizable solution satisfies

```math
\boxed{p_t=1\quad\text{for every }t,}
```

and hence

```math
\gamma_i=1+z_i-z_{i+1}.
```

**Proof.**  The uniform profile $p_t=1$ realizes the prescribed simultaneous
returns.  Any other realization differs by an orbit-constant vector
$a_t=p_t-1$ lying in the return-matrix kernel.  By RLL-R13 this vector is
constant, and $\sum_ta_t=0$ makes it zero.

**Status:** Proved under the terminal-full $N=2$ simultaneous-return
hypotheses.  Historical RLL-32.

### RLL-R20 — Exact Weighted-Phase Closure For $N=2$

For the realization in RLL-R19, define

```math
Y_i=2^{-z_i}X_i.
```

Then

```math
4Y_{i+1}=3Y_i+2^{-z_i},
```

and antiperiodicity gives the exact half-turn reflection

```math
\boxed{Y_{i+m}=\frac32-Y_i.}
```

If

```math
M=\max_{z_i=1}Y_i,
```

then $M\ge11/14$, and for the plateau-optimized antipodal pair

```math
\widetilde F_q-2\widetilde F_r
\ge
\frac D7+B
>0.
```

**Proof.**  The conjugated recurrence follows from RLL-R1 and
$\gamma_i=1+z_i-z_{i+1}$.  Compose over a half-turn and use
$z_{i+m}=1-z_i$ to obtain the reflection.  At a cyclic $0\to1$ boundary,
both phase-$1$ values are at most $M$, so

```math
M\ge\frac34\left(\frac32-M\right)+\frac14=\frac{11}{14}.
```

Finally,

```math
\widetilde F_q-2\widetilde F_r=D(4M-3)+B.
```

**Status:** Closed subcase.  This proof retains height information and works
even when support-level geometric dominance fails.  Historical RLL-33 and v2
Result 15.

### RLL-R21 — Known $N=4$ Exceptional Family Closes

For the representative

```math
\boldsymbol\gamma=(0,2,1,2,2,1,2,2,1,2,0,3),
```

one has

```math
u=12,
\qquad
z=18,
\qquad
\tau=9,
\qquad
q=11,
\qquad
r=8.
```

Direct exact evaluation gives

```math
\boxed{
X_q-2X_r=\frac{353725}{770431}>0,
}
```

and therefore

```math
\widetilde F_q-2\widetilde F_r
=
D\frac{353725}{770431}+B
>0.
```

In the integer normalization of this word,

```math
\widetilde F_q-2\widetilde F_r=492916072.
```

**Proof.**  The column-floor affine system below has two exact half-orbit
centers.  Substitution of the exact fixed-point coordinates gives the stated
rational separation.  Equivalently, the scalar Green calculation reconstructs
the same value.

For the optimized presentation, the immediate predecessor translation also
has the exact surplus

```math
C_{j-1}-C_j
=
-\frac{3904625}{16777216}
+\frac{3878381}{16777216}\sqrt2
>0,
```

whose sign follows from

```math
2\cdot3878381^2-3904625^2
=
23\cdot90679\cdot7114241
>0.
```

**Status:** Closed for the known primitive $N=4$ exceptional family and its
audited presentations.  This is not a classification theorem saying that no
other $N=4$ family exists.  Historical RLL-36, v2 Result 16, and monodromy
Entries 2–3.

## 6. Affine Monodromy And Green Reduction

These are the current theorem-facing coordinates for the unresolved
terminal-full branch.

### RLL-R22 — General Affine Conjugation

Suppose

```math
\gamma_i=b_i+h_i-h_{i+1}.
```

With

```math
Y_i=2^{-h_i}X_i,
```

the adjacent-root recurrence becomes

```math
\boxed{
Y_{i+1}
=
\frac{3}{2^{b_i+1}}Y_i
+
\frac{2^{-h_i}}{2^{b_i+1}}.
}
```

For a segment of length $L$,

```math
Y_{i+L}=A[i,L]Y_i+C[i,L],
\qquad
A[i,L]
=
\frac{3^L}{2^{L+\sum_{t=0}^{L-1}b_{i+t}}}.
```

**Proof.**  Substitute $X_i=2^{h_i}Y_i$ and the coboundary decomposition of
$\gamma_i$ into RLL-R1.  Segment composition multiplies the one-step slopes.

**Status:** Proved identity.  Historical RLL-34 and v2 Result 7.

### RLL-R23 — Column-Floor Baseline

For each residue column define

```math
\beta_s=\min_{0\le k<N}S_{s+k\tau}.
```

Set

```math
H_i=S_i-\beta_{i\bmod m},
\qquad
h_i=\max H-H_i,
```

and

```math
b_i
=
\frac zu
+\beta_{i+1\bmod m}
-\beta_{i\bmod m}.
```

Then

```math
\gamma_i=b_i+h_i-h_{i+1},
```

and $b_i$ is $m$-periodic.

**Proof.**  Subtract consecutive centered-walk equations and insert the two
column floors.  Periodicity follows because the floor depends only on the
residue modulo $m$.

**Status:** Proved.  This is the canonical baseline for the current
monodromy program.  V2 Result 8.

### RLL-R24 — Constant $\tau$-Block Slope

Let $i_j=i_0+j\tau$.  Every $\tau$-block has the same baseline mass:

```math
\sum_{t=0}^{\tau-1}b_{i_j+t}
=
\frac{\tau z}{u}.
```

Therefore its affine slope is independent of $j$:

```math
\boxed{
a
=
\frac{3^\tau}{2^{\tau+\tau z/u}}
=
\Lambda_{n,u}^{-\tau/u}
=
\Lambda_{n,u}^{-d/N}.
}
```

In particular,

```math
a^N=\Lambda_{n,u}^{-d}<1.
```

**Proof.**  A block of length $\tau=md$ contains each entry of the
$m$-periodic baseline exactly $d$ times.  Its mass is therefore
$d\sum_{s=0}^{m-1}b_s=\tau z/u$.  Apply the segment-slope formula in RLL-R22.

**Status:** Proved.  V2 Result 9.

### RLL-R25 — Constant-Slope Cyclic Green Formula

The $\tau$-orbit recurrence has the form

```math
Y_{j+1}=aY_j+C_j,
\qquad
j\in\mathbb Z/N\mathbb Z,
\qquad
0<a<1,
```

where $C_j>0$ is the complete block translation.  Cyclic closure gives

```math
\boxed{
Y_j
=
\frac{
a^{N-1}C_j+a^{N-2}C_{j+1}+\cdots+C_{j+N-1}
}{1-a^N}.
}
```

**Proof.**  Iterate the affine recurrence once around the $N$ blocks and
solve the resulting equation
$Y_j=a^NY_j+\sum_{t=0}^{N-1}a^{N-1-t}C_{j+t}$.

**Status:** Proved.  V2 Result 10.

### RLL-R26 — Exact Scalar Repayment Invariant

For the optimized edge

```math
q=i_j,
\qquad
r=i_{j+1}=q+\tau,
```

write

```math
w_j=2^{h_{i_j}},
\qquad
\Gamma_j=w_j-2aw_{j+1}.
```

Then

```math
\Phi_j:=X_q-2X_r
=
\Gamma_jY_j-2w_{j+1}C_j.
```

Substitution of RLL-R25 yields

```math
(1-a^N)\Phi_j=\mathscr S_j,
```

where

```math
\boxed{
\mathscr S_j
=
\left(w_ja^{N-1}-2w_{j+1}\right)C_j
+
\Gamma_j
\sum_{t=1}^{N-1}a^{N-1-t}C_{j+t}.
}
```

The exact local-ladder condition is

```math
\boxed{
D\mathscr S_j+B(1-a^N)>0.
}
```

The stronger condition $\mathscr S_j>0$ is sufficient but not required.

**Proof.**  Use $X_q=w_jY_j$ and
$X_r=w_{j+1}(aY_j+C_j)$, then insert the cyclic Green expression and collect
the coefficient of $C_j$.

**Status:** Proved identity; positivity is open in general.  Historical
RLL-38 and v2 Result 11.

### RLL-R27 — Height Is Centered Block-Mass Deviation

The two optimized endpoints lie in the same residue column, so their column
floors agree.  Hence

```math
h_q-h_r=S_r-S_q=:H.
```

If

```math
G_j=\sum_{t=0}^{\tau-1}\gamma_{i_j+t},
```

then

```math
\boxed{
H
=
G_j-\frac{\tau z}{u}
=
G_j-\frac{dz}{N}.
}
```

Moreover,

```math
\Gamma_j=w_{j+1}(2^H-2a),
```

so

```math
\Gamma_j>0
\quad\Longleftrightarrow\quad
2^{H-1}>a.
```

**Proof.**  Sum $\gamma_i=b_i+h_i-h_{i+1}$ across the distinguished block and
use RLL-R24 for its baseline mass.  The formula for $\Gamma_j$ follows from
$w_j/w_{j+1}=2^H$.

**Status:** Proved identity.  The proposed universal height bound $H\ge1$
is stronger than necessary.  The exact discrete classification of the
$\Gamma_j\le0$ branch is given in RLL-R33.  V2 Result 12 and monodromy Entry 1.

### RLL-R28 — Forcing-Ratio Reformulation

Assume $\Gamma_j>0$ and define

```math
E_j=\sum_{t=1}^{N-1}a^{N-1-t}C_{j+t},
\qquad
\mathcal R_j=\frac{E_j}{C_j}.
```

Then the strong inequality $\mathscr S_j>0$ is equivalent to

```math
\boxed{
\mathcal R_j>\Theta(a,H,N),
}
```

where

```math
\Theta(a,H,N)
=
\frac{2-2^Ha^{N-1}}{2^H-2a}.
```

For the exact $B$-corrected target, define

```math
\varepsilon_j
=
\frac{B(1-a^N)}{D\,w_{j+1}C_j}.
```

Then the exact threshold is

```math
\Theta_{\mathrm{exact}}
=
\Theta(a,H,N)
-
\frac{\varepsilon_j}{2^H-2a}.
```

**Proof.**  Divide the identity in RLL-R26 by $w_{j+1}C_j$ and use
$w_j/w_{j+1}=2^H$:

```math
\frac{\mathscr S_j}{w_{j+1}C_j}
=
2^Ha^{N-1}-2
+(2^H-2a)\mathcal R_j.
```

Solve for $\mathcal R_j$; include the exact $B$ term for the second formula.

**Status:** Proved equivalence under $\Gamma_j>0$.  The universal optimized
Green-margin inequality is open.  V2 Result 13.

### RLL-R29 — Block-Translation Comparison Calculus

For affine segments

```math
U(y)=A_Uy+C_U,
\qquad
V(y)=A_Vy+C_V,
```

the two orders satisfy

```math
C_{VU}-C_{UV}
=
(1-A_U)C_V-(1-A_V)C_U.
```

If $P_U=C_U/(1-A_U)$ and $P_V=C_V/(1-A_V)$, then

```math
C_{VU}-C_{UV}
=
(1-A_U)(1-A_V)(P_V-P_U).
```

More generally, for $W_-=LUR$ and $W_+=LVR$,

```math
C(W_-)-C(W_+)
=
A_R\bigl[(A_U-A_V)C_L+C_U-C_V\bigr].
```

When $A_U=A_V$, the common context cancels.

**Proof.**  Compose the affine maps in both orders and subtract their
translation terms.  The contextual formula follows by one further
composition on each side.

**Status:** Proved algebraic identities.  A general sign theorem for the
terminal-full predecessor and distinguished blocks is false without further
edge selection.  V2 Result 14 and monodromy Entry 3.

### RLL-R30 — Even-Order Center/Displacement Reduction

For an even orbit $N=2r$, allow temporarily varying block slopes:

```math
Y_{j+1}=A_jY_j+C_j.
```

Define

```math
L_j=Y_j+Y_{j+r},
\qquad
Z_j=\frac{Y_j-Y_{j+r}}2.
```

Then the $2r$-state affine system reduces exactly to an $r$-state paired
system.  If opposite slopes agree, $A_{j+r}=A_j$, it diagonalizes as

```math
L_{j+1}=A_jL_j+C_j+C_{j+r},
```

and

```math
Z_{j+1}=A_jZ_j+\frac{C_j-C_{j+r}}2.
```

In the column-floor baseline, RLL-R24 gives the stronger fact that all slopes
agree, so this decoupling always applies.

For $N=4$, a single half-orbit reflection center occurs precisely when

```math
C_0+C_2=C_1+C_3.
```

Otherwise two parity-dependent centers remain, as in RLL-R21.

**Proof.**  Add and subtract the recurrences at $j$ and $j+r$.  The
reflection criterion is the equality of the two center forcings in the
resulting two-state system.

**Status:** Proved affine reduction.  It is an interpretive low-order tool;
the scalar invariant RLL-R26 is the more direct positivity test.  Historical
RLL-35 and RLL-37.

## 7. Exact Post-Monodromy Simplifications

### RLL-R31 — Exact Terminal-Full Height Repayment

In terminal-full geometry, let

```math
Z=\{t:\Delta_t=0\}.
```

Then the barrier-coordinate identity in RLL-R9 reduces exactly to

```math
\boxed{
\frac{\widetilde F_q-2\widetilde F_r}{B}
=
\sum_{\substack{1\le t<u\\\Delta_t=2}}
\theta^t2^{h_t-1}
-
\sum_{\substack{1\le t<u\\\Delta_t=0}}
\theta^t.
}
```

Equivalently, the local-ladder target is the height-repayment inequality

```math
\boxed{
\sum_{\substack{1\le t<u\\t\notin Z}}
\theta^t2^{h_t-1}
>
\sum_{\substack{1\le t<u\\t\in Z}}
\theta^t.
}
```

**Proof.**  By plateau extremality, $h_t,k_t\ge0$.  If $\Delta_t=0$, then
$h_t=k_t=0$ and the RLL-R9 summand is $1-2=-1$.  If $\Delta_t=2$, then
$k_t=2-h_t$ and the summand is
$2^{h_t}-2^{1-k_t}=2^{h_t-1}$.  Substitution in RLL-R9 gives the formula.

**Status:** Proved in terminal-full geometry.  This is the simplest exact
theorem-facing repayment form; the Green system reorganizes the same debt
across $\tau$-blocks.

### RLL-R32 — Common Baseline-Tail Kernel

For the column-floor baseline in RLL-R23, every aligned $\tau$-block has the same
baseline word.  More precisely, if $i_j=i_0+j\tau$, then

```math
b_{i_j+t}=b_{i_k+t}
\qquad
(0\le t<\tau)
```

for all block indices $j,k$.  Define

```math
F_t
=
b_{i_0+t}+1
+\sum_{\ell=t+1}^{\tau-1}(b_{i_0+\ell}+1)
```

and the positive kernel

```math
\kappa_t=3^{\tau-1-t}2^{-F_t}.
```

Then every complete block translation is

```math
\boxed{
C_j=\sum_{t=0}^{\tau-1}\kappa_t2^{-h_{i_j+t}}.
}
```

Thus successive block translations are evaluations of one fixed positive
linear functional on their height profiles.  The baseline constructs the
kernel but is not an independent comparison variable.

**Proof.**  RLL-R23 makes $b$ $m$-periodic, while $\tau=md$ is divisible by $m$.
Hence $b_{i_j+t}=b_{i_k+t}$.  Expanding the composed translation term in the
$\tau$-step recurrence from RLL-R22 gives

```math
C_j
=
\sum_{t=0}^{\tau-1}
3^{\tau-1-t}
2^{-h_{i_j+t}}
2^{-\left(b_{i_j+t}+1+
\sum_{\ell=t+1}^{\tau-1}(b_{i_j+\ell}+1)\right)},
```

and the common-baseline identity yields the displayed kernel.

**Status:** Proved.  This closes the former empirical baseline-tail identity
and explains all zero baseline-tail differences in the audited panels.

### RLL-R33 — Orbit Density And The Exact $\Gamma$ Criterion

In terminal-full geometry, let $p$ be the number of active phases
$\Delta_a=2$ on any $\tau$-orbit.  RLL-R13 implies that $p$ is independent of
the orbit and

```math
\boxed{H=\frac{2p}{N}.}
```

Since $a=\Lambda_{n,u}^{-d/N}$, the positivity condition in RLL-R27 becomes

```math
\boxed{
\Gamma_j>0
\quad\Longleftrightarrow\quad
2p+d\log_2\Lambda_{n,u}>N.
}
```

Therefore the exact classification debt is the set of legal optimized
terminal-full profiles satisfying

```math
2p+d\log_2\Lambda_{n,u}\le N,
```

not the stronger sufficient condition $H\ge1$.

**Proof.**  On each orbit, RLL-R13 gives
$\sum_a\Delta_a=NH$.  Each of the $p$ active phases contributes $2$, so
$2p=NH$.  Substitute this identity and $a=\Lambda_{n,u}^{-d/N}$ into
$2^{H-1}>a$ and take base-$2$ logarithms.

**Status:** Proved equivalence.  Classification or exclusion of legal
profiles in the nonpositive region remains open.

## 8. Current Empirical And Conjectural Monodromy Results

The claims in this section are deliberately separated from the proved
results above.  They come from the abstract-state probes summarized in
[`../rho-cascade/rho-monodromy-work.md`](../rho-cascade/rho-monodromy-work.md),
Entries 6–11.
The former empirical baseline-tail identity is now proved as RLL-R32.

### E1 — Raw Predecessor Dominance Is Not Universal

The broad claim

```math
C_{j-1}>C_j
```

fails on rational abstract terminal-full profiles and even on some raw
lower-to-upper plateau edges.  In the larger selector panel, only
$148/150$ optimized edges with $\Gamma>0$ had predecessor dominance.

**Status:** Falsified as a universal abstract or plateau-edge theorem.
Predecessor dominance remains a valid sufficient mechanism and is proved for
the known $N=4$ optimized family, but it is too strong to organize the
general proof.

### E2 — Optimized Distributed Green Margin

The surviving theorem target is

```math
\text{plateau-optimized edge and }\Gamma_j>0
\quad\Longrightarrow\quad
\mathcal R_j>\Theta(a,H,N).
```

In the larger selector panel, all $150/150$ optimized edges with
$\Gamma>0$ satisfied this inequality.  The three optimized-pair failures
before the $\Gamma>0$ filter were `no_integer_shift` rational artifacts with
$\Gamma<0$, outside the hypotheses of RLL-R28.

**Status:** Empirical conjecture.  This is the current main monodromy sign
target, not a proved result.  The panel contains rational abstract states as
well as realizable words, so its counts are evidence about the reduced
geometry rather than a census of legal RLL counterexamples.

### E3 — Known $N=4$ Tail-Recovery Mechanism

For the known $N=4$ optimized comparison, the baseline tails agree and the
translation difference is entirely a height-profile effect.  There is one
early negative boundary term and a persistent half-unit height advantage in
the remaining terms; the later recovery exceeds the initial debt.

The simplest stronger patterns all fail:

- coordinatewise exponent domination;
- a single crossing of term differences;
- nonnegative prefix sums.

**Status:** Exact for the known $N=4$ representative, but conjectural as a
template for other families.  Any general proof must allow temporary prefix
debt and later weighted recovery.

## 9. Falsified Or Superseded Routes

### RLL-F1 — Pointwise Zero-Return Block Positivity

The claim $C_j\ge0$ for every block in RLL-R7 is false, including after primitive
filtering.

**Status:** Falsified.  Repayment is global.

### RLL-F2 — Blanket Rooted-Suffix Positivity

Arbitrary rooted suffix cuts need not have positive slack.

**Status:** Falsified.  Only structurally admissible tight cuts can be used.

### RLL-F3 — Universal Support Dominance

The support polynomial criterion in RLL-R9 can fail for a primitive optimized
terminal-full $N=2$ word while exact weighted slack is positive.  One exact
witness has $u=z=16$ and

```math
\boldsymbol\gamma=(2,1,0,2,0,1,2,1,0,1,2,0,2,1,0,1).
```

For its optimized pair, support dominance fails but

```math
\widetilde F_q-2\widetilde F_r=1335329932>0.
```

**Status:** Falsified as a universal theorem; retained as a sufficient test.

### RLL-F4 — Equal Orbit Constants Or Primitive $K$-Lift Alone

Plateau optimization does not force all orbit constants $K_s$ equal, and
primitive plus positive-multiplier filtering does not remove every false
$K$-choice.

**Status:** Falsified.  The return equalities and plateau barriers are
essential.

### RLL-F5 — Constant Baseline Forces A Stabilizer

Constant-baseline optimized terminal-full geometry does not always imply
$\operatorname{Stab}(Z)\ne\{0\}$.  The known primitive $N=4$ family has a
trivial stabilizer.

**Status:** Falsified as a universal descent route.  RLL-R14 remains valid when a
stabilizer is actually present.

### RLL-F6 — Raw Plateau Edge Forces Predecessor Dominance

Some abstract lower-to-upper plateau edges have
$C_{j-1}\le C_j$.  Even optimized $\Gamma>0$ edges can miss this stronger
inequality while satisfying the distributed Green inequality.

**Status:** Falsified.  The current target is E2.

## 10. Open Obligations

### O1 — General Mixed Zero-Return Repayment

Prove $\widetilde F_q-2\widetilde F_r>0$ for every primitive plateau-optimized mixed zero-return
case, or find an exact counterexample.  This is the main RLL conjecture after
RLL-R1–RLL-R6.

### O2 — Nonterminal-Full Corridor Classification

Close the general corridor-defect families not covered by terminal-full
$\Delta\in\{0,2\}$ geometry.  The binary-$E$ endpoint inequality in RLL-R10 is a
sufficient route, not a complete theorem.

### O3 — Terminal-Full Long-Orbit Classification

Close both remaining structural branches:

- nonconstant fractional-center baseline walks confined to normalized width
  below $1$;
- constant-baseline even $N\ge6$ binary antipodal-step words.

### O4 — Orbit-Density / $\Gamma$ Classification

Classify or exclude legal plateau-optimized terminal-full profiles satisfying

```math
2p+d\log_2\Lambda_{n,u}\le N.
```

RLL-R33 replaces the stronger proposed $H\ge1$ target with this exact discrete
condition.

### O5 — Optimized Distributed Green Inequality

Assuming $\Gamma_j>0$, prove

```math
\mathcal R_j>\Theta(a,H,N)
```

for the plateau-optimized edge, or prove only the weaker exact threshold
$\mathcal R_j>\Theta_{\mathrm{exact}}$.  The immediate predecessor cannot be
the sole mechanism in general.

### O6 — Exceptional-Family Completeness

Determine whether the known $N=4$ family exhausts all legal primitive
terminal-full $N=4$ cases under the full plateau audit.  RLL-R21 proves closure
of the known family, not completeness of the census.

## 11. Current Proof Map

```mermaid
flowchart TD
    A[Rooted translation-numerator formula and recurrence] --> B[Oriented-transfer criterion]
    B --> C[Plateau-optimized slack]
    C --> D[Zero-free and coprime closure]
    C --> E[Mixed zero-return transport]
    E --> F[Support repayment when available]
    E --> G[Terminal-full return geometry]
    G --> H[Stabilizer descent when available]
    G --> I[N equals 2 weighted-phase closure]
    G --> J[Known N equals 4 monodromy closure]
    G --> K[Exact terminal-full height repayment]
    G --> L[Column-floor affine conjugation]
    L --> M[Common positive height kernel]
    M --> N[Cyclic Green convolution]
    N --> O[Exact scalar invariant]
    C --> P[Plateau-shift barycentric inequalities]
    P --> Q[Selector-duality certificate: open]
    O --> Q
```

The algebraic ingredients represented by RLL-R1–RLL-R33 are proved under their stated
hypotheses.  The route is not a complete proof of the main conjecture: the
missing classification and positivity implications are listed in O1–O6.

## 12. Coverage Crosswalk

This table records where the historical results appear in v3.

| Historical item | v3 location | Disposition |
|---|---|---|
| RLL-1–2 | RLL-R1 | Proved foundational identities |
| RLL-3 | RLL-R2 | Proved global endpoint |
| RLL-4–5 | RLL-R3 | Proved transfer/slack criterion |
| RLL-6 | RLL-R4 | Proved weighted slack identity |
| RLL-7–8 | RLL-R5 | Closed zero-free and coprime cases |
| RLL-9 | RLL-R6 | Proved primitive-root descent |
| RLL-10 | RLL-R7 | Proved block ledger; local positivity false |
| RLL-11–13 | RLL-R8 | Proved shifted-return transport |
| RLL-14–16 | RLL-R9, RLL-F3 | Exact coordinates; support theorem demoted |
| RLL-17–18 | RLL-R10 | Proved reduction; sign open |
| RLL-19–20 | RLL-R11 | Proved terminal-full cohomology/filter |
| RLL-21–22 | RLL-R12–RLL-R13 | Proved return rank and conservation |
| RLL-23, RLL-26 | RLL-R15 | Conditional long-orbit reduction |
| RLL-24 | RLL-R16 | Proved skew/carry action |
| RLL-25, RLL-27 | RLL-R14 | Proved stabilizer descent |
| RLL-28–29 | RLL-R17 | Proved two-level column classification |
| RLL-30–31 | RLL-R18 | Odd closure; even reduction open |
| RLL-32–33 | RLL-R19–RLL-R20 | Closed $N=2$ branch |
| RLL-34 | RLL-R22 | Proved affine conjugation |
| RLL-35, RLL-37 | RLL-R30 | Proved even-order reduction |
| RLL-36 | RLL-R21 | Closed known $N=4$ family |
| RLL-38 | RLL-R24–RLL-R28 | Strengthened to constant-slope Green form |
| v2 Results 1–16 | RLL-R6, RLL-R8, RLL-R11–RLL-R29 | Retained and placed in dependency order |
| Monodromy Entries 1–11 | RLL-R27–RLL-R33, E1–E3 | Exact algebra promoted; data labeled empirical |

This crosswalk is a coverage aid, not an assertion that every historical
formulation remains an active proof route.  The falsified claims are retained
in Section 9 so that they are not accidentally reintroduced.
