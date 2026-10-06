# Catalan Cofactor Avoidance Results

Date opened: 2026-08-14; maintained through 2026-08-15

Status: active source-results file; no general positive-cycle exclusion
claimed

This file follows the
[research results file standard](../../../../results-file-standard.md), including
its stable-label, status, scope, derivation, and reusable-named-subresult
rules. Detailed numbered derivations are in
[catalan-cofactor-avoidance-proof.md](../proofs/catalan-cofactor-avoidance-proof.md),
and provenance is recorded in
[catalan-cofactor-avoidance-work.md](../work/catalan-cofactor-avoidance-work.md).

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

## Near-Critical Result Context

Results `CCA-R9`--`CCA-R14` leave the special row $z=u-1$ and instead use

```math
0<z:=n-u\le u,
\qquad
D:=2^n-3^u>0,
\qquad
\gcd(u,z)=1.
\tag{CCA-NC-C.1}
```

Put

```math
\lambda_3:=\log_2 3,
\qquad
\varepsilon_{n,u}:=n-u\lambda_3,
\qquad
\bar\varepsilon_{n,u}:=\frac{\varepsilon_{n,u}}u,
\qquad
\Lambda_{n,u}:=2^{\varepsilon_{n,u}}.
\tag{CCA-NC-C.2}
```

For the mechanical increments and prefixes, write

```math
a_t:=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-\left\lfloor\frac{tz}{u}\right\rfloor,
\qquad
U_t:=\left\lfloor\frac{tz}{u}\right\rfloor.
\tag{CCA-NC-C.3}
```

Let $L=(L_t)_{0\le t\le u}$ be a legal temporal bridge with
$L_0=L_u=0$. Its zero gaps and rooted one-positions are

```math
g_t=a_t+L_t-L_{t+1},
\qquad
j_t=t+U_t-L_t
\quad(0\le t<u).
\tag{CCA-NC-C.4}
```

Thus $0\le L_t\le U_t$. Write $\rho(L)$ for the canonical rooted
translation numerator and put

```math
\omega_t:=2^{t+U_t}3^{u-1-t},
\qquad
\rho_{\mathrm{mech}}(n,u):=\sum_{t=0}^{u-1}\omega_t
=D m_{\mathrm{mech}}(n,u),
\tag{CCA-NC-C.5}
```

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
:=\rho_{\mathrm{mech}}(n,u)-\rho(L),
\qquad
\sigma(L):=|\{t:L_t>0\}|.
\tag{CCA-NC-C.6}
```

Here $[x]_m$ is the least nonnegative residue of $x$ modulo $m$, and
$\lceil y\rceil_+:=\max\{0,\lceil y\rceil\}$. If $D\mid\rho(L)$, put
$x_0:=\rho(L)/D$ and let $x_t$ be the odd state immediately before temporal
odd phase $t$.

## CCA-R9. Strict-Record Height Lift And Least-State Root

**Status: Proved in the near-critical result context on strict upper-record
rows.**

Assume

```math
n=\lceil u\lambda_3\rceil,
\qquad
\eta_+(u)<\eta_+(q)
\quad(1\le q<u),
\qquad
\eta_+(q):=\lceil q\lambda_3\rceil-q\lambda_3.
```

Then

```math
\boxed{
t+U_t=\lfloor t\lambda_3\rfloor,
\qquad
j_t=\lfloor t\lambda_3\rfloor-L_t
\quad(0\le t<u).}
\tag{CCA-R9.1}
```

The rooted numerator has the exact positive height lift

```math
\boxed{
\rho(L)
=3^{u-1}
\sum_{t=0}^{u-1}
2^{-L_t-\{t\lambda_3\}}.}
\tag{CCA-R9.2}
```

With the imported AOP mechanical envelope

```math
\mathcal M_u
:=\frac13\sum_{t=0}^{u-1}2^{-\{t\lambda_3\}},
```

integer admissibility gives

```math
\boxed{
\frac{\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)}{3^u}
+(\Lambda_{n,u}-1)x_0
=\mathcal M_u.}
\tag{CCA-R9.3}
```

Moreover,

```math
\boxed{x_t>x_0\quad(1\le t<u),}
\tag{CCA-R9.4}
```

so the canonical bridge root is the unique least state and $x_0=x_{\min}$.

### Proof

Here $\varepsilon_{n,u}=\eta_+(u)$. For $0<t<u$,

```math
0<\frac{t\varepsilon_{n,u}}u
<\eta_+(t),
```

so adding $t\varepsilon_{n,u}/u$ to $t\lambda_3$ does not cross the next
integer. Since $t+U_t=\lfloor tn/u\rfloor$, this proves (CCA-R9.1).
Substitution into
$\rho(L)=\sum_t2^{j_t}3^{u-1-t}$ gives (CCA-R9.2). Subtracting its
$L=0$ specialization and using
$D=3^u(\Lambda_{n,u}-1)$ gives (CCA-R9.3); this is the bridge-height form of
the imported AOP full-return identity, not a second endpoint obstruction.

For $1\le t<u$, positivity of the affine prefix source gives

```math
2^{j_t}x_t>3^tx_0,
\qquad
\frac{3^t}{2^{j_t}}
=2^{L_t+\{t\lambda_3\}}>1.
```

This proves (CCA-R9.4). $\square$

## CCA-R10. Coprime Mechanical Envelope And Row Restriction

**Status: Proved in the near-critical result context; the cycle-facing
restriction imports the verified basin below $2^{71}$ and the all-row
zero-bridge exclusion `CRF-F7.1`.**

**Bound Result.** Put

```math
\operatorname{Geom}_u^{(-)}
:=\sum_{k=0}^{u-1}2^{-k/u}
=\frac1{2(1-2^{-1/u})}.
```

Then the canonical mechanical floor obeys

```math
m_{\mathrm{mech}}(n,u)
=\frac1{3(\Lambda_{n,u}-1)}
\sum_{t=0}^{u-1}
2^{t\bar\varepsilon_{n,u}-[tz]_u/u},
\tag{CCA-R10.1}
```

and hence

```math
\boxed{
\frac{\operatorname{Geom}_u^{(-)}}{3(\Lambda_{n,u}-1)}
\le m_{\mathrm{mech}}(n,u)
<m_{\mathrm{mech}}^+(n,u)
:=
\frac{\Lambda_{n,u}}
{6(1-2^{-1/u})(\Lambda_{n,u}-1)}.}
\tag{CCA-R10.2}
```

For any hypothetical nontrivial positive cycle on the row, if
$6\cdot2^{71}(1-2^{-1/u})>1$, then necessarily

```math
\boxed{
\varepsilon_{n,u}
<-\log_2\!\left(
1-\frac1{6\cdot2^{71}(1-2^{-1/u})}
\right).}
\tag{CCA-R10.3}
```

At $u=137{,}528{,}045{,}312$, this gives

```math
\boxed{
\bar\varepsilon_{n,u}
<1.46915675194\times10^{-22}.}
\tag{CCA-R10.4}
```

### Proof

Since $t+U_t=tn/u-[tz]_u/u$,

```math
\frac{2^{t+U_t}}{3^t}
=2^{t\bar\varepsilon_{n,u}-[tz]_u/u}.
```

Division of the $L=0$ numerator by
$D=3^u(\Lambda_{n,u}-1)$ proves (CCA-R10.1). Coprimality makes the residues
$[tz]_u$ a permutation of $0,\ldots,u-1$, while
$1\le2^{t\bar\varepsilon_{n,u}}<\Lambda_{n,u}$. Summation proves
(CCA-R10.2).

A cycle-facing bridge is nonzero by `CRF-F7.1`, so
$2^{71}\le x_{\min}<m_{\mathrm{mech}}<m_{\mathrm{mech}}^+$. The last
inequality is equivalent to
$2^{\varepsilon_{n,u}}
<(1-[6\cdot2^{71}(1-2^{-1/u})]^{-1})^{-1}$, proving (CCA-R10.3). Direct
interval evaluation gives (CCA-R10.4). $\square$

## CCA-R11. First Surviving Record-Row State And Low-Height Bounds

**Status: Proved for the displayed row, conditional on the imported verified
basin below $2^{71}$; the first-survivor designation imports `IA-R9.0`, and
the support refinement also imports `SDP-R18l`.**

**Bound Result.** Let

```math
(n,u)=(217{,}976{,}794{,}617, 137{,}528{,}045{,}312),
\qquad
z=80{,}448{,}749{,}305.
\tag{CCA-R11.1}
```

This is a strict upper-record row. Its preceding lower convergent is

```math
(n_-,u_-)
=(103{,}768{,}467{,}013, 65{,}470{,}613{,}321),
\qquad
nu_--un_-=1.
```

The preceding upper-record row is

```math
(n_{\mathrm{prev}},u_{\mathrm{prev}})
=(114{,}208{,}327{,}604, 72{,}057{,}431{,}991),
```

with $u_{\mathrm{prev}}<1.375\times10^{11}<u$. Thus `IA-R9.0` makes
(CCA-R11.1) the first upper-record row surviving the imported odd-period
floor.

The mechanical floor satisfies

```math
\boxed{
3.67977806587219\times10^{22}
<m_{\mathrm{mech}}(n,u)
<3.67977806587550\times10^{22}
<0.974029144\cdot2^{75}.}
\tag{CCA-R11.2}
```

Consequently every hypothetical cycle on this row obeys

```math
\boxed{2^{71}\le x_{\min}<2^{75}.}
\tag{CCA-R11.3}
```

For its legal bridge,

```math
m_{\mathrm{mech}}(n,u)-x_{\min}
=\frac{\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)}D
>\frac{\sigma(L)}{12(\Lambda_{n,u}-1)}.
\tag{CCA-R11.4}
```

The imported support floor $\sigma(L)\ge1867$ therefore sharpens
(CCA-R11.3) to

```math
\boxed{
x_{\min}<3.67977804856259\times10^{22}.}
\tag{CCA-R11.5}
```

For $h\ge0$, put
$\operatorname{low}_h(L):=|\{t:L_t\le h\}|$. Then

```math
\boxed{
\operatorname{low}_h(L)
\ge
\left\lceil
\frac{
3(\Lambda_{n,u}-1)2^{71}
-2^{-(h+1)}\Lambda_{n,u}\operatorname{Geom}_u^{(-)}
}{1-2^{-(h+1)}}
\right\rceil_+.}
\tag{CCA-R11.6}
```

In particular,

```math
\boxed{
\operatorname{low}_3(L)\ge176{,}343{,}262,
\qquad
\operatorname{low}_4(L)\ge3{,}370{,}832{,}656.}
\tag{CCA-R11.7}
```

### Proof

The continued-fraction expansion of $\lambda_3$ has the displayed adjacent
lower and upper convergents, which proves the strict-record assertion. Direct
interval evaluation of (CCA-R10.2) proves (CCA-R11.2), and `CCA-R9` plus the
verified basin gives (CCA-R11.3).

On a strict-record row,

```math
\frac{\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)}D
=\frac1{3(\Lambda_{n,u}-1)}
\sum_t2^{-\{t\lambda_3\}}(1-2^{-L_t}).
```

Each positive-height term exceeds $1/4$, proving (CCA-R11.4) and then
(CCA-R11.5). Finally, with $q_h:=2^{-(h+1)}$, (CCA-R9.2) and
(CCA-R10.2) give

```math
3(\Lambda_{n,u}-1)x_{\min}
\le q_h\Lambda_{n,u}\operatorname{Geom}_u^{(-)}
+(1-q_h)\operatorname{low}_h(L).
```

Use $x_{\min}\ge2^{71}$ and evaluate at $h=3,4$ to obtain
(CCA-R11.6)--(CCA-R11.7). $\square$

## CCA-R12. Canonical Prefix-Cut Lifts Decode Actual States

**Status: Proved for every positive integer-admissible rooted word; no
strict-record or coprimality hypothesis is required.**

Let a physical prefix of length $N$ contain $K$ one-bits, and write
$w_{<N}:=(w_0,\ldots,w_{N-1})$ for that prefix. Define the canonical positive
wrap lift

```math
\operatorname{Lift}_{N,K}^{\mathrm{cut}}(w)
:=
\sum_{t<K}2^{j_t+n-N}3^{K-1-t}
+\sum_{t\ge K}2^{j_t-N}3^{u+K-1-t}.
\tag{CCA-R12.1}
```

Then

```math
\boxed{
\operatorname{Lift}_{N,K}^{\mathrm{cut}}(w)
=\frac{3^K\rho(w)+D\rho(w_{<N})}{2^N}.}
\tag{CCA-R12.2}
```

If $\rho(w)=Dx_0$, then

```math
\boxed{
\frac{\operatorname{Lift}_{N,K}^{\mathrm{cut}}(w)}D
=\frac{3^Kx_0+\rho(w_{<N})}{2^N}
=x_N.}
\tag{CCA-R12.3}
```

Thus every lift in the canonical single-cut family (CCA-R12.1) has an actual
cycle state as its quotient; under the verified basin that quotient is at
least $2^{71}$.

### Proof

In $3^K\rho(w)$, every $t<K$ term contains a factor $3^u$. Substitute
$3^u=2^n-D$, divide by $2^N$, and collect the correction as
$D\rho(w_{<N})$.
This proves (CCA-R12.2). The affine prefix identity proves
(CCA-R12.3). $\square$

## CCA-R13. Legal Cap Tail Bound And Dyadic Lattice

**Status: Proved on strict upper-record rows in the near-critical result
context.**

**Bound Result.** For $B\in\mathbb Z_{\ge0}$, use the canonical truncation

```math
L_t^{[B]}:=\min\{L_t,B\},
\qquad
\Delta_B^{\mathrm{cap}}(L)
:=\rho(L^{[B]})-\rho(L)\ge0.
\tag{CCA-R13.1}
```

Truncation preserves legality, and

```math
\boxed{
0\le
\frac{\Delta_B^{\mathrm{cap}}(L)}D
<2^{-B}m_{\mathrm{mech}}(n,u)
<\theta_B^{\mathrm{cap}},
\qquad
\theta_B^{\mathrm{cap}}
:=2^{-B}m_{\mathrm{mech}}^+(n,u).}
\tag{CCA-R13.2}
```

Put

```math
t_{\mathrm{cap}}(B)
:=\left\lceil\frac{(B+1)u}{z}\right\rceil.
```

Then

```math
\boxed{
2^{t_{\mathrm{cap}}(B)}
\mid\Delta_B^{\mathrm{cap}}(L).}
\tag{CCA-R13.3}
```

If $D\mid\rho(L)$ and $\theta_B^{\mathrm{cap}}<1$, then

```math
\boxed{
\begin{aligned}
[\rho(L^{[B]})]_D
&=\Delta_B^{\mathrm{cap}}(L),\\
0&\le[\rho(L^{[B]})]_D
<\theta_B^{\mathrm{cap}}D,\\
2^{t_{\mathrm{cap}}(B)}
&\mid[\rho(L^{[B]})]_D,\\
x_{\min}
&=\left\lfloor\frac{\rho(L^{[B]})}{D}\right\rfloor.
\end{aligned}}
\tag{CCA-R13.4}
```

On the row (CCA-R11.1), the certified cap parameters are

| $B$ | $t_{\mathrm{cap}}(B)$ | upper bound for $\theta_B^{\mathrm{cap}}$ |
|---:|---:|---:|
| $75$ | $130$ | $0.974029144$ |
| $78$ | $136$ | $0.121753643$ |
| $80$ | $139$ | $0.030438411$ |
| $82$ | $142$ | $0.007609603$ |

In particular,

```math
\boxed{
[\rho(L^{[80]})]_D
\in2^{139}\mathbb Z_{\ge0},
\qquad
0\le[\rho(L^{[80]})]_D<0.030439D.}
\tag{CCA-R13.5}
```

The permitted target set has cardinality at most

```math
1+\left\lfloor\frac{0.030439D}{2^{139}}\right\rfloor.
\tag{CCA-R13.6}
```

### Proof

The inequality
$\min\{L_{t+1},B\}\le\min\{L_t,B\}+a_t$ proves cap legality. For
$L_t>B$, the changed numerator term is

```math
2^{t+U_t-L_t}3^{u-1-t}(2^{L_t-B}-1)
<2^{-B}\omega_t.
```

Summation proves (CCA-R13.2). If $L_t>B$, then
$U_t\ge B+1$, hence $t\ge t_{\mathrm{cap}}(B)$; also
$j_t=t+U_t-L_t\ge t$. Every changed term is therefore divisible by the
power in (CCA-R13.3).

Under closure,
$\rho(L^{[B]})=Dx_{\min}+\Delta_B^{\mathrm{cap}}(L)$. If
$\theta_B^{\mathrm{cap}}<1$, (CCA-R13.2) places the correction in $[0,D)$,
which proves (CCA-R13.4). Direct interval evaluation proves the table and
(CCA-R13.5)--(CCA-R13.6). $\square$

## CCA-R14. Seventy-Six-Phase Least-State Decoder

**Status: Proved for the row (CCA-R11.1), conditional on integer
admissibility; the displayed state interval imports the same basin and support
floors as `CCA-R11`.**

**Bound Result.** Since $t_{\mathrm{cap}}(43)=76$, one has $U_t\le43$ for
$0\le t<76$. Define, with odd powers inverted modulo $2^{76}$,

```math
\operatorname{dec}_{76}(L)
:=
\left[
-\sum_{t=0}^{75}
2^{t+U_t-L_t}3^{-t-1}
\right]_{2^{76}}.
\tag{CCA-R14.1}
```

Then the first $76$ temporal heights determine the entire least state:

```math
\boxed{x_{\min}=\operatorname{dec}_{76}(L).}
\tag{CCA-R14.2}
```

Necessarily,

```math
\boxed{
2^{71}
\le\operatorname{dec}_{76}(L)
<3.679778048563\times10^{22}
<2^{75}.}
\tag{CCA-R14.3}
```

### Proof

For $t\ge76$, (CCA-NC-C.4) gives $j_t\ge t$, so those numerator terms
vanish modulo $2^{76}$. Since $n>76$,
$D\equiv-3^u\pmod{2^{76}}$. Multiplying the remaining numerator terms by
$D^{-1}\equiv-3^{-u}$ gives (CCA-R14.1), hence
$x_{\min}\equiv\operatorname{dec}_{76}(L)\pmod{2^{76}}$. The strict bound
$x_{\min}<2^{75}$ in `CCA-R11` identifies the least nonnegative residue with
the integer itself. The refined interval is (CCA-R11.5). $\square$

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

Results `CCA-R9`--`CCA-R14` do not exclude the record row (CCA-R11.1). For a
fixed cap $B$ with $\theta_B^{\mathrm{cap}}<1$, define

```math
\operatorname{Target}_B^{\mathrm{cap}}
:=
\left\{
2^{t_{\mathrm{cap}}(B)}q:
q\in\mathbb Z_{\ge0},
\quad
2^{t_{\mathrm{cap}}(B)}q
<\theta_B^{\mathrm{cap}}D
\right\}.
```

A cycle requires a legal capped bridge $K$ with
$[\rho(K)]_D\in\operatorname{Target}_B^{\mathrm{cap}}$ and a legal extension $L$
satisfying the exact cap condition $L^{[B]}=K$ and

```math
\rho(K)-\rho(L)=[\rho(K)]_D.
```

No theorem here proves cap-residue avoidance or tail nonrealizability. The
local decoder likewise gives an exact necessary state, not an exclusion of
all compatible prefixes.

## Source Map

| Result | Sources |
|---|---|
| `CCA-R1`--`CCA-R3` | `TB-C.5`, `TB-R5`; legal bridge/Apéry specialization; audited theory return |
| `CCA-R4` | `TB-R6`; diagonal removal by $Y=\alpha X$; audited theory return |
| `CCA-R5`--`CCA-R7` | strict two-adic exponent order and residual decoder; audited theory return |
| `CCA-R8` | `CCA-R5`--`CCA-R7`; exact $\tau_5$ orbit |
| `CCA-R9` | `AOP-R21`, `AOP-R22`, and `AOP-R32`; legal bridge position identity; audited near-critical return |
| `CCA-R10` | `IA-R2.28`, `IA-R7.1`, `CRF-F7.1`; coprime mechanical-weight permutation |
| `CCA-R11` | `CCA-R9`--`CCA-R10`, `IA-R9.0`, `SDP-R18l`, and the imported verified basin below $2^{71}$ |
| `CCA-R12` | exact affine prefix identity and $2^n=3^u+D$ |
| `CCA-R13`--`CCA-R14` | canonical bridge truncation, `CCA-R10`--`CCA-R11`, and audited near-critical return |
