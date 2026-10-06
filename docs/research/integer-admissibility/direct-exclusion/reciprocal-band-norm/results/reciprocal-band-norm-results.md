# Reciprocal-Band And Local-Norm Results

Status: canonical exact-results note for RBN-R1--RBN-R12
Date: 2026-07-19

This file records twelve audited consequences of the cycle-height,
reciprocal-cylinder, repayment, and prime-local resultant frameworks.  Every
theorem is conditional only on the hypothetical-cycle or row hypotheses
stated below.  RBN-R10 excludes the complete legal two-Knight-cap family on
the Hercher--Barina hypothetical-cycle domain stated there; no result here
reduces every legal bridge to that family or excludes all nontrivial positive
cycles.

Imported cylinder and cycle-height inputs are proved in
[`wall-unification-results.md`](../../wall-unification/results/wall-unification-results.md)
and
[`constrained-rho-families-results.md`](../../constrained-rho-families/results/constrained-rho-families-results.md).
RBN-R1--RBN-R12 are indexed in
[`../../theory-result-index.md`](../../../../theory-result-index.md).

## 1. Setup And Imported Results

Let $w=(w_0,\ldots,w_{n-1})\in\{0,1\}^n$ be the primitive parity word of a
hypothetical positive integer cycle, with $u$ one-steps, $z=n-u$, and

```math
D=2^n-3^u>0.
```

Write $(X_j)_{j\bmod n}$ for its positive integral phase coordinates and
$m=\min_jX_j$.  The branches are

```math
T_0(x)=\frac x2,
\qquad
T_1(x)=\frac{3x+1}2.
```

The imported AB minimax theorem gives

```math
m\le m_A,
```

where $m_A$ is the AB mechanical floor of the row, and the imported explicit
estimate is

```math
m_A<0.211n^{14.3}.
```

For a binary word block $W$ of length $N$ and weight $k$, write

```math
2^NT_W(x)=3^kx+\rho(W),
\qquad
\mathcal C(W)=(R(W),H(W)),
```

where $R(W)\in[0,2^N)$ is its least binary entrance residue and
$H(W)=T_W(R(W))\in[0,3^k)$ is its least endpoint representative.  WU-R19
proves phasewise lift-zero for hypothetical cycles in the current domain;
the elementary parity-cylinder criterion used below only needs that each
$X_j$ is the integral entrance of its rooted block.

For the arithmetic results, fix a coprime row $\gcd(n,u)=1$, a monic
$Q\in\mathbb Z[X]$, and

```math
R_2(Q)=\operatorname{Res}(Q,X^u-2),
\qquad
R_3(Q)=\operatorname{Res}(Q,X^n-3).
```

## 2. RBN-R1 — All-Root Reciprocal-Cut Band

**Status: Proved for hypothetical positive integer cycles in positive-$D$
rows.**

Define

```math
M_{n,u}^{\mathrm{orb}}
=\left(\frac32\right)^u(m_A+1)-1.
```

Then every phase satisfies

```math
X_j\le M_{n,u}^{\mathrm{orb}}.
\tag{RBN-R1.1}
```

Let $B\in\{1,\ldots,n-1\}$.  If

```math
M_{n,u}^{\mathrm{orb}}<2^B,
\qquad
M_{n,u}^{\mathrm{orb}}<2^{n-B},
\tag{RBN-R1.2}
```

and $U_j$ is the length-$B$ block rooted at phase $j$ while $V_j$ is its
length-$(n-B)$ complement, then

```math
\boxed{
\mathcal C(U_j)=(X_j,X_{j+B}),
\qquad
\mathcal C(V_j)=(X_{j+B},X_j)
}
\tag{RBN-R1.3}
```

for every $j\pmod n$.

Put

```math
\beta_{\mathrm{rec}}
=\frac{\log_2(3/2)}{\log_2 3}
=1-\frac1{\log_2 3}
\approx0.369070246.
```

For every fixed

```math
0<\eta<\frac{1-2\beta_{\mathrm{rec}}}{2},
\tag{RBN-R1.4}
```

all sufficiently large $n$ satisfy (RBN-R1.2) for every integer $B$ in

```math
(\beta_{\mathrm{rec}}+\eta)n
\le B\le
(1-\beta_{\mathrm{rec}}-\eta)n.
\tag{RBN-R1.5}
```

The asymptotic normalized width approaches

```math
1-2\beta_{\mathrm{rec}}
\approx0.261859507
```

as $\eta\downarrow0$.

### Proof

For $x\ge0$,

```math
T_1(x)+1=\frac32(x+1),
\qquad
T_0(x)+1=\frac x2+1\le x+1.
```

Starting from a phase at which the cycle minimum is attained and moving to
any phase crosses at most all $u$ one-steps.  Therefore

```math
X_j+1\le\left(\frac32\right)^u(m+1)
\le\left(\frac32\right)^u(m_A+1),
```

which proves (RBN-R1.1).  Under (RBN-R1.2), both $X_j<2^B$ and
$X_{j+B}<2^{n-B}$.  Each is an integral entrance with the prescribed parity
block, so uniqueness of the least binary cylinder representative gives
$R(U_j)=X_j$ and $R(V_j)=X_{j+B}$.  Applying the blocks supplies the two
endpoints and proves (RBN-R1.3).

Finally, $D>0$ gives $u<n/\log_2 3$, hence

```math
\log_2(M_{n,u}^{\mathrm{orb}}+1)
=u\log_2(3/2)+\log_2(m_A+1)
<\beta_{\mathrm{rec}}n+O(\log n).
```

For fixed $\eta>0$, the right side is below
$(\beta_{\mathrm{rec}}+\eta)n$ for all sufficiently large $n$.
Conditions (RBN-R1.4)--(RBN-R1.5) then make both cut lengths exceed this
bound.  The width statement follows by subtraction. $\square$

## 3. RBN-R2 — Sliding Positive Closure Measure

**Status: Proved for hypothetical positive integer cycles.**

Set

```math
\varepsilon=n-u\log_2 3
```

and define the nonnegative phase measure

```math
\lambda_j^{\mathrm{cl}}
=
\begin{cases}
\log_2\!\left(1+\dfrac1{3X_j}\right),&w_j=1,\\
0,&w_j=0.
\end{cases}
```

For a cyclic window of length $B$, put

```math
k_j(B)=\sum_{s=0}^{B-1}w_{j+s},
\qquad
\mathscr E_j(B)
=\log_2\!\left(
\frac{2^BX_{j+B}}{3^{k_j(B)}X_j}
\right).
```

Then

```math
\boxed{
\mathscr E_j(B)
=\sum_{s=0}^{B-1}\lambda_{j+s}^{\mathrm{cl}}
}
\tag{RBN-R2.1}
```

and therefore

```math
\mathscr E_j(B)+\mathscr E_{j+B}(n-B)=\varepsilon,
\tag{RBN-R2.2}
```

```math
\sum_{j=0}^{n-1}\mathscr E_j(B)=B\varepsilon,
\tag{RBN-R2.3}
```

```math
\mathscr E_{j+1}(B)-\mathscr E_j(B)
=\lambda_{j+B}^{\mathrm{cl}}-\lambda_j^{\mathrm{cl}}.
\tag{RBN-R2.4}
```

If the cut $(j,B)$ satisfies RBN-R1.2, then

```math
\boxed{
\mathscr E_j(B)
=\log_2\!\left(
1+\frac{\rho(U_j)}{3^{k_j(B)}X_j}
\right)
}.
\tag{RBN-R2.5}
```

### Proof

At one phase,

```math
\frac{2X_{j+1}}{3^{w_j}X_j}
=
\begin{cases}
1,&w_j=0,\\
1+\dfrac1{3X_j},&w_j=1.
\end{cases}
```

Multiplication over the window proves (RBN-R2.1).  Multiplication over the
full cycle gives total mass $\varepsilon$, proving (RBN-R2.2).  Each phase
mass occurs in exactly $B$ cyclic windows, giving (RBN-R2.3); subtracting two
adjacent window sums gives (RBN-R2.4).

Under RBN-R1.2, $U_j$ maps $X_j$ to $X_{j+B}$ and

```math
2^BX_{j+B}=3^{k_j(B)}X_j+\rho(U_j).
```

Substitution into the definition of $\mathscr E_j(B)$ proves
(RBN-R2.5). $\square$

## 4. RBN-R3 — Tame Distinguished-Root Norm Decomposition

**Status: Proved for coprime rows at prime powers $p^e\parallel D$ with
$p\nmid un$.**

Put

```math
f(X)=X^u-2,
\qquad
h(X)=2X^z-3.
```

Then

```math
\operatorname{Res}(f,h)=\pm D.
\tag{RBN-R3.1}
```

Fix $p^e\parallel D$ with $p\nmid un$.  Let $\gamma_p\pmod {p^e}$ be the
Knight root satisfying

```math
\gamma_p^u\equiv2,
\qquad
\gamma_p^n\equiv3
\pmod {p^e}.
```

Let $\alpha\in\mathbb Z_p$ be its unique lift with $\alpha^u=2$, and work
in a common finite extension containing the $u$th roots of unity.  For every
$\zeta\in\mu_u\setminus\{1\}$,

```math
v_p(h(\alpha\zeta))=0.
\tag{RBN-R3.2}
```

Thus all $p$-adic intersection multiplicity in (RBN-R3.1) lies on the
distinguished branch $\alpha$:

```math
v_p(h(\alpha))=e.
\tag{RBN-R3.2a}
```

Every off-diagonal root of $f$ is transverse to $h$.

Normalize all extended valuations by $v_p(p)=1$ and define

```math
d_p=\min\{e,v_p(Q(\gamma_p))\},
```

```math
s_{2,p}
=\sum_{\zeta\in\mu_u\setminus\{1\}}
v_p(Q(\alpha\zeta)).
```

Let $\theta\in\mathbb Z_p$ be the unique lift of $\gamma_p$ satisfying
$\theta^n=3$, and define

```math
s_{3,p}
=\sum_{\xi\in\mu_n\setminus\{1\}}
v_p(Q(\theta\xi)).
```

Then the capped resultant depths are

```math
\boxed{
\begin{aligned}
a_p&=\min\{e,v_p(R_2(Q))\}
=\min\{e,d_p+s_{2,p}\},\\
b_p&=\min\{e,v_p(R_3(Q))\}
=\min\{e,d_p+s_{3,p}\}.
\end{aligned}}
\tag{RBN-R3.3}
```

### Proof

Because $n=u+z$,

```math
X^n-3=X^zf(X)+h(X).
```

If $\alpha_i$ runs over the roots of $f$, then $\alpha_i^z$ runs over the
roots of $Y^u-2^z$ because $\gcd(u,z)=1$. Hence

```math
\operatorname{Res}(f,h)
=\prod_i(2\alpha_i^z-3)
=(-1)^{u+1}(2^{u+z}-3^u)
=(-1)^{u+1}D,
```

which proves (RBN-R3.1).

Since $p\nmid u$, Hensel's lemma gives the simple distinguished lift
$\alpha$.  Modulo $p$, $\alpha^u=2$ and $\alpha^n=3$ imply
$2\alpha^z=3$.  Therefore

```math
h(\alpha\zeta)
=2\alpha^z\zeta^z-3
\equiv3(\zeta^z-1)\pmod p.
```

The roots in $\mu_u$ are distinct because $p\nmid u$, and
$\gcd(z,u)=1$ makes $\zeta\mapsto\zeta^z$ a permutation.  Hence the last
quantity is nonzero for $\zeta\ne1$, proving (RBN-R3.2).  Since the total
valuation of (RBN-R3.1) is $e$, its full nonunit contribution is on the
distinguished branch, proving (RBN-R3.2a).

The product formulas for the two monic resultants are

```math
R_2(Q)=\pm\prod_{\zeta\in\mu_u}Q(\alpha\zeta),
\qquad
R_3(Q)=\pm\prod_{\xi\in\mu_n}Q(\theta\xi).
```

Hensel congruence gives
$\min(e,v_p(Q(\alpha)))=\min(e,v_p(Q(\theta)))=d_p$.  Taking valuations,
then capping at $e$, proves (RBN-R3.3). $\square$

## 5. RBN-R4 — Clean-Killer And Factor-Degree Criteria

**Status: Proved for monic integral cap polynomials.  No tame-prime
hypothesis is required.**

For every prime $p$,

```math
\gcd_{\mathbb F_p}(\overline Q,X^u-2)=1
\Longrightarrow
p\nmid R_2(Q).
\tag{RBN-R4.1}
```

Let $\mu_p(u,2)$ be the least degree of an irreducible factor of $X^u-2$
over $\mathbb F_p$.  Then

```math
\boxed{
\mu_p(u,2)>\deg Q
\Longrightarrow
p\nmid R_2(Q).
}
\tag{RBN-R4.2}
```

Consequently, if $p\mid D$ and a legal cap family satisfies
$\deg Q\le z$, then

```math
\mu_p(u,2)>z
\Longrightarrow
p\nmid R_2(Q)
```

for every legal cap in that row, so $p$ alone proves
$D\nmid R_2(Q)$ for each cap.  In particular, if $X^u-2$ is irreducible over
$\mathbb F_p$ and all legal caps have degree less than $u$, the same
conclusion holds.

### Proof

A prime divides the integral resultant of two monic polynomials exactly when
their reductions have a common root over an algebraic closure of
$\mathbb F_p$, equivalently a common irreducible factor.  This proves
(RBN-R4.1).  If a common factor existed under the hypothesis of
(RBN-R4.2), its degree would be at least $\mu_p(u,2)$ and at most
$\deg\overline Q=\deg Q$, a contradiction.  The row consequences follow
immediately. $\square$

## 6. RBN-R5 — All-Prime Diagonal/Off-Diagonal Decomposition And Degree Budget

**Status: Common-factor and coprimality statements proved for every coprime
row and every prime $p\mid D$; degree-budget and valuation consequences
remain tame.**

Let $\overline\gamma\in\mathbb F_p$ be the distinguished Knight root and put

```math
f_2(X)=X^u-2,
\qquad
f_3(X)=X^n-3.
```

Then

```math
\boxed{
\gcd_{\mathbb F_p[X]}(f_2,f_3)=X-\overline\gamma.
}
\tag{RBN-R5.1}
```

For a monic $Q\in\mathbb Z[X]$, define

```math
G_{2,p}=\gcd_{\mathbb F_p[X]}(\overline Q,f_2),
\qquad
G_{3,p}=\gcd_{\mathbb F_p[X]}(\overline Q,f_3),
```

and

```math
\delta_p(Q)
=
\begin{cases}
1,&\overline Q(\overline\gamma)=0,\\
0,&\overline Q(\overline\gamma)\ne0.
\end{cases}
```

There are unique monic factors $G_{2,p}^{\mathrm{off}}$ and
$G_{3,p}^{\mathrm{off}}$ such that

```math
G_{q,p}
=(X-\overline\gamma)^{\delta_p(Q)}G_{q,p}^{\mathrm{off}}
\qquad(q=2,3),
\tag{RBN-R5.2}
```

and they satisfy

```math
\boxed{
\gcd_{\mathbb F_p[X]}
\left(G_{2,p}^{\mathrm{off}},G_{3,p}^{\mathrm{off}}\right)=1.
}
\tag{RBN-R5.3}
```

At a wild prime the notation `off` means only that the one common copy has
been removed: higher multiplicity at $X=\overline\gamma$ may remain on one
side, but not on both.

Moreover,

```math
p\mid R_q(Q)
\Longleftrightarrow
\deg G_{q,p}>0
\qquad(q=2,3).
\tag{RBN-R5.4}
```

If in addition $p\nmid un$, then both binomials are separable.  For
$r\in\{u,n\}$ define

```math
\Delta_p(r)=
\min_{\substack{\ell\mid r,\ \ell\text{ prime}\\ \ell\ne p}}
\operatorname{ord}_\ell(p),
```

with value $+\infty$ when no such prime divisor exists.  If
$d_Q=\deg Q$ and
$\epsilon_p=\delta_p(Q)$, then

```math
d_Q-\epsilon_p<\Delta_p(u)
\Longrightarrow G_{2,p}^{\mathrm{off}}=1,
```

```math
d_Q-\epsilon_p<\Delta_p(n)
\Longrightarrow G_{3,p}^{\mathrm{off}}=1,
\tag{RBN-R5.5}
```

and

```math
d_Q-\epsilon_p<\Delta_p(u)+\Delta_p(n)
\Longrightarrow
G_{2,p}^{\mathrm{off}}=1\text{ or }G_{3,p}^{\mathrm{off}}=1.
\tag{RBN-R5.6}
```

At a tame prime $p\nmid un$, in the notation of RBN-R3,

```math
d_Q-\epsilon_p<\min\{\Delta_p(u),\Delta_p(n)\}
\Longrightarrow a_p=b_p=d_p,
\tag{RBN-R5.7}
```

and

```math
d_Q-\epsilon_p<\Delta_p(u)+\Delta_p(n)
\Longrightarrow\min\{a_p,b_p\}=d_p.
\tag{RBN-R5.8}
```

Thus a tame switch-filled record with $d_p<e=a_p=b_p$ must satisfy

```math
d_Q-\epsilon_p\ge\Delta_p(u)+\Delta_p(n).
\tag{RBN-R5.9}
```

### Proof

After scaling $X=\overline\gamma Y$, the two binomials become scalar
multiples of $Y^u-1$ and $Y^n-1$.  The identity
$\gcd(Y^u-1,Y^n-1)=Y^{\gcd(u,n)}-1=Y-1$ holds in every characteristic,
including multiplicities, proving (RBN-R5.1) without a tame hypothesis.

The common linear factor divides $G_{q,p}$ exactly when
$\overline Q(\overline\gamma)=0$.  After removing it, any common irreducible
factor of the two off-diagonal gcds would divide both $f_2$ and $f_3$,
contradicting (RBN-R5.1).  This proves (RBN-R5.2)--(RBN-R5.3).

Finally, reductions of the two monic polynomials $Q$ and $f_q$ have a common
factor over $\mathbb F_p$ exactly when their integral resultant is divisible
by $p$.  This proves (RBN-R5.4).

Under the tame hypothesis, every nontrivial $r$th root of unity has degree at
least $\Delta_p(r)$ over $\mathbb F_p$.  The two off-diagonal gcds are coprime and
their product divides
$\overline Q/(X-\overline\gamma)^{\epsilon_p}$, so their degree sum is at
most $d_Q-\epsilon_p$.  This proves (RBN-R5.5)--(RBN-R5.6).  A trivial
off-diagonal gcd makes the corresponding RBN-R3 valuation
sum zero.  RBN-R3's capped-depth formulas prove (RBN-R5.7)--(RBN-R5.8), and
contraposition proves (RBN-R5.9). $\square$

## 7. RBN-R6 — Modulus-Prime Linear Factor And Row-Gate Vacuity

**Status: Proved for every coprime row and every prime $p\mid D$.**

Let $\overline\gamma\in\mathbb F_p$ be the reduction of the Knight unit.
Then

```math
\boxed{
X-\overline\gamma
\mid X^u-2,
\qquad
X-\overline\gamma
\mid X^n-3
\quad\text{in }\mathbb F_p[X].}
\tag{RBN-R6.1}
```

Consequently, the least irreducible factor degrees of both binomials are
exactly $1$.  In the notation of RBN-R4,

```math
\boxed{\mu_p(u,2)=1.}
\tag{RBN-R6.2}
```

Thus, for any positive cap-degree ceiling $z$, the row-wide RBN-R4 condition

```math
\mu_p(u,2)>z
```

cannot hold at a prime $p\mid D$.  RBN-R4.1 remains a usable cap-specific
criterion, but RBN-R4.2 cannot produce a modulus-prime row gate through the
unmodified least factor degree.  Any factor-degree refinement must instead
remove the distinguished linear factor or control whether the particular cap
meets it.

### Proof

The exact Knight congruences give

```math
\gamma^u\equiv2\pmod D,
\qquad
\gamma^n\equiv3\pmod D.
```

Reduction modulo $p\mid D$ proves (RBN-R6.1).  Both binomials therefore have
a linear factor, so their least irreducible factor degrees are $1$, proving
(RBN-R6.2) and the stated consequences. $\square$

## 8. RBN-R7 — Exact Integral Repayment Quotient And Content Test

**Status: Proved for coprime positive-$D$ rows.**

Assume $\gcd(n,u)=1$, put $z=n-u$, and define

```math
f=X^u-2,\qquad h=2X^z-3,\qquad
A=\mathbb Z[X]/(f).
```

Multiplication by $h$ on the free rank-$u$ group $A$ has

```math
\operatorname{coker}(m_h)\cong\mathbb Z/D\mathbb Z,
\qquad
\operatorname{SNF}(m_h)=\operatorname{diag}(1,\ldots,1,D).
\tag{RBN-R7.1}
```

Consequently, for every $Q\in\mathbb Z[X]$ with $\deg Q<u$,

```math
Q(\gamma)\equiv0\pmod D
```

if and only if there is a unique $B_Q\in\mathbb Z[X]$, $\deg B_Q<u$, such
that

```math
Q\equiv hB_Q\pmod f.
\tag{RBN-R7.2}
```

Equivalently, unique polynomials with the displayed degree bounds satisfy

```math
Q=A_Qf+B_Qh,\qquad \deg A_Q<z,\quad\deg B_Q<u.
\tag{RBN-R7.3}
```

The exact Green inverse is

```math
W_2(X)=\sum_{t=0}^{u-1}3^{u-1-t}(2X^z)^t,
\qquad hW_2=D\quad\text{in }A,
\tag{RBN-R7.4}
```

and therefore

```math
DB_Q=[QW_2]_{X^u=2}.
\tag{RBN-R7.5}
```

For a coefficient vector $G$, write $\operatorname{cont}(G)$ for the gcd of
its coefficients.  For every divisor $m\mid D$,

```math
Q(\gamma)\equiv0\pmod m
\Longleftrightarrow
m\mid\operatorname{cont}([QW_2]_{X^u=2}).
\tag{RBN-R7.6}
```

The dual construction in $\mathbb Z[X]/(X^n-3)$ uses

```math
W_3(X)=\sum_{t=0}^{n-1}2^{n-1-t}X^{ut},
\qquad
(X^u-2)W_3=-D\pmod{X^n-3},
```

and, writing $G_3(Q)=[QW_3]_{X^n=3}$, gives

```math
Q(\gamma)\equiv0\pmod m
\Longleftrightarrow
m\mid\operatorname{cont}G_3(Q),
\qquad
DC_Q=-G_3(Q).
\tag{RBN-R7.6a}
```

Thus, for $p^e\parallel D$, the distinguished Knight depth

```math
d_p=\min\{e,v_p(Q(\gamma_p))\}
```

is exactly

```math
d_p=
\min\{e,v_p(\operatorname{cont}[QW_2]_{X^u=2})\}
=\min\{e,v_p(\operatorname{cont}[QW_3]_{X^n=3})\}.
\tag{RBN-R7.6b}
```

In particular, every nonadmissible $Q$ has some $p^e\parallel D$ deficient
in both distinguished repayment vectors.  This is not the stronger claim
that both full resultant norms are deficient at that prime.

Under full admissibility the two quotients satisfy

```math
R_2(Q)=\pm D\operatorname{Res}(B_Q,X^u-2),
\qquad
R_3(Q)=\pm D\operatorname{Res}(C_Q,X^n-3).
\tag{RBN-R7.7}
```

### Proof

RBN-R3 gives
$\det(m_h)=\operatorname{Res}(f,h)=\pm D$, so $A/hA$ is finite of order
$D$.  Evaluation at the Knight unit defines

```math
\phi:A/hA\longrightarrow\mathbb Z/D\mathbb Z,
\qquad
[Q]\longmapsto Q(\gamma).
```

It is well defined because $f(\gamma)=h(\gamma)=0$ modulo $D$, and it is
surjective on constants.  Equal finite orders make $\phi$ an isomorphism.
Thus $A/hA$ is cyclic, proving the Smith form (RBN-R7.1), and
$Q(\gamma)\equiv0\pmod D$ exactly when $Q\in hA$.  Since
$\det(m_h)\ne0$, multiplication
by $h$ is injective on the free group $A$, proving existence and uniqueness
in (RBN-R7.2).  Lifting the equality from $A$ to $\mathbb Z[X]$ and comparing
degrees proves (RBN-R7.3).

The geometric-series identity

```math
hW_2=(2X^z)^u-3^u\equiv2^{u+z}-3^u=D\pmod f
```

proves (RBN-R7.4).  If $Q=hB_Q$ in $A$, multiplication by $W_2$ gives
$QW_2=DB_Q$, proving (RBN-R7.5).  If $Q=hB+mE$ in $A$, then
$QW_2=DB+mEW_2$ is coefficientwise divisible by $m$.  Conversely, if
$QW_2=mE$, multiplication by $h$ gives $DQ=mhE$.  Writing $D=md$ and using
that $A$ is torsion-free gives $dQ=hE$.  In
$A/hA\cong\mathbb Z/D\mathbb Z$, this says $d[Q]=0$, hence $[Q]$ is a
multiple of $m$, proving (RBN-R7.6).  The dual identity and the standard
resultant product formula prove (RBN-R7.7). $\square$

## 9. RBN-R8 — Sparse Repayment-Span Obstruction

**Status: Proved for coprime positive-$D$ rows when every nonzero coefficient
of $Q$ is a $3$-adic unit; the dual statement assumes every nonzero
coefficient is odd.**

Write

```math
Q(X)=\sum_{r=0}^{u-1}q_rX^r,\qquad
s_Q=\#\{r:q_r\ne0\},\qquad H_Q=\max_r|q_r|,
```

and assume $3\nmid q_r$ whenever $q_r\ne0$.  Put

```math
r_t=tz\bmod u,\qquad \beta_t=[X^{r_t}]B_Q,\qquad
a_t=\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-\left\lfloor\frac{tz}{u}\right\rfloor.
```

The repayment quotient obeys

```math
3\beta_{t+1}=2^{1+a_t}\beta_t-q_{r_{t+1}}.
\tag{RBN-R8.1}
```

Let $\ell_3(Q)$ be the longest cyclic run of zeros in the Knight-ordered
coefficient sequence $(q_{r_t})_t$.  If $Q(\gamma)=0\pmod D$, then

```math
\|B_Q\|_\infty\ge3^{\ell_3(Q)}
\tag{RBN-R8.2}
```

and, with $\delta=D/2^n$,

```math
\boxed{
\delta<\frac{2s_QH_Q}{3}\,3^{-\ell_3(Q)}.}
\tag{RBN-R8.3}
```

Since

```math
\ell_3(Q)\ge\left\lceil\frac{u-s_Q}{s_Q}\right\rceil,
```

one also has

```math
\delta<\frac{2s_QH_Q}{3}
3^{-\lceil(u-s_Q)/s_Q\rceil}.
\tag{RBN-R8.4}
```

Equivalently,

```math
u<s_Q\left(
1+\log_3\frac{2s_QH_Q}{3\delta}
\right).
\tag{RBN-R8.4a}
```

There is a dual statement.  If every nonzero coefficient of $Q$ is odd and
$\ell_2(Q)$ is the longest zero run after ordering exponents by
$tu\bmod n$, then admissibility implies

```math
\delta\le\frac{3s_QH_Q}{2}2^{-\ell_2(Q)},
\qquad
\ell_2(Q)\ge\left\lceil\frac{n-s_Q}{s_Q}\right\rceil.
\tag{RBN-R8.5}
```

### Proof

Coefficient comparison in (RBN-R7.2) gives (RBN-R8.1).  Across a zero run
of length $\ell$, iteration gives
$3^\ell\beta_{t+\ell}=2^{\ell+A}\beta_t$.  The entrance coefficient
$\beta_t$ cannot vanish: otherwise the run remains zero and its following
nonzero impulse would satisfy $3\beta=-q$ with $3\nmid q$.  Thus
$3^\ell\mid\beta_t\ne0$, proving (RBN-R8.2).

In the reduced form of $W_2$, its coefficients are

```math
\omega_t=2^{t+\lfloor tz/u\rfloor}3^{u-1-t}
```

and $\max_t\omega_t<2^n/3$.  Multiplication by a degree-$<u$ monomial wraps
at most once modulo $X^u=2$, so (RBN-R7.5) gives

```math
D\|B_Q\|_\infty<\frac{2s_QH_Q}{3}2^n.
```

Combine this with (RBN-R8.2) and the cyclic pigeonhole bound for
$\ell_3(Q)$.  The dual $W_3$ recurrence gives (RBN-R8.5) by the same
argument with $2$ and $3$ interchanged. $\square$

### RBN-R8.6 — Singleton sparse-repayment specialization

**Status: Proved for every admissible legal singleton on a coprime
positive-$D$ row in the strip $0<z<u$.** For $L=e_p$, put
$Q=Q_{e_p}^{\partial}$ and let $\ell_3$ be the longest cyclic zero run in
its mechanically ordered coefficient sequence. Then

```math
Q=2-X^{u-r_p}+X^{u-r_p-1},
\qquad
\ell_3\ge\left\lceil\frac{u-3}{3}\right\rceil,
```

and admissibility implies

```math
\boxed{
\|B_Q\|_\infty\ge3^{\ell_3},
\qquad
\frac{D}{2^n}<4\cdot3^{-\ell_3}.}
\tag{RBN-R8.6}
```

*By the three-term singleton boundary, cyclic pigeonhole, and
RBN-R8.2--RBN-R8.3.*

**Proof.** The displayed singleton boundary has three nonzero coefficients,
each of absolute value at most $2$ and coprime to $3$. The three occupied
positions leave $u-3$ zeros in three cyclic gaps, proving the bound on
$\ell_3$. Apply RBN-R8.2 and RBN-R8.3 with $s_Q=3$ and $H_Q=2$. $\square$

## 10. RBN-R9 — Row-Uniform Sparse-Circuit Inequality

**Status: Proved in the coprime IA strip $z\le u$ for admissible circuits
whose every nonzero coefficient is a $3$-adic unit, using Laurent's imported
explicit two-logarithm theorem.**

Put

```math
\mathcal L_{n,u}=n\log2-u\log3>0,
\qquad
c=1+\frac2{\log3}.
```

For any $m\in\{10,12,\ldots,30\}$ let $C_2(m)$ be Laurent's Corollary 2
constant; in particular $C_2(10)=25.2$ and $C_2(26)=18.4$.  Define

```math
\mathcal L_m(u)=C_2(m)\log3
\left[\max\{\log(cu)+0.38,m,1\}\right]^2.
\tag{RBN-R9.1}
```

Every admissible $Q$ with $3\nmid q_r$ for every nonzero coefficient obeys

```math
\boxed{
\ell_3(Q)\log3
<\mathcal L_m(u)+\log\left(\frac{4s_QH_Q}{3}\right).}
\tag{RBN-R9.2}
```

Gouillon's explicit two-logarithm estimate also specializes to

```math
\log\mathcal L_{n,u}
\ge-C_G\max\{\log(cu)+3.1,1000\},
\qquad
C_G=7200(3.409+1.705)\log3<40{,}452.
\tag{RBN-R9.3}
```

Consequently, any admissible CRF-R51 height-one cap satisfies asymptotically

```math
s_Q=\Omega\left(\frac{u}{\log u}\right).
\tag{RBN-R9.4}
```

### Proof

Apply Corollary 2 of Michel Laurent, “Linear forms in two logarithms and
interpolation determinants II,” *Acta Arithmetica* 133 (2008), to
$\mathcal L_{n,u}=n\log2-u\log3$.  Here the field degree is $1$,
$\log A_2=1$, $\log A_1=\log3$, and
$b'=u+n/\log3\le cu$ because $n\le2u$.  It gives
$\log\mathcal L_{n,u}\ge-\mathcal L_m(u)$.

The coefficientwise $3$-adic-unit hypothesis is essential here: it is exactly
the hypothesis used by RBN-R8 to obtain the repayment-span lower bound.  It is
strictly stronger than content-primitivity, which only says that not all
coefficients are divisible by $3$.

Since $\delta=1-e^{-\mathcal L_{n,u}}$, put
$C=(2s_QH_Q/3)3^{-\ell_3(Q)}$.  RBN-R8 gives $\delta<C$.  If $C\ge1/2$,
(RBN-R9.2) is immediate.  If $C<1/2$, then
$\mathcal L_{n,u}=-\log(1-\delta)<2\delta<2C$; comparison with the
Laurent lower bound again gives (RBN-R9.2).

Applying the same comparison with Gouillon's imported estimate gives
(RBN-R9.3).  Every nonzero coefficient of an CRF-R51 height-one cap is $1$ or
$-1$, so the RBN-R8 hypothesis holds and the cyclic support bound gives
(RBN-R9.4). $\square$

### RBN-R9.5 — Coprime singleton large-row exclusion

**Status: Proved using Laurent's imported explicit two-logarithm theorem.**
Let $1\le u<n<2u$, $\gcd(n,u)=1$, and $D=2^n-3^u>0$. If

```math
u>137{,}500{,}000{,}000,
```

then no legal singleton $e_p$ is integer admissible:

```math
\boxed{D\nmid F(e_p).}
\tag{RBN-R9.5}
```

*By RBN-R8.6, RBN-R9.2 with Laurent's $C_2(10)=25.2$, and the exact
threshold monotonicity estimate below.*

**Proof.** If $D\mid F(e_p)$, RBN-R8.6 and RBN-R9.2 with
$s_Q=3$, $H_Q=2$, $m=10$, and $C_2(10)=25.2$ give

```math
\frac{u-3}{3}\log3
<
\frac{126}{5}\log3
\left[\max\{\log(cu)+0.38,10\}\right]^2
+\log8,
\qquad
c=1+\frac2{\log3}.
```

Put $U=137{,}500{,}000{,}000$ and
$h(u)=\log(cu)+19/50$. The elementary bounds

```math
\frac23<\log2<\frac7{10},
\qquad
1<\log3,
\qquad
c<3,
\qquad
U>2^{15},
\qquad
3U<2^{39}
```

give $10<h(U)<28$. Hence the maximum above equals $h(u)$ for $u\ge U$.
Define

```math
G(u)
=\frac{u-3}{3}\log3
-\frac{126}{5}\log3\,h(u)^2
-\log8.
```

Because $\log8/\log3<2$,

```math
\frac{G(U)}{\log3}
>
\frac{U-3}{3}
-\frac{126}{5}\,28^2
-2
>0.
```

Moreover $h(u)/u$ decreases for $u\ge U$, and

```math
\frac{252h(u)}{5u}
\le
\frac{252\cdot28}{5U}
<\frac13.
```

Thus

```math
G'(u)
=\frac{\log3}{3}
-\frac{252\log3\,h(u)}{5u}
>0
\qquad(u\ge U).
```

Therefore $G(u)>0$ for $u>U$, contradicting the necessary strict inequality.
$\square$

The imported sources are Laurent,
[*Linear forms in two logarithms and interpolation determinants II*](../../../../references/laurent-linear-forms-two-logarithms-interpolation-determinants-ii.pdf),
Corollary 2 and Table 1, and Gouillon,
[*Explicit lower bounds for linear forms in two logarithms*](../../../../references/gouillon-explicit-lower-bounds-linear-forms-two-logarithms.pdf),
Corollary 2.3.

## 11. RBN-R10 — Uniform Two-Knight-Cap Exclusion

**Status: Row threshold proved using RBN-R9.  The hypothetical-cycle
specialization additionally imports Hercher's Corollary 29 and the verified
basin needed to satisfy its hypothesis; Barina's verification below $2^{71}$
is sufficient.**

For a legal two-Knight-interval cap

```math
J=[a,a+r-1]\sqcup[a+r+g,a+r+g+t-1],
\qquad a,r,g,t\ge1,\quad B=a+r+g+t\le z,
```

CRF-R51's polynomial is

```math
Q_J(X)=1-X^t+X^{t+g}-X^{t+g+r}+X^B.
\tag{RBN-R10.1}
```

Then

```math
\boxed{
u\ge15{,}430
\Longrightarrow
Q_J(\gamma)\not\equiv0\pmod D.}
\tag{RBN-R10.2}
```

Conditional on Hercher's Corollary 29 and an imported verification through
$3\cdot2^{69}$, no legal two-Knight cap is integer admissible on any row
capable of supporting a hypothetical nontrivial positive cycle.  Barina's
verification below $2^{71}$ supplies the required range.  More generally, a
CRF-R51 height-one cap on that same imported domain must have at least

```math
\boxed{5{,}091{,}963\text{ Knight intervals}.}
\tag{RBN-R10.3}
```

### Proof

The five coefficients of (RBN-R10.1) are $3$-adic units, so
$s_Q=5$, $H_Q=1$, and
$\ell_3(Q)\ge\lceil(u-5)/5\rceil$.  With $m=10$, RBN-R9 is contradicted
once

```math
\frac{u-5}{5}\log3>
25.2\log3[\log(cu)+0.38]^2+\log\frac{20}{3}.
```

At $u=15{,}430$ the two sides are respectively greater than
$3389.2189$ and less than $3389.0271$; their difference is increasing from
that point onward.  This proves (RBN-R10.2), and CRF-R51 converts nonvanishing
into cap exclusion.  Hercher's Corollary 29 says that verification through
$1536\cdot2^{60}=3\cdot2^{69}$ forces
$u>1.375\times10^{11}$ for every hypothetical nontrivial cycle.  Barina's
imported verification below $2^{71}$ covers that hypothesis and therefore
places the hypothetical-cycle domain beyond the threshold.

For a height-one $k$-interval cap, the distinct endpoint exponents give
$s_Q=2k+1$, $H_Q=1$, and nonzero coefficients in $\{-1,1\}$.  Thus RBN-R9
applies, and rearrangement gives

```math
s_Q>
\frac{u\log3}
{\log3+\mathcal L_m(u)+\log(4u/3)}.
```

At $u_0=1.375\times10^{11}$, using $m=26$ gives a lower bound
$10{,}183{,}925.7\ldots$ for $s_Q$; the bound increases for $u\ge u_0$.
Since $s_Q$ is odd, $s_Q\ge10{,}183{,}927$, proving (RBN-R10.3). $\square$

The imported cycle-domain source is Hercher,
[*There are no Collatz $m$-cycles with $m\le91$*](../../../../references/hercher-no-collatz-m-cycles-m-leq-91.pdf),
Corollary 29.  The unconditional content of RBN-R10 is the positive-$D$ row
threshold (RBN-R10.2); its universal hypothetical-cycle specialization and
(RBN-R10.3) use the Hercher--Barina import just stated.

## 12. RBN-R11 — Plateau-Endpoint Compression And Cost Alternative

**Status: Exact compression proved; the cost conclusion is proved under the
displayed coefficientwise $3$-adic-unit hypothesis.**

Let $[a_j,b_j]$, $1\le j\le K$, be the maximal linear constant-height
intervals of a nonnegative Knight-ordered bridge height profile $H_r$, and
put

```math
h_j=H_{a_j},\qquad M=\max_rH_r,\qquad C_j=2^{M-h_j}.
```

Admissibility implies vanishing at $\gamma$ of the explicit endpoint
polynomial

```math
Q_H^\partial(X)
=(2C_1-C_K)+\sum_{j=2}^K(C_j-C_{j-1})X^{u-a_j},
\tag{RBN-R11.1}
```

with

```math
\#\operatorname{supp}Q_H^\partial\le K,
\qquad
\|Q_H^\partial\|_\infty\le2^{M+1}.
\tag{RBN-R11.2}
```

For internal endpoints the nonzero coefficients are differences of powers
of two.  Their exact $3$-adic valuation is

```math
v_3(2^A-2^B)=
\begin{cases}
0,&|A-B|\text{ odd},\\
1+v_3(|A-B|/2),&|A-B|\text{ even}.
\end{cases}
\tag{RBN-R11.2a}
```

Thus odd height jumps give $3$-adic-unit impulses; the twisted wrap
coefficient is governed by the same formula with its one-step exponent
offset.

If every nonzero coefficient in (RBN-R11.1) is a $3$-adic unit, then

```math
\left\lceil\frac{u-K}{K}\right\rceil\log3
<\mathcal L_m(u)+\log\left(\frac{4K2^{M+1}}3\right).
\tag{RBN-R11.3}
```

In particular, fixed $K$ forces

```math
M\ge\frac{\log_2 3}{K}u-O_K((\log u)^2).
\tag{RBN-R11.4}
```

### Proof

Multiply CRF-R50's endpoint relation by $2^M\gamma^u$ and use
$\gamma^u=2$ modulo $D$.  Adjacent interval endpoints telescope to
(RBN-R11.1), and the coefficient bounds are immediate.  The valuation formula
is the standard lifting-the-exponent identity for $2^{|A-B|}-1$.  Under the
coefficientwise unit hypothesis, apply RBN-R9 with $s_Q\le K$ and
$H_Q\le2^{M+1}$ to obtain (RBN-R11.3); rearrangement gives
(RBN-R11.4). $\square$

## 13. RBN-R12 — Auxiliary Exact Repayment Decompositions

**Status: Proved under the displayed row and cap hypotheses.**

Four further exact reductions accompany the sparse-span theorem.

### RBN-R12a: folded two-wall quotient

Assume $z<u$ and put $m=u-z$.  Splitting the RBN-R7 quotient as

```math
B_Q=B_0+X^mB_1,\qquad \deg B_0<m,\quad\deg B_1<z,
```

gives

```math
Q=(2X^z-3)B_0+(4-3X^{u-z})B_1.
\tag{RBN-R12.1}
```

Moreover,

```math
\operatorname{Res}(2X^z-3,4-3X^{u-z})=\pm D,
\tag{RBN-R12.2}
```

and the associated rank-$u$ two-wall map has Smith form
$\operatorname{diag}(1,\ldots,1,D)$.

Every cap polynomial is positive on the positive real axis.  With

```math
\alpha=(3/2)^{1/z},
\qquad
\beta=(4/3)^{1/(u-z)},
```

$D>0$ is equivalent to $\alpha<\beta$, and (RBN-R12.1) gives the additional
representative-level sign restrictions

```math
B_1(\alpha)>0,
\qquad
B_0(\beta)>0.
\tag{RBN-R12.2a}
```

### RBN-R12b: reciprocal positive representatives

For a cap $J$, put

```math
I_J(X)=\sum_{r\in J}X^r,\qquad B=1+\max J,\qquad
P_J(X)=X^BQ_J(X^{-1})=1-(1-X)I_J(X).
```

If $y=\gamma^{-1}$ and the cap is admissible, then in $\mathbb Z/D\mathbb Z$

```math
(1-y)I_J(y)=1,
\qquad
I_J(y)=2\sum_{r=0}^{u-1}y^r,
\qquad
2I_J(y)=3\sum_{r=0}^{n-1}y^r.
\tag{RBN-R12.2b}
```

Define the positive-coefficient polynomials

```math
H_{2,J}=2\sum_{r=0}^{u-1}X^r-I_J,
\qquad
H_{3,J}=3\sum_{r=0}^{n-1}X^r-2I_J.
```

Then

```math
P_J=(1-X)H_{2,J}+(2X^u-1),
```

```math
2P_J=(1-X)H_{3,J}+(3X^n-1),
\tag{RBN-R12.3}
```

and

```math
2^{u-B}|R_2(Q_J)|
=|\operatorname{Res}(2X^u-1,H_{2,J})|,
```

```math
2^{n-1}3^{n-B}|R_3(Q_J)|
=|\operatorname{Res}(3X^n-1,H_{3,J})|.
\tag{RBN-R12.4}
```

### RBN-R12c: the $J=\{1,3\}$ two-cap

Here $Q_J=\Phi_{10}$ and

```math
|R_2(\Phi_{10})|=
\begin{cases}
11,&\gcd(u,10)=1,\\
31,&\gcd(u,10)=2,\\
81,&\gcd(u,10)=5,\\
1,&\gcd(u,10)=10.
\end{cases}
\tag{RBN-R12.5}
```

The congruences forced by $D\in\{1,11,31\}$ exclude each possibility on
every row where this cap is defined.  Hence

```math
D\nmid R_2(\Phi_{10})
\tag{RBN-R12.6}
```

uniformly on its legal cap domain.

### RBN-R12d: noncoprime operator blocks

If $d=\gcd(n,u)>1$, write $n=dn_0$, $u=du_0$, and
$D_0=2^{n_0}-3^{u_0}$.  Residue classes modulo $d$ give

```math
\operatorname{coker}(m_{2X^z-3})
\cong(\mathbb Z/D_0\mathbb Z)^d,
\qquad
\det(m_{2X^z-3})=\pm D_0^d.
\tag{RBN-R12.7}
```

This operator sees $d$ copies of the reduced modulus $D_0$, not the full
row modulus $D=D_0S_d$; the cyclotomic cofactor $S_d$ remains a separate
noncoprime layer.

### Proof

For RBN-R12a, compare the coefficients of degree at least $u$ in
RBN-R7.3 to get $A_Q=-2B_1$ and substitute.  The binomial resultant is
$\pm D$; evaluation at the common Knight class gives the cyclic cokernel and
hence the Smith form.  For $Q=Q_J$ and $0<x\le1$, each interval contribution
$x^{B-b_\nu-1}-x^{B-a_\nu}$ is nonnegative, while the leading $x^B$ is
positive.  For $x\ge1$, put $y=x^{-1}\le1$; then
$Q_J(x)=x^BP_J(y)$ and
$P_J(y)=1-(1-y)I_J(y)>0$.  Thus $Q_J(x)>0$ for all $x>0$.
Evaluating the two-wall identity at $\alpha$ and $\beta$, and using
$\alpha<\beta$, proves the two sign restrictions.

For RBN-R12b, admissibility gives $P_J(y)=0$.  Since $1-y$ is a unit at every
prime dividing $D$, the two finite geometric series using $y^u=1/2$ and
$y^n=1/3$ prove (RBN-R12.2b).  The two displayed polynomial identities are
the same geometric-series rearrangements.  Reciprocal-root substitution in
the resultant product formulas gives the exact powers of $2$ and $3$ in
(RBN-R12.4).

For RBN-R12c, the cyclotomic resultant formula gives (RBN-R12.5).  Since
$D$ is odd and coprime to $3$, divisibility leaves only $D=1,11,31$.
Reduction modulo $8$ excludes $1$ and $11$.  If $D=31$, reduction modulo
$3$, $16$, and $5$ forces respectively $n$ even, $u\equiv0\pmod4$, and
$n\equiv1\pmod4$, a contradiction.

For RBN-R12d, put $Y=X^d$.  The free decomposition by exponents modulo $d$
is preserved by $2Y^{n_0-u_0}-3$, and RBN-R7.1 applies independently to
each of the $d$ blocks. $\square$

## 14. Exact Boundary Of The Results

- RBN-R1 gives many synchronized reciprocal cuts, but it does not by itself
  bound legal bridge rank or circuit size at any cut.
- RBN-R2 supplies an exact positive sliding measure, but its identities alone
  do not force concentration, isolation, or excessive Green cost.
- RBN-R3 makes the row intersection diagonal at tame primes; its Hensel-depth
  statement still excludes wild primes $p\mid un$.
- RBN-R4.1 is a cap-specific sufficient criterion.  By RBN-R6, its row-wide
  least-factor-degree specialization RBN-R4.2 is unavailable at every
  modulus prime for any positive cap-degree ceiling.
- RBN-R5's all-prime theorem is residue-field structure.  Its factor-degree
  and valuation consequences remain tame; it neither orders the two
  resultants nor controls wild higher prime-power intersection lengths.
- RBN-R6 does not decide whether a legal cap meets the forced linear factor,
  nor whether it meets any off-diagonal factor.
- RBN-R7--RBN-R10 exclude sparse circuits whose every nonzero coefficient is
  a $3$-adic unit and, in particular, every legal two-Knight cap on the
  Hercher--Barina hypothetical-cycle domain.  Content-primitivity alone is
  insufficient.  The row threshold itself does not use that external
  cycle-domain import.
  They do not prove
  either standalone norm statement $D\nmid R_2(Q_J)$ or
  $D\nmid R_3(Q_J)$.
- RBN-R11 turns low plateau rank into either arithmetic exclusion or
  macroscopic height only when its endpoint coefficients are $3$-adic units.
  No theorem here converts the remaining endpoint density or height into an
  RBN-R2/Green contradiction.
- RBN-R12 supplies exact alternative representatives and the reduced
  noncoprime operator blocks; it does not close the noncoprime cofactor layer
  or the all-bridge structural reduction.
- The previously reported finite relation $a_p\le b_p$ is false; both strict
  directions occur. RBN-R3 rewrites the two depths using separate
  off-diagonal valuation sums but supplies no ordering between them.
