# Reciprocal-Band And Local-Norm Results

Status: canonical exact-results note for RBN-R1--RBN-R4  
Date: 2026-07-18

This file records four audited consequences of the cycle-height,
reciprocal-cylinder, and prime-local resultant frameworks.  Every theorem is
conditional only on the hypothetical-cycle or row hypotheses stated below.
No result in this file excludes all nontrivial positive cycles.

Imported cylinder and cycle-height inputs are proved in
[`wall-unification-results.md`](../wall-unification/wall-unification-results.md)
and
[`constrained-rho-families-results.md`](../constrained-rho-families/constrained-rho-families-results.md).
RBN-R1--RBN-R4 are indexed in
[`../../theory-result-index.md`](../../theory-result-index.md).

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

## 6. Exact Boundary Of The Results

- RBN-R1 gives many synchronized reciprocal cuts, but it does not bound the
  legal bridge rank or circuit size at any cut.
- RBN-R2 supplies an exact positive sliding measure, but its identities alone
  do not force concentration, isolation, or excessive Green cost.
- RBN-R3 makes the row intersection diagonal at tame primes; a cap can still
  vanish at off-diagonal roots, and the wild primes $p\mid un$ remain outside
  the theorem.
- RBN-R4 is a sufficient criterion.  It supplies no obstruction when every
  prime divisor of $D$ has a low-degree factor of $X^u-2$ meeting the cap.
- The finite PLC-E1 relation $a_p\le b_p$ is not promoted here.  RBN-R3
  rewrites it as a comparison of two off-diagonal valuation sums but does not
  prove that comparison.
