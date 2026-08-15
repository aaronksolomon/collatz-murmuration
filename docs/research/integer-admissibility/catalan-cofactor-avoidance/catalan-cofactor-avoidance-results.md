# Catalan Cofactor Avoidance Results

Date: 2026-08-14

Status: active source-results file; no general positive-cycle exclusion
claimed

This file follows the
[research results file standard](../../results-file-standard.md), including
its stable-label, status, scope, derivation, and reusable-named-subresult
rules. Detailed numbered derivations are in
[catalan-cofactor-avoidance-proof.md](./catalan-cofactor-avoidance-proof.md),
and provenance is recorded in
[catalan-cofactor-avoidance-work.md](./catalan-cofactor-avoidance-work.md).

## Common Result Context

Unless stated otherwise, let

```math
u\in\mathbb Z_{\ge3},\qquad
z:=u-1,\qquad
n:=2u-1,\qquad
D:=2^{2u-1}-3^u>1.
\tag{CCA-C.1}
```

Then $\gcd(n,u)=1$, and the distinguished common root is

```math
\alpha:=\frac34\pmod D,
\qquad
\alpha^u=\frac12,
\qquad
\alpha^{u-1}=\frac23.
\tag{CCA-C.2}
```

Let $L=(L_t)_{0\le t\le u}$ be a legal temporal bridge, including
$L_0=L_u=0$. On this row the mechanical increments are $a_0=0$ and
$a_t=1$ for $1\le t<u$, hence $L_1=0$. Define the Knight-ordered heights and
their monotone coordinates by

```math
h_0:=0,
\qquad
h_r:=L_{u-r}\quad(1\le r<u),
\qquad
t_r:=r+h_r.
\tag{CCA-C.3}
```

Legality is equivalent to

```math
0=t_0\le t_1\le\cdots\le t_{u-1}=u-1,
\qquad
0\le h_r\le u-1-r.
\tag{CCA-C.4}
```

The $u$-Apéry representatives and polynomial are

```math
a_r^{\mathrm{Ap}}:=r+uh_r,
\qquad
A_L(Y):=\sum_{r=0}^{u-1}Y^{a_r^{\mathrm{Ap}}}.
\tag{CCA-C.5}
```

To avoid collision with the established descent-boundary polynomial
$B_L(Y)$, define the theorem-local scalar lift

```math
\mathcal B_u(L)
:=
\sum_{r=0}^{u-1}b_r,
\qquad
b_r:=3^r2^{e_r},
\qquad
e_r:=2u-2-2r-h_r.
\tag{CCA-C.6}
```

## Imported Foundations

1. `TB-C.5` and `TB-R5` identify the legal Apéry polynomial and prove
   $C_L(\alpha)=0\iff A_L(\alpha)=0$.
2. `TB-R6` supplies the canonical paired/diagonal resultant factors
   $H_{\mathrm{pair}}^{\mathrm{Ap}}$ and
   $H_{\mathrm{diag}}^{\mathrm{Ap}}$, including ramified row primes.
3. `AOP-R7.2` makes every weight-$u$ length-$(2u-1)$ word primitive because
   $\gcd(2u-1,u)=1$.
4. The legal-language count is the rational-Catalan count imported through
   `SDP-R18.5`--`SDP-R18.9`.

## CCA-R1. Positive Lift And Complete $z=u-1$ Exclusion

**Status: Proved in the common result context.**

The scalar in (CCA-C.6) is an integral lift of the Apéry endpoint:

```math
2^{2u-2}A_L(\alpha)
\equiv
\mathcal B_u(L)
\pmod D.
\tag{CCA-R1.1}
```

**Bound Result.** It satisfies

```math
0<\mathcal B_u(L)\le4^u-3^u,
\qquad
\mathcal B_u(L)\equiv1\pmod2,
\qquad
\mathcal B_u(L)\equiv1\pmod3.
\tag{CCA-R1.2}
```

For $u\ge4$,

```math
4^u-3^u<4D.
\tag{CCA-R1.3}
```

Consequently

```math
\boxed{
A_L(\alpha)\not\equiv0\pmod D
\quad\text{for every legal }L,
}
\tag{CCA-R1.4}
```

and no positive integer cycle occurs on any row $z=u-1$, $u\ge3$.

### Proof

Equation (CCA-C.4) gives $e_r\ge u-1-r\ge0$, so (CCA-C.6) is positive and
integral. Using $\alpha^u=2^{-1}$ gives

```math
2^{2u-2}\alpha^{r+uh_r}
=3^r2^{2u-2-2r-h_r}=b_r,
```

which proves (CCA-R1.1). Setting every $h_r=0$ gives the upper bound
$\sum_r3^r4^{u-1-r}=4^u-3^u$. The terminal term $b_{u-1}=3^{u-1}$ is odd and
every earlier term is even. Modulo $3$, only $b_0=2^{2u-2}\equiv1$ remains.
This proves (CCA-R1.2).

Since

```math
4D-(4^u-3^u)=4^u-3^{u+1}>0
```

for $u\ge4$, (CCA-R1.3) follows. If $D\mid\mathcal B_u(L)$, then
$\mathcal B_u(L)=kD$ with $k\in\{1,2,3\}$. Parity excludes $k=2$, while
$D\equiv2\pmod3$ excludes $k=1$ and $k=3$. For $u=3$, the two legal lifts
are $37$ and $31$, neither divisible by $D=5$. Equation (CCA-R1.1) proves
(CCA-R1.4). The imported endpoint and primitivity statements give the cycle
conclusion. $\square$

## CCA-R2. Bounded-Multiple Separator

**Status: Proved as an abstract arithmetic lemma.**

**Bound Result.**

Let $D,N,M,K\in\mathbb Z_{>0}$ with $K\ge2$. If

```math
D\mid N,
\qquad
0<N<KD,
\qquad
N\not\equiv kD\pmod M
\quad(1\le k<K),
\tag{CCA-R2.1}
```

then no such $N$ exists. Equivalently, an endpoint obstruction admitting a
positive lift $N$ is excluded once its finitely many possible quotient levels
$N=kD$ are all ruled out modulo one auxiliary modulus.

### Proof

Divisibility and the strict bound force $N=kD$ for some
$1\le k<K$, contradicting the last condition. $\square$

## CCA-R3. Plane-Tree Language And Integral Near-Kernel

**Status: Proved in the common result context.**

Put

```math
\delta_r:=t_{r+1}-t_r\quad(0\le r<u-1),
\qquad
\delta_{u-1}:=0.
\tag{CCA-R3.1}
```

Then

```math
\delta_r\ge0,
\qquad
\sum_{r=0}^{u-1}\delta_r=u-1,
\qquad
h_r=\sum_{j=0}^{r-1}(\delta_j-1)\ge0.
\tag{CCA-R3.2}
```

Thus $(\delta_0,\ldots,\delta_{u-1})$ is exactly the Łukasiewicz outdegree
word of a rooted plane tree on $u$ vertices, and

```math
|\operatorname{Legal}(u,u-1)|
=\frac1u\binom{2u-2}{u-1}
=C_{u-1}.
\tag{CCA-R3.3}
```

The weights in (CCA-C.6) obey

```math
2^{\delta_r+1}b_{r+1}=3b_r
\quad(0\le r<u-1),
\qquad
2b_0-3b_{u-1}=D.
\tag{CCA-R3.4}
```

### Proof

Equations (CCA-R3.1)--(CCA-R3.2) are the telescoping form of (CCA-C.4), with
the standard Łukasiewicz partial-sum condition and terminal sum $-1$ after
subtracting one from every outdegree. This is the rooted plane-tree bijection
and gives the Catalan count. Finally,
$e_r-e_{r+1}=1+\delta_r$ proves the first recurrence, while direct
substitution of $b_0=2^{2u-2}$ and $b_{u-1}=3^{u-1}$ proves the seam identity.
$\square$

## CCA-R4. Diagonal-Free Cyclotomic Support Decomposition

**Status: Proved when $D$ is squarefree.**

Define

```math
\mathscr P_{2,L}(X):=\sum_{r=0}^{u-1}b_rX^r,
\qquad
\mathscr P_{3,L}(X):=\sum_{r=0}^{u-1}b_rX^{t_r},
\qquad
U_j(X):=\frac{X^j-1}{X-1}.
\tag{CCA-R4.1}
```

The diagonal-free resultants

```math
\Omega_2(L):=\operatorname{Res}(\mathscr P_{2,L},U_u),
\qquad
\Omega_3(L):=\operatorname{Res}(\mathscr P_{3,L},U_{u-1}),
```

```math
\Omega_\cap(L):=gcd(|\Omega_2(L)|,|\Omega_3(L)|)
\tag{CCA-R4.2}
```

are nonzero and satisfy

```math
\gcd(6,\Omega_2(L)\Omega_3(L))=1.
\tag{CCA-R4.3}
```

If $D$ is squarefree, then

```math
\boxed{
H_{\mathrm{diag}}^{\mathrm{Ap}}(L)
=\gcd(D,\mathcal B_u(L)),
}
\tag{CCA-R4.4}
```

and

```math
\boxed{
H_{\mathrm{pair}}^{\mathrm{Ap}}(L)
=\gcd\!\left(D,\mathcal B_u(L)\Omega_\cap(L)\right).
}
\tag{CCA-R4.5}
```

Hence, with

```math
m_L:=\frac{D}{\gcd(D,\mathcal B_u(L))}>1,
\tag{CCA-R4.6}
```

the complete false-cover condition is exactly

```math
H_{\mathrm{pair}}^{\mathrm{Ap}}(L)=D
\iff
m_L\mid\Omega_\cap(L).
\tag{CCA-R4.7}
```

For a binary twist $\xi^u=1$, $\xi\ne1$, and a ternary twist
$\eta^{u-1}=1$, $\eta\ne1$, the two off-root conditions are

```math
\sum_{r=0}^{u-1}b_r\xi^r=0,
\qquad
\sum_{r=0}^{u-1}b_r\eta^{t_r}=0.
\tag{CCA-R4.8}
```

### Proof

Put $Y=\alpha X$. On $F_2(Y)=0$, one has $X^u=1$ and
$2^{2u-2}A_L(\alpha X)=\mathscr P_{2,L}(X)$. On $F_3(Y)=0$, one has
$X^{u-1}=1$ and the same expression equals $\mathscr P_{3,L}(X)$. The common
distinguished root is $X=1$, where both polynomials equal $\mathcal B_u(L)$.

Modulo $2$, both polynomials equal $X^{u-1}$; modulo $3$, both equal $1$.
Their resultants with the displayed geometric sums are therefore nonzero and
units modulo $6$, proving (CCA-R4.3). Primewise for $p\mid D$, the root
$X=1$ supplies both full resultants exactly when $p\mid\mathcal B_u(L)$. If
$p\nmid\mathcal B_u(L)$, divisibility of $\Omega_2$ and $\Omega_3$ detects
nontrivial roots on the respective sides. This remains true when $p\mid u$
or $p\mid u-1$: any extra multiplicity at $X=1$ contributes nothing because
the polynomial value there is nonzero. Squarefreeness converts this support
statement into (CCA-R4.4)--(CCA-R4.5). Equation (CCA-R1.4) makes $m_L>1$;
(CCA-R4.7)--(CCA-R4.8) follow. $\square$

## CCA-R5. Injective Two-Adic Lift Decoder And Extremes

**Status: Proved in the common result context.**

The exponents in (CCA-C.6) satisfy

```math
e_r-e_{r+1}=1+\delta_r\ge1,
\qquad
e_{u-1}=0,
\qquad
e_0=2u-2.
\tag{CCA-R5.1}
```

Starting from $R_{u-1}:=\mathcal B_u(L)$, define for
$r=u-1,u-2,\ldots,0$

```math
e_r=v_2(R_r),
\qquad
R_{r-1}:=R_r-3^r2^{e_r}.
\tag{CCA-R5.2}
```

Then $R_{-1}=0$ and

```math
h_r=2u-2-2r-e_r.
\tag{CCA-R5.3}
```

Consequently

```math
\boxed{L\longmapsto\mathcal B_u(L)\text{ is injective}.}
\tag{CCA-R5.4}
```

**Bound Result.** Its exact extremes are

```math
\mathcal B_{\min}(u)
=4^{u-1}+3^u-3\cdot2^{u-1},
\qquad
\mathcal B_{\max}(u)=4^u-3^u.
\tag{CCA-R5.5}
```

The maximum is attained by $h_r=0$ for every $r$, and the minimum by
$h_0=0$, $h_r=u-1-r$ for $1\le r<u$.

### Proof

Strict decrease in (CCA-R5.1) makes $3^r2^{e_r}$ the unique term of least
two-adic valuation in $R_r$. Thus (CCA-R5.2) recovers every exponent, then
(CCA-R5.3) recovers every height. Coordinatewise monotonicity of
(CCA-C.6), together with (CCA-C.4), gives the two extremizers. Summing their
geometric series gives (CCA-R5.5). $\square$

## CCA-R6. Finite Quotient Levels For A Global Split Signature

**Status: Proved when $D$ is squarefree and
$H_{\mathrm{pair}}^{\mathrm{Ap}}(L)=D$.**

**Bound Result.**

Let $S_{\mathrm{off}}(L)$ be the set of primes with off-diagonal local state
and put

```math
m:=\prod_{p\in S_{\mathrm{off}}(L)}p.
\tag{CCA-R6.1}
```

Then $m>1$, every prime dividing $D/m$ is diagonal, and there is an integer
$k\ge1$ such that

```math
\mathcal B_u(L)=\frac{kD}{m},
\qquad
\frac{m\mathcal B_{\min}(u)}D
\le k\le
\frac{m\mathcal B_{\max}(u)}D.
\tag{CCA-R6.2}
```

Moreover,

```math
k\equiv1\pmod2,
\qquad
k\equiv2m\pmod3,
\qquad
\gcd(k,m)=1.
\tag{CCA-R6.3}
```

For each fixed off-prime product $m$, only finitely many quotient levels $k$
can support a complete paired cover, and each level decodes to at most one
legal profile by `CCA-R5`.

### Proof

Every non-off prime is diagonal under complete paired coverage, so
$D/m\mid\mathcal B_u(L)$, giving (CCA-R6.2) and its bounds. Parity and
reduction modulo $3$ use `CCA-R1.2` and $D\equiv2\pmod3$. If $p\mid m$, the
off condition gives $p\nmid\mathcal B_u(L)$; squarefreeness and
$\mathcal B_u(L)=kD/m$ then give $p\nmid k$. This proves (CCA-R6.3). $\square$

## CCA-R7. Generalized Collatz Decoder

**Status: Proved as an exact necessary-and-sufficient decoder subject to the
displayed residual legality conditions.**

Put $N:=2u-1$ and fix a candidate level

```math
B:=\frac{k}{m}(2^N-3^u)\in\mathbb Z_{>0},
\qquad
k\equiv1\pmod2.
\tag{CCA-R7.1}
```

Set $a_{u-1}:=k$ and recursively define

```math
a_{r-1}:=3a_r+m2^{v_2(a_r)}
\qquad(1\le r<u).
\tag{CCA-R7.2}
```

For $0\le r<u$, put

```math
R_r^{(m,k)}
:=\frac{k2^N-3^{r+1}a_r}{m},
\qquad
\epsilon_r:=v_2(a_r),
\qquad
h_r^{(m,k)}:=N-1-2r-\epsilon_r.
\tag{CCA-R7.2a}
```

If $B=\mathcal B_u(L)$ for a legal profile, then the accumulated valuations
reproduce (CCA-R5.2), satisfy the legal height inequalities, and obey

```math
a_0=\frac{2k-m}{3}\,2^{N-1}.
\tag{CCA-R7.3}
```

Conversely, (CCA-R7.2)--(CCA-R7.3) reconstruct the unique legal profile with
lift $B$ exactly when

```math
R_r^{(m,k)}\in\mathbb Z_{>0},
\qquad
v_2(R_r^{(m,k)})=\epsilon_r<N,
\tag{CCA-R7.3a}
```

for every $r$, and the heights in (CCA-R7.2a) satisfy (CCA-C.4). The endpoint
(CCA-R7.3) is equivalent to $R_0^{(m,k)}=2^{N-1}$, after which the final
subtraction leaves zero.

For odd $q$, define

```math
\tau_m(q):=
\frac{3q+m}{2^{v_2(3q+m)}}.
\tag{CCA-R7.4}
```

A necessary endpoint condition is

```math
\boxed{
\tau_m^{u-1}(k)
=operatorname{odd}\!\left(\frac{2k-m}{3}\right).
}
\tag{CCA-R7.5}
```

### Proof

If $R_r$ is the residual in (CCA-R5.2), induction gives

```math
mR_r=k2^N-3^{r+1}a_r.
```

Subtracting $3^r2^{v_2(R_r)}$ yields (CCA-R7.2); legal decoding ensures
$v_2(R_r)=v_2(a_r)<N$. At $r=0$, the required residual is
$R_0=2^{N-1}$, which gives (CCA-R7.3). Reversing these identities proves the
converse under the explicit residual and legality conditions. Writing
$a_r=2^{E_r}q_r$ with $q_r$ odd gives
$q_{r-1}=\tau_m(q_r)$, and taking odd parts in (CCA-R7.3) proves
(CCA-R7.5). $\square$

## CCA-R8. Complete Exclusion Of The Single-$5$ Off Signature

**Status: Proved for squarefree $D$, $u\ge7$, and a hypothetical complete
paired cover whose off-prime set is exactly $\{5\}$.**

If $5\mid D$, then $u\equiv3\pmod4$ and $D\equiv5\pmod {25}$. Under the
single-$5$ hypothesis, `CCA-R6` forces

```math
k=7,
\qquad
\mathcal B_u(L)=\frac75D.
\tag{CCA-R8.1}
```

But

```math
7\mapsto13\mapsto11\mapsto19\mapsto31\mapsto49\mapsto19
\tag{CCA-R8.2}
```

under $\tau_5$, whereas

```math
\operatorname{odd}\!\left(\frac{2\cdot7-5}{3}\right)=3.
\tag{CCA-R8.3}
```

Therefore (CCA-R7.5) fails for every $u$, and

```math
\boxed{
S_{\mathrm{off}}(L)=\{5\}
\Longrightarrow
H_{\mathrm{pair}}^{\mathrm{Ap}}(L)<D.
}
\tag{CCA-R8.4}
```

### Proof

Modulo $5$, direct periodicity gives $5\mid D$ iff $u\equiv3\pmod4$.
Since $D_{u+4}\equiv6D_u\pmod {25}$ and $D_3=5$, one has
$D\equiv5\pmod {25}$ on this progression. Further,

```math
\mathcal B_{\min}(u)>\frac D2,
\qquad
\mathcal B_{\max}(u)<\frac{13}5D
\quad(u\ge7).
```

Thus (CCA-R6.2) gives $5/2<k<13$. The conditions in (CCA-R6.3) reduce the
remaining integers to $k=7$. The orbit in (CCA-R8.2) enters the displayed
$3$-cycle and never reaches the required odd endpoint in (CCA-R8.3),
contradicting `CCA-R7.5`. $\square$

## Open Boundary

The actual endpoint problem is already closed on $z=u-1$ by `CCA-R1`.
For the resultant method, the squarefree false-cover conjecture remains

```math
m_L\nmid\Omega_\cap(L)
\qquad\text{for every legal }L.
\tag{CCA-O.1}
```

`CCA-R8` closes only the off-prime set $\{5\}$. No result here excludes every
single large off prime, any multiple-off-prime synchronization, nonsquarefree
prime-power false covers, or the corresponding phenomena on rows other than
$z=u-1$.

## Source Map

| Result | Sources |
|---|---|
| `CCA-R1`--`CCA-R3` | `TB-C.5`, `TB-R5`; legal bridge/Apéry specialization; audited theory return |
| `CCA-R4` | `TB-R6`; diagonal removal by $Y=\alpha X$; audited theory return |
| `CCA-R5`--`CCA-R7` | strict two-adic exponent order and residual decoder; audited theory return |
| `CCA-R8` | `CCA-R5`--`CCA-R7`; exact $\tau_5$ orbit |
