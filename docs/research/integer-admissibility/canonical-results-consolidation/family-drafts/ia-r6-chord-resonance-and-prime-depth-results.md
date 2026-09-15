# IA-R6 — Chord Resonance And Prime-Depth Arithmetic

Date: 2026-07-26

Status: comparison-audited canonical-family draft; source files and monolithic canonical file remain unchanged

This file follows [`results-file-standard.md`](../../../results-file-standard.md), including its stable-label, status, scope, derivation, and reusable-named-subresult rules. It is the contained canonical draft for the `IA-R6` family and uses [`ia-canonical-symbol-glossary.md`](../../reference/ia-canonical-symbol-glossary.md).

## Definitions And Scope

Fix a coprime positive-determinant row

```math
1\le u<n,
\qquad
z=n-u,
\qquad
\gcd(n,u)=1,
\qquad
D=2^n-3^u>0.
```

The row excess is

```math
\varepsilon_{n,u}
:=
n-u\log_2 3
=
\log_2
\frac{2^n}{3^u}
>0.
```

Use the branch maps

```math
T_0(x):=\frac x2,
\qquad
T_1(x):=\frac{3x+1}{2}.
```

Choose $q_{\mathrm K},k_{\mathrm K}\in\mathbb Z$ with

```math
q_{\mathrm K}u-k_{\mathrm K}n=1.
```

The global Knight unit is

```math
\gamma
:=
2^{q_{\mathrm K}}3^{-k_{\mathrm K}}
\in
(\mathbb Z/D\mathbb Z)^\times.
```

It is the unique class satisfying

```math
\gamma^u=2,
\qquad
\gamma^n=3
\quad\text{in}\quad
\mathbb Z/D\mathbb Z.
```

For $p^e\parallel D$, write $\gamma_{p^e}$ for its image in
$(\mathbb Z/p^e\mathbb Z)^\times$ and $\overline\gamma_p$ for its reduction
in $\mathbb F_p^\times$. Define

```math
P_2(X):=X^u-2,
\qquad
P_3(X):=X^n-3,
\qquad
f_1(X):=2X^z-3.
```

The dyadic scaled-inverse cofactor is

```math
W^{(2)}
:=
\sum_{r=0}^{u-1}
3^{u-1-r}
\left(
2X^z
\right)^r,
\qquad
f_1W^{(2)}=D
\quad
\text{in }\mathbb Z[X]/(P_2).
```

For $Q\in\mathbb Z[X]$, put

```math
\operatorname{Res}_2(Q)
:=
\operatorname{Res}(Q,P_2),
\qquad
\operatorname{Res}_3(Q)
:=
\operatorname{Res}(Q,P_3).
```

When $p^e\parallel D$, the intrinsic capped valuation on
$\mathbb Z/p^e\mathbb Z$ is

```math
v_{p,e}(x)
:=
\min\{e,v_p(\widetilde x)\},
```

where $\widetilde x$ is any integer lift. The distinguished Knight depth is

```math
\operatorname{depth}_p^{\mathrm K}(Q)
:=
v_{p,e}
\left(
Q(\gamma_{p^e})
\right).
```

The four branches of IA-R6.0 have distinct domains. Coprime row chord
arithmetic uses only the row above. Rational chord geometry additionally
uses a legal bridge with coefficientwise positive rational repayment.
Contracted prime-depth rigidity uses a contracted span circuit arising from
a bridge boundary, but does not assume repayment integrality. The
finite-field chord criteria concern only the explicitly displayed
low-cardinality chord equations.

## IA-R6.0 — Chord Resonance And Prime-Depth Span Theorem

**Status: Proved.**

For this master result, assume additionally that the row lies in the CBR
strip $0<z<u$.

The mechanical increments used below are

```math
a_t
:=
\left\lfloor
\frac{(t+1)z}{u}
\right\rfloor
-
\left\lfloor
\frac{tz}{u}
\right\rfloor,
\qquad
t\in\mathbb Z/u\mathbb Z.
```

### Coprime Row Chord Arithmetic

For $1\le k<u$, define the chord odd-step count, physical length, and
determinant by

```math
u_k^{\mathrm{ch}}
:=
[kz^{-1}]_u
\in
\{1,\ldots,u-1\},
```

```math
n_k^{\mathrm{ch}}
:=
\frac{nu_k^{\mathrm{ch}}-k}{u},
\qquad
D_k^{\mathrm{ch}}
:=
2^{n_k^{\mathrm{ch}}}
-
3^{u_k^{\mathrm{ch}}}.
\tag{IA-R6.1}
```

Then

```math
\boxed{
2^{n_k^{\mathrm{ch}}}\gamma^k
\equiv
3^{u_k^{\mathrm{ch}}}
\pmod D,}
\tag{IA-R6.1a}
```

```math
\boxed{
1-\gamma^k
\equiv
2^{-n_k^{\mathrm{ch}}}
D_k^{\mathrm{ch}}
\pmod D,}
\tag{IA-R6.2}
```

and every endpoint chord based at $r\in\mathbb Z$ with exponent separation
$k$ has the exact form

```math
\boxed{
\gamma^r-\gamma^{r+k}
\equiv
2^{-n_k^{\mathrm{ch}}}
D_k^{\mathrm{ch}}\gamma^r
\pmod D.}
\tag{IA-R6.3}
```

The chord determinant obeys the full prime-power resonance restriction

```math
\boxed{
\gcd(D,D_k^{\mathrm{ch}})
\mid
\gcd(2^k-1,3^k-1).}
\tag{IA-R6.4}
```

Thus, for the indices that lie in the defining range $1\le k<u$,

```math
\gcd(D,D_k^{\mathrm{ch}})
=1
\qquad
\left(
k\in\{1,2,3\},
\ k<u
\right).
```

Also $\gcd(D,D_4^{\mathrm{ch}})\mid5$ when $u\ge5$.

### Positive Rational Chord Geometry

In the CBR maximum-root normalization, a legal bridge is an integral vector
$L=(L_t)_{t\in\mathbb Z/u\mathbb Z}$ satisfying

```math
L_t\ge0,
\qquad
L_0=L_u=0,
\qquad
L_{t+1}\le L_t+a_t
\quad
\text{for every }t.
```

Define its reconstructed zero-gap word by

```math
g_t
:=
a_t+L_t-L_{t+1}
\in
\mathbb Z_{\ge0}.
```

Let
$r_t=[tz]_u$ be its Knight rank, let $\pi$ be the inverse permutation, and
put

```math
L_r^{\mathrm K}:=L_{\pi(r)},
\qquad
\operatorname{ht}(L)
:=
\max_tL_t
=
\max_rL_r^{\mathrm K},
\qquad
v_r(L):=
2^{\operatorname{ht}(L)-L_r^{\mathrm K}}.
```

Let

```math
\mathbf v(L)
:=
\left(
v_0(L),\ldots,v_{u-1}(L)
\right),
\qquad
\mathcal V_L(X)
:=
\sum_{r=0}^{u-1}
v_r(L)X^{u-1-r}.
```

For
$V=(V_0,\ldots,V_{u-1})$, define

```math
\partial^{\mathrm K}V
:=
\left(
2V_0-V_{u-1}
\right)
+
\sum_{r=1}^{u-1}
\left(
V_r-V_{r-1}
\right)
X^{u-r}.
```

Let

```math
Q:=Q_L^{\mathrm K}
=
\partial^{\mathrm K}\mathbf v(L)
```

be the canonical bridge boundary polynomial. Its always-defined rational
dyadic repayment is

```math
\beta_Q^{(2)}
:=
\frac1D
\left[
QW^{(2)}
\right]_{P_2}
\in
\mathbb Q[X]/(P_2).
```

Write its degree-bounded representative as

```math
\beta_Q^{(2)}
=
\sum_{r=0}^{u-1}
\boldsymbol\beta^{(2)}[Q]_rX^r.
```

Call $L$ integer admissible when the equivalent conditions

```math
\beta_Q^{(2)}
\in
\mathbb Z[X]/(P_2),
\qquad
Q(\gamma)\equiv0\pmod D
```

hold.

Assume the coefficients of $\beta_Q^{(2)}$ are positive, and let
$U=(U_0,\ldots,U_{u-1})\in\mathbb Q^u$ be the unique inverse-boundary vector
satisfying

```math
\beta_Q^{(2)}
=
\partial^{\mathrm K}U.
```

Then

```math
\boxed{
U_0<U_1<\cdots<U_{u-1}<2U_0.}
\tag{IA-R6.5}
```

The coordinates

```math
x_{\pi(r)}
:=
\frac{U_r}{v_r(L)}
```

form a positive rational odd-phase orbit satisfying the exact Collatz
odd-step recurrence

```math
2^{g_t+1}x_{t+1}-3x_t=1,
\qquad
t\in\mathbb Z/u\mathbb Z.
```

They are positive odd integers when $L$ is integer admissible.

Let $w_{r,k}$ be the physical block of $u_k^{\mathrm{ch}}$ odd steps from
phase $\pi(r)$ to phase $\pi([r+k]_u)$, and define its lifted endpoint by

```math
\widetilde U_{r+k}
:=
2^{\lfloor(r+k)/u\rfloor}
U_{[r+k]_u}.
```

For a rooted binary block
$w=(w_0,\ldots,w_{B-1})$, let
$T_w:=T_{w_{B-1}}\circ\cdots\circ T_{w_0}$ and put
$o:=\sum_{j=0}^{B-1}w_j$. Define its translation numerator and partial
closure budget by

```math
2^BT_w(x)
=
3^ox+\rho(w),
\qquad
\mathscr E(w;x)
:=
\log_2
\left(
1+\frac{\rho(w)}{3^ox}
\right).
```

Then

```math
\boxed{
2^{n_k^{\mathrm{ch}}}
\widetilde U_{r+k}
=
3^{u_k^{\mathrm{ch}}}U_r
+
v_r(L)\rho(w_{r,k}),}
\tag{IA-R6.6}
```

```math
\boxed{
2^{n_k^{\mathrm{ch}}}
\left(
\widetilde U_{r+k}-U_r
\right)
=
v_r(L)\rho(w_{r,k})
-
D_k^{\mathrm{ch}}U_r.}
\tag{IA-R6.7}
```

The exact partial closure budget is

```math
\boxed{
\mathscr E
\left(
w_{r,k};x_{\pi(r)}
\right)
=
\log_2
\frac{\widetilde U_{r+k}}{U_r}
+
\frac{
u_k^{\mathrm{ch}}\varepsilon_{n,u}-k
}{u},
\qquad
0
<
\mathscr E
\left(
w_{r,k};x_{\pi(r)}
\right)
<
\varepsilon_{n,u}.}
\tag{IA-R6.7a}
```

Every proper chord and its nonempty complement have positive closure mass,
so

```math
\boxed{
\left|
\log_2
\frac{\widetilde U_{r+k}}{U_r}
-
\frac ku
\right|
<
\varepsilon_{n,u}.}
\tag{IA-R6.8}
```

In particular,

```math
\boxed{
2^{k/u-\varepsilon_{n,u}}
<
\frac{U_k}{U_0}
<
2^{k/u+\varepsilon_{n,u}}.}
\tag{IA-R6.9}
```

If

```math
\operatorname{inc}_r(U)
:=
\begin{cases}
U_{r+1}-U_r,&0\le r<u-1,\\
2U_0-U_{u-1},&r=u-1,
\end{cases}
```

then the adjacent specialization is

```math
\boxed{
\left|
\log_2
\left(
1+\frac{\operatorname{inc}_r(U)}{U_r}
\right)
-
\frac1u
\right|
<
\varepsilon_{n,u}.}
\tag{IA-R6.9a}
```

### Contracted Prime-Depth Obstruction

Let $L$ now be a nonzero legal bridge with
$\operatorname{ht}(L)\in\{1,2\}$, and let $Q=Q_L^{\mathrm K}$ be its
boundary polynomial. Form its CBR-R9 contracted span circuit without
assuming that $\beta_Q^{(2)}$ is integral or that the contracted solution is
positive. For each temporal phase, define

```math
q_t
:=
\left[
X^{[zt]_u}
\right]Q,
\qquad
\operatorname{Src}(Q)
:=
\left\{
t\in\{0,\ldots,u-1\}:q_t\ne0
\right\}.
```

Enumerate $\operatorname{Src}(Q)$ cyclically as

```math
0\le
t_0^\star
<
\cdots
<
t_{m-1}^\star
<u,
\qquad
t_m^\star=t_0^\star+u,
```

where $m:=\#\operatorname{Src}(Q)$ and all resulting span subscripts are
read modulo $m$. This is the local zero-based cyclic reindexing of the
canonical increasing sequence
$t_1^\star<\cdots<t_m^\star$; it is used solely to root
$\Theta_0^{\mathrm{span}}$. Put

```math
\ell_i:=t_{i+1}^\star-t_i^\star,
\qquad
n_i^{\mathrm{sp}}
:=
\ell_i
+
\sum_{t=t_i^\star}^{t_{i+1}^\star-1}a_t,
\qquad
r_i^\star
:=
[zt_i^\star]_u,
```

and define the primitive repayment amplitudes and edge sources by

```math
y_i
:=
\frac{
\boldsymbol\beta^{(2)}[Q]_{r_i^\star}
}{
3^{\ell_i-1}
},
\qquad
q_i
:=
q_{t_{i+1}^\star},
\qquad
\mathbf y
:=
\left(
y_i
\right)_{i\in\mathbb Z/m\mathbb Z},
\qquad
\mathbf q
:=
\left(
q_i
\right)_{i\in\mathbb Z/m\mathbb Z}.
```

The contracted span circuit is

```math
\left(
\mathcal C_{\mathrm{span}}\mathbf y
\right)_i
:=
2^{n_i^{\mathrm{sp}}}y_i
-
3^{\ell_{i+1}}y_{i+1}
=
q_i,
\qquad
i\pmod m.
\tag{IA-R6.10}
```

No repayment-integrality or positivity hypothesis is imposed. Define the
IA-R6-local numerator vector

```math
\mathbf N^{\mathrm{span}}
:=
\operatorname{adj}
\left(
\mathcal C_{\mathrm{span}}
\right)
\mathbf q.
```

For every $p\mid D$, let the bar on $\mathcal C_{\mathrm{span}}$ denote
entrywise reduction modulo $p$. Then

```math
\boxed{
\operatorname{rank}_{\mathbb F_p}
\overline{\mathcal C_{\mathrm{span}}}
=
m-1.}
\tag{IA-R6.11}
```

Its left and right kernels are one-dimensional, and every nonzero vector in
either kernel has full coordinate support. If $p^e\parallel D$, then

```math
\operatorname{depth}_p^{\mathrm K}(Q)
=
\min
\left\{
e,
\min_i
v_p
\left(
N_i^{\mathrm{span}}
\right)
\right\}.
```

Whenever $\operatorname{depth}_p^{\mathrm K}(Q)<e$,

```math
\boxed{
\mathcal C_{\mathrm{span}}
\frac{
\mathbf N^{\mathrm{span}}
}{
p^{\operatorname{depth}_p^{\mathrm K}(Q)}
}
\equiv
0
\pmod p,
\qquad
v_p
\left(
N_i^{\mathrm{span}}
\right)
=
\operatorname{depth}_p^{\mathrm K}(Q)
\quad
\text{for every }i.}
\tag{IA-R6.12}
```

Define the IA-R6-local scalar elimination numerator

```math
\Theta_0^{\mathrm{span}}
\left(
\mathbf q
\right)
:=
\sum_{i=0}^{m-1}
q_i
\left(
\prod_{k=0}^{i-1}
3^{\ell_{k+1}}
\right)
\left(
\prod_{k=i+1}^{m-1}
2^{n_k^{\mathrm{sp}}}
\right).
\tag{IA-R6.13}
```

This is exactly the zeroth adjugate coordinate:

```math
N_0^{\mathrm{span}}
=
\Theta_0^{\mathrm{span}}
\left(
\mathbf q
\right).
```

Then

```math
\boxed{
D y_0
=
\Theta_0^{\mathrm{span}}
\left(
\mathbf q
\right),
\qquad
\mathcal C_{\mathrm{span}}\mathbf y
=
\mathbf q
\text{ has an integral solution}
\iff
D
\mid
\Theta_0^{\mathrm{span}}
\left(
\mathbf q
\right).}
\tag{IA-R6.14}
```

Moreover,

```math
\boxed{
\operatorname{depth}_p^{\mathrm K}(Q)
=
\min
\left\{
e,
v_p
\left(
\Theta_0^{\mathrm{span}}
\left(
\mathbf q
\right)
\right)
\right\}.}
\tag{IA-R6.14a}
```

### Finite-Field Chord Order And Cosets

For $p\mid D$,

```math
\boxed{
\left\langle
\overline\gamma_p
\right\rangle
=
\langle2,3\rangle,
\qquad
\operatorname{ord}_p
\left(
\overline\gamma_p
\right)
=
\operatorname{lcm}
\left(
\operatorname{ord}_p(2),
\operatorname{ord}_p(3)
\right).}
\tag{IA-R6.15}
```

Let $\ell\ge1$. A length-$\ell$ chord is resonant modulo $p$ exactly when

```math
\boxed{
\operatorname{ord}_p
\left(
\overline\gamma_p
\right)
\mid \ell.}
\tag{IA-R6.16}
```

If $\widehat\gamma\in\mathbb Z_p^\times$ reduces to
$\overline\gamma_p$ and
$\operatorname{ord}_p(\overline\gamma_p)\mid\ell$, then

```math
\boxed{
v_p
\left(
\widehat\gamma^\ell-1
\right)
=
v_p
\left(
\widehat\gamma^{
\operatorname{ord}_p(\overline\gamma_p)
}
-1
\right)
+
v_p
\left(
\frac \ell{
\operatorname{ord}_p(\overline\gamma_p)
}
\right).}
\tag{IA-R6.17}
```

Here $v_p(0):=+\infty$, so the identity also covers an exact root of unity.

A nonresonant chord of length $\ell$, phase

```math
r
\in
\mathbb Z/
\operatorname{ord}_p
\left(
\overline\gamma_p
\right)
\mathbb Z,
```

and dyadic layer weight $2^h$ with $h\in\mathbb Z_{\ge0}$ has value

```math
\boxed{
2^h\overline\gamma_p^r
\left(
1-\overline\gamma_p^\ell
\right)
\in
\left(
1-\overline\gamma_p^\ell
\right)
\left\langle
\overline\gamma_p
\right\rangle.}
\tag{IA-R6.17a}
```

For $c\in\mathbb F_p$, the anchored one-chord equation

```math
c
+
2^h\overline\gamma_p^r
\left(
1-\overline\gamma_p^\ell
\right)
=0
```

with a nonresonant chord has a phase solution exactly when

```math
\boxed{
-
\frac c{
2^h(1-\overline\gamma_p^\ell)
}
\in
\left\langle
\overline\gamma_p
\right\rangle.}
\tag{IA-R6.18}
```

If $c\in\langle\overline\gamma_p\rangle$, this is equivalent to
$-(1-\overline\gamma_p^\ell)\in\langle\overline\gamma_p\rangle$ because
$2^h$ already belongs to that subgroup.

Two nonresonant homogeneous chords with lengths $\ell_1,\ell_2\ge1$,
phases

```math
r_1,r_2
\in
\mathbb Z/
\operatorname{ord}_p
\left(
\overline\gamma_p
\right)
\mathbb Z,
```

and dyadic weights $2^{h_1},2^{h_2}$ with
$h_1,h_2\in\mathbb Z_{\ge0}$ satisfy

```math
2^{h_1}\overline\gamma_p^{r_1}
\left(
1-\overline\gamma_p^{\ell_1}
\right)
+
2^{h_2}\overline\gamma_p^{r_2}
\left(
1-\overline\gamma_p^{\ell_2}
\right)
=0
```

for some relative phase exactly when

```math
\boxed{
-
\frac{
1-\overline\gamma_p^{\ell_2}
}{
1-\overline\gamma_p^{\ell_1}
}
\in
\left\langle
\overline\gamma_p
\right\rangle.}
\tag{IA-R6.19}
```

For equal lengths this is equivalent to
$-1\in\langle\overline\gamma_p\rangle$, hence to even
$\operatorname{ord}_p(\overline\gamma_p)$.

### Proof

The definition of $u_k^{\mathrm{ch}}$ gives

```math
u n_k^{\mathrm{ch}}
=
n u_k^{\mathrm{ch}}-k.
```

Using $\gamma^u=2$ and $\gamma^n=3$ proves IA-R6.1a, and rearrangement
proves IA-R6.2--IA-R6.3. If $p^e$ divides both $D$ and
$D_k^{\mathrm{ch}}$, then $p\nmid6$ and

```math
2^n=3^u,
\qquad
2^{n_k^{\mathrm{ch}}}
=
3^{u_k^{\mathrm{ch}}}
\quad
\text{modulo }p^e.
```

Raising these equalities in the two cross-orders and using
$u n_k^{\mathrm{ch}}=n u_k^{\mathrm{ch}}-k$ gives
$2^k=3^k=1$ modulo $p^e$. This proves IA-R6.4 at the full common
prime-power depth.

For the rational branch, the Green identity gives
$Q=f_1\beta_Q^{(2)}$ in $\mathbb Q[X]/(P_2)$. If

```math
\mathcal R_U(X)
:=
\sum_{r=0}^{u-1}
U_rX^{u-1-r},
```

then
$Q=(X-1)\mathcal V_L$ and
$\beta_Q^{(2)}=(X-1)\mathcal R_U$. The element $X-1$ is a unit modulo
$P_2$, so cancellation gives
$\mathcal V_L=f_1\mathcal R_U$. Coefficient comparison is the exact
rational odd-step recurrence, while positivity of
$\partial^{\mathrm K}U$ is equivalent to IA-R6.5. Integral admissibility
is used only for the positive odd-integer upgrade.

Exact branch composition along $w_{r,k}$ gives IA-R6.6; subtraction using
the definition of $D_k^{\mathrm{ch}}$ gives IA-R6.7. After division by
$3^{u_k^{\mathrm{ch}}}U_r$, taking $\log_2$ and using

```math
n_k^{\mathrm{ch}}
-
u_k^{\mathrm{ch}}\log_2 3
=
\frac{
u_k^{\mathrm{ch}}\varepsilon_{n,u}-k
}{u}
```

gives IA-R6.7a. Closure budgets are additive under rooted block
concatenation because the endpoint of the first block is the entrance of the
second and the logarithmic orbit ratios telescope. Around the full return,
the total physical length is $n$, the total odd-step count is $u$, and the
endpoint equals the entrance, so the full closure budget is

```math
\log_2
\frac{2^n}{3^u}
=
\varepsilon_{n,u}.
```

The chord and its complement are proper positive blocks, so each has mass
strictly between zero and this total. Subtracting the proportional
row-excess share proves IA-R6.8 and its specializations
IA-R6.9--IA-R6.9a.

For the contracted branch,

```math
\sum_{i=0}^{m-1}\ell_i=u,
\qquad
\sum_{i=0}^{m-1}n_i^{\mathrm{sp}}=n.
```

The cyclic determinant has only its all-diagonal and cyclic
off-diagonal terms, so

```math
\det
\mathcal C_{\mathrm{span}}
=
2^n-3^u
=D.
```

An $(m-1)$-minor supported on diagonal entries is a power of two, while an
$(m-1)$-minor supported on cyclic off-diagonal entries is a power of three.
Their gcd is one. The determinantal-divisor chain therefore gives

```math
\operatorname{SNF}
\left(
\mathcal C_{\mathrm{span}}
\right)
=
\operatorname{diag}(1,\ldots,1,D).
```

This proves IA-R6.11 and the one-dimensional kernel statements. Both kernel
recurrences have only powers of two and three as coefficients. Since
$p\nmid6$, a nonzero kernel vector cannot have a zero coordinate. The
adjugate identity gives

```math
\mathcal C_{\mathrm{span}}
\mathbf N^{\mathrm{span}}
=
D\mathbf q.
```

Divide by the least capped numerator depth and reduce modulo $p$. If the
depth is less than $e$, the resulting kernel vector is nonzero and therefore
has full support. Reconstruction of the full repayment numerator from the
contracted circuit satisfies the exact occupied-source identities

```math
\left[
X^{r_i^\star}
\right]
\left[
QW^{(2)}
\right]_{P_2}
=
3^{\ell_i-1}
N_i^{\mathrm{span}}.
```

Every intermediate coefficient is reconstructed across a source-free span
by relations whose nonzero coefficients are powers of two and three. These
are $p$-adic units for $p\mid D$, so the reconstruction preserves the
minimum capped $p$-depth. The exact dyadic Green numerator criterion
identifies that minimum with
$v_{p,e}(Q(\gamma_{p^e}))=\operatorname{depth}_p^{\mathrm K}(Q)$. This
proves IA-R6.12.

Eliminating $y_1,\ldots,y_{m-1}$ proves IA-R6.13 and the scalar identity in
IA-R6.14. If $D$ divides that scalar, the contracted equations propagate
divisibility by $D$ through every adjugate coordinate because every
coefficient is a unit modulo $D$. Thus
$\mathbf y=\mathbf N^{\mathrm{span}}/D$ is integral. The same propagation
at each capped prime-power depth proves IA-R6.14a.

Finally, the defining Bézout identity expresses
$\overline\gamma_p$ as a product of integer powers of $2$ and $3$, while
$2=\overline\gamma_p^u$ and $3=\overline\gamma_p^n$. This proves
IA-R6.15. Multiplicative order and odd-prime LTE prove
IA-R6.16--IA-R6.17. Dividing each declared chord equation by its nonzero
chord factor reduces phase solvability to membership in
$\langle\overline\gamma_p\rangle$, proving
IA-R6.18--IA-R6.19. $\square$

## IA-R6.20 — Tame Distinguished-Root Norm Decomposition

**Status: Proved for coprime rows, prime powers $p^e\parallel D$ with
$p\nmid un$, and arbitrary monic polynomials $Q\in\mathbb Z[X]$.**

The transfer resultant is

```math
\boxed{
\operatorname{Res}
\left(
P_2,f_1
\right)
=
\pm D.}
```

Let

```math
\widetilde\gamma_p^{(2)},
\widetilde\gamma_p^{(3)}
\in
\mathbb Z_p
```

be the unique tame Hensel lifts satisfying

```math
\left(
\widetilde\gamma_p^{(2)}
\right)^u
=2,
\qquad
\left(
\widetilde\gamma_p^{(3)}
\right)^n
=3,
\qquad
\widetilde\gamma_p^{(2)}
\equiv
\widetilde\gamma_p^{(3)}
\equiv
\gamma_{p^e}
\pmod{p^e}.
```

In a common finite extension containing the required roots of unity,
normalize all valuations by $v_p(p)=1$. Then

```math
v_p
\left(
f_1
\left(
\widetilde\gamma_p^{(2)}\zeta
\right)
\right)
=0
\qquad
\text{for every }
\zeta\in\mu_u\setminus\{1\},
```

and

```math
\boxed{
v_p
\left(
f_1
\left(
\widetilde\gamma_p^{(2)}
\right)
\right)
=e.}
```

Thus the full $p$-adic intersection multiplicity of $P_2$ and $f_1$ lies
on the distinguished branch, and every off-distinguished root of $P_2$ is
transverse to $f_1$.

Define the tame off-distinguished contributions

```math
\operatorname{off}_p^{(2)}(Q)
:=
\sum_{\zeta\in\mu_u\setminus\{1\}}
v_p
\left(
Q
\left(
\widetilde\gamma_p^{(2)}\zeta
\right)
\right),
```

```math
\operatorname{off}_p^{(3)}(Q)
:=
\sum_{\xi\in\mu_n\setminus\{1\}}
v_p
\left(
Q
\left(
\widetilde\gamma_p^{(3)}\xi
\right)
\right).
```

Then the capped all-root depths decompose as

```math
\boxed{
\begin{aligned}
\operatorname{depth}_p^{(2)}(Q)
&:=
\min
\left\{
e,
v_p
\left(
\operatorname{Res}_2(Q)
\right)
\right\}\\
&=
\min
\left\{
e,
\operatorname{depth}_p^{\mathrm K}(Q)
+
\operatorname{off}_p^{(2)}(Q)
\right\},
\\[1ex]
\operatorname{depth}_p^{(3)}(Q)
&:=
\min
\left\{
e,
v_p
\left(
\operatorname{Res}_3(Q)
\right)
\right\}\\
&=
\min
\left\{
e,
\operatorname{depth}_p^{\mathrm K}(Q)
+
\operatorname{off}_p^{(3)}(Q)
\right\}.
\end{aligned}}
```

### Proof

Since $P_3=X^zP_2+f_1$ and $\gcd(z,u)=1$, the values $\alpha^z$, as
$\alpha$ runs through the roots of $P_2$, run through all roots of
$X^u-2^z$. Therefore

```math
\operatorname{Res}(P_2,f_1)
=
\prod_{\alpha:\,P_2(\alpha)=0}
\left(
2\alpha^z-3
\right)
=
(-1)^{u+1}
\left(
2^{u+z}-3^u
\right)
=
(-1)^{u+1}D.
```

Tameness makes the distinguished $u$th root simple. Modulo $p$,

```math
f_1
\left(
\widetilde\gamma_p^{(2)}\zeta
\right)
\equiv
3
\left(
\zeta^z-1
\right).
```

Because $\gcd(z,u)=1$ and $p\nmid u$, this is nonzero for
$\zeta\ne1$. The total resultant valuation is $e$, so the distinguished
factor has valuation $e$. Product formulas for $\operatorname{Res}_2(Q)$
and $\operatorname{Res}_3(Q)$ split each valuation into its distinguished
factor and the displayed off-distinguished sum. Since

```math
\widetilde\gamma_p^{(2)}
\equiv
\widetilde\gamma_p^{(3)}
\equiv
\gamma_{p^e}
\pmod{p^e},
```

both distinguished evaluations have capped valuation

```math
v_{p,e}
\left(
Q(\gamma_{p^e})
\right)
=
\operatorname{depth}_p^{\mathrm K}(Q).
```

Capping at $e$ gives the two depth identities. $\square$

The two Hensel lifts generally differ beyond modulus $p^e$ and must not be
identified. This result makes no off-root assertion at wild primes
$p\mid un$.

## IA-R6.21 — Diagonal/Off-Diagonal Factorization And Degree Budget

**Status: Proved.** The common-factor and coprimality statements hold for
every coprime row, every $p\mid D$, and every monic
$Q\in\mathbb Z[X]$; the degree-budget and valuation consequences additionally
assume $p\nmid un$.

Here and below, a bar over an integral polynomial denotes coefficientwise
reduction in $\mathbb F_p[X]$. For $p\mid D$,

```math
\boxed{
\gcd_{\mathbb F_p[X]}
\left(
\overline{P_2},
\overline{P_3}
\right)
=
X-\overline\gamma_p.}
```

Define

```math
G_p^{(2)}
:=
\gcd_{\mathbb F_p[X]}
\left(
\overline Q,
\overline{P_2}
\right),
\qquad
G_p^{(3)}
:=
\gcd_{\mathbb F_p[X]}
\left(
\overline Q,
\overline{P_3}
\right),
```

with all gcds monic, and put

```math
\iota_p(Q)
:=
\begin{cases}
1,&\overline Q(\overline\gamma_p)=0,\\
0,&\overline Q(\overline\gamma_p)\ne0.
\end{cases}
```

There are unique monic factors $G_{p,\mathrm{off}}^{(2)}$ and
$G_{p,\mathrm{off}}^{(3)}$ such that

```math
G_p^{(q)}
=
\left(
X-\overline\gamma_p
\right)^{\iota_p(Q)}
G_{p,\mathrm{off}}^{(q)}
\qquad
(q\in\{2,3\}),
```

and

```math
\boxed{
\gcd_{\mathbb F_p[X]}
\left(
G_{p,\mathrm{off}}^{(2)},
G_{p,\mathrm{off}}^{(3)}
\right)
=1.}
```

Moreover,

```math
\boxed{
p\mid\operatorname{Res}_q(Q)
\iff
\deg G_p^{(q)}>0
\qquad
(q\in\{2,3\}).}
```

At a wild prime, the label $\mathrm{off}$ means only that the one common
distinguished factor has been removed. A higher multiplicity at
$X=\overline\gamma_p$ may remain on one side, but not on both.

For the tame degree budget, define for $m\in\{u,n\}$

```math
\operatorname{mindeg}_p(m)
:=
\min_{\substack{\ell\mid m,\ \ell\text{ prime}\\ \ell\ne p}}
\operatorname{ord}_\ell(p),
```

with value $+\infty$ if the index set is empty. Then

```math
\deg Q-\iota_p(Q)
<
\operatorname{mindeg}_p(u)
\Longrightarrow
G_{p,\mathrm{off}}^{(2)}=1,
```

```math
\deg Q-\iota_p(Q)
<
\operatorname{mindeg}_p(n)
\Longrightarrow
G_{p,\mathrm{off}}^{(3)}=1,
```

and

```math
\deg Q-\iota_p(Q)
<
\operatorname{mindeg}_p(u)
+
\operatorname{mindeg}_p(n)
\Longrightarrow
G_{p,\mathrm{off}}^{(2)}=1
\text{ or }
G_{p,\mathrm{off}}^{(3)}=1.
```

Together with IA-R6.20, these imply

```math
\deg Q-\iota_p(Q)
<
\min
\left\{
\operatorname{mindeg}_p(u),
\operatorname{mindeg}_p(n)
\right\}
\Longrightarrow
\operatorname{depth}_p^{(2)}(Q)
=
\operatorname{depth}_p^{(3)}(Q)
=
\operatorname{depth}_p^{\mathrm K}(Q),
```

and

```math
\deg Q-\iota_p(Q)
<
\operatorname{mindeg}_p(u)
+
\operatorname{mindeg}_p(n)
\Longrightarrow
\min
\left\{
\operatorname{depth}_p^{(2)}(Q),
\operatorname{depth}_p^{(3)}(Q)
\right\}
=
\operatorname{depth}_p^{\mathrm K}(Q).
```

Consequently, if both all-root depths equal $e$ while
$\operatorname{depth}_p^{\mathrm K}(Q)<e$, then

```math
\boxed{
\deg Q-\iota_p(Q)
\ge
\operatorname{mindeg}_p(u)
+
\operatorname{mindeg}_p(n).}
```

### Proof

Scaling $X=\overline\gamma_pY$ changes the two binomials by nonzero scalar
factors into $Y^u-1$ and $Y^n-1$. Since $\gcd(n,u)=1$,

```math
\gcd(Y^u-1,Y^n-1)=Y-1
```

in every characteristic, which proves the displayed binomial gcd. The common linear factor
divides both $G_p^{(q)}$ exactly when
$\overline Q(\overline\gamma_p)=0$. Removing it leaves coprime factors,
proving the off-diagonal coprimality. The standard resultant common-factor
criterion proves the resultant divisibility equivalence.

Under $p\nmid un$, both binomials are separable. Every nontrivial
$m$th root of unity has degree at least
$\operatorname{mindeg}_p(m)$ over $\mathbb F_p$. The two off-diagonal
factors are coprime, and their product divides

```math
\frac{
\overline Q
}{
(X-\overline\gamma_p)^{\iota_p(Q)}
}.
```

Their degree sum is therefore at most $\deg Q-\iota_p(Q)$, proving the three
degree-budget implications. A trivial off-diagonal factor makes the corresponding
off-distinguished valuation in IA-R6.20 zero. This proves
the two depth consequences, and contraposition gives the final boxed lower
bound. $\square$

## IA-R6.22 — Modulus-Prime Linear Factor And Row-Gate Vacuity

**Status: Proved for every coprime row and every prime $p\mid D$.**

The finite-field Knight unit supplies the forced factors

```math
\boxed{
X-\overline\gamma_p
\mid
\overline{P_2},
\qquad
X-\overline\gamma_p
\mid
\overline{P_3}
\quad
\text{in }\mathbb F_p[X].}
```

The least degree of a monic irreducible factor of each binomial is therefore

```math
\boxed{
\min_{\phi\mid\overline{P_2}}
\deg\phi
=
\min_{\phi\mid\overline{P_3}}
\deg\phi
=1,}
```

where each minimum is over monic irreducible factors.

Consequently, for the positive cap-degree ceiling $z=n-u$, the row-wide
condition that the least factor degree of $\overline{P_2}$ exceed $z$ is
impossible at every modulus prime $p\mid D$. A cap-specific coprimality test

```math
\gcd_{\mathbb F_p[X]}
\left(
\overline Q,
\overline{P_2}
\right)
=1
```

can still certify $p\nmid\operatorname{Res}_2(Q)$ for that particular cap.
The unmodified least factor degree cannot, however, provide a row-wide
modulus-prime gate. Any viable factor-degree refinement must remove the
distinguished linear factor or control whether the declared cap meets it.

### Proof

The congruences

```math
\overline\gamma_p^u=2,
\qquad
\overline\gamma_p^n=3
```

give the displayed divisibilities directly. Thus both binomials have a
linear factor, proving the least-factor identity and the stated negative
boundary. $\square$

## Family Boundary

IA-R6 unifies arithmetic that is controlled by the determinant-$D$ Knight
unit, but it does not merge the hypotheses of its branches:

- coprime row chord identities do not imply rational repayment positivity;
- rational chord geometry yields odd-integral coordinates only under integer
  admissibility;
- the contracted scalar criterion decides integrality of the declared span
  circuit, not legality or positivity of a reconstructed bridge;
- the one-chord and two-chord coset tests do not decide arbitrary many-chord
  legal sources;
- tame off-distinguished norm decompositions make no assertion at
  $p\mid un$; and
- the forced modulus-prime linear factor is a negative result for an
  unmodified row-wide least-factor gate, not a failure of cap-specific
  resultant tests.

## Source And Dependency Map

| Canonical result | Governing source | Exact role |
|---|---|---|
| IA-R6.1--IA-R6.4 | [CBR-R10](../../direct-exclusion/central-bridge/results/central-bridge-results.md#cbr-r10--knight-chord-determinants-and-prime-resonance) | Coprime chord determinants and full prime-power resonance |
| IA-R6.5--IA-R6.9a | [CBR-R11](../../direct-exclusion/central-bridge/results/central-bridge-results.md#cbr-r11--rational-chord-blocks-and-all-chord-octave-discrepancy) | Positive rational inverse-boundary geometry and all-chord discrepancy |
| IA-R6.10--IA-R6.14a | [CBR-R12](../../direct-exclusion/central-bridge/results/central-bridge-results.md#cbr-r12--rank-one-span-obstruction-and-partial-depth-rigidity) | Contracted rank-one kernels, distinguished depth, and scalar integrality |
| IA-R6.15--IA-R6.19 | [CBR-R15](../../direct-exclusion/central-bridge/results/central-bridge-results.md#cbr-r15--exact-chord-order-and-low-cardinality-coset-criteria) | Exact Knight order and one-/two-chord coset criteria |
| IA-R6.20 | [RBN-R3](../../direct-exclusion/reciprocal-band-norm/results/reciprocal-band-norm-results.md#4-rbn-r3--tame-distinguished-root-norm-decomposition) | Tame distinguished/off-distinguished norm decomposition |
| IA-R6.21 | [RBN-R5](../../direct-exclusion/reciprocal-band-norm/results/reciprocal-band-norm-results.md#6-rbn-r5--all-prime-diagonaloff-diagonal-decomposition-and-degree-budget) | All-prime factor split and tame degree budget |
| IA-R6.22 | [RBN-R6](../../direct-exclusion/reciprocal-band-norm/results/reciprocal-band-norm-results.md#7-rbn-r6--modulus-prime-linear-factor-and-row-gate-vacuity) | Negative boundary for unmodified least-factor row gates |

The master also imports the exact repayment Green identity and distinguished
depth from the RBN-R7 family, the bridge boundary and odd-integral recovery
from CBR-R2 and CBR-R4, and the contracted span circuit and Smith form from
CBR-R9. These imports are used only under the hypotheses stated above.
