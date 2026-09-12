# IA-R8 — Boundary Complexity And Exclusion

Date: 2026-07-26

Status: comparison-audited canonical-family draft; source files and
monolithic canonical file remain unchanged

This file follows
[`results-file-standard.md`](../../../results-file-standard.md), including
its stable-label, status, scope, derivation, and reusable-named-subresult
rules. It is the contained canonical draft for the `IA-R8` family and uses
[`ia-canonical-symbol-glossary.md`](../../reference/ia-canonical-symbol-glossary.md).

## Definitions And Scope

Fix a coprime positive-$D$ row in the IA strip:

```math
\gcd(n,u)=1,
\qquad
z=n-u,
\qquad
0<z<u,
\qquad
D=2^n-3^u>0.
```

Let

```math
a_t
:=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor,
\qquad
r_t:=[tz]_u,
```

and let $\pi$ invert $t\mapsto r_t$. For a legal bridge
$L=(L_t)_{t\in\mathbb Z/u\mathbb Z}$ rooted by $L_0=0$, use the canonical
Knight profile

```math
L_r^{\mathrm K}:=L_{\pi(r)},
\qquad
M:=\operatorname{ht}(L),
\qquad
K:=\operatorname{plat}_{\mathrm K}(L).
```

Its dyadic profile and canonical boundary are

```math
v_r(L):=2^{M-L_r^{\mathrm K}},
\qquad
\mathbf v(L):=(v_0(L),\ldots,v_{u-1}(L)),
```

```math
Q_L^{\mathrm K}
:=
\partial^{\mathrm K}\mathbf v(L),
```

where

```math
\partial^{\mathrm K}v
:=
(2v_0-v_{u-1})
+
\sum_{r=1}^{u-1}(v_r-v_{r-1})X^{u-r}.
```

For an arbitrary polynomial

```math
Q(X)=\sum_{r=0}^{u-1}q_rX^r\in\mathbb Z[X],
```

write its support and height as

```math
\operatorname{supp}(Q):=\{r:q_r\ne0\},
\qquad
\lVert Q\rVert_\infty:=\max_r|q_r|.
```

Its Knight-ordered and dual coefficient-zero sets are

```math
\mathcal Z_{\mathrm K}(Q)
:=
\left\{
t\in\mathbb Z/u\mathbb Z:
[X^{[tz]_u}]Q=0
\right\},
```

```math
\mathcal Z_{\mathrm{dual}}(Q)
:=
\left\{
t\in\mathbb Z/n\mathbb Z:
[X^{[tu]_n}]Q=0
\right\}.
```

For a cyclic set $S$, $\ell_\circ(S)$ is the longest cyclic-interval
length contained in $S$.

Choose the global Knight unit

```math
\gamma\in(\mathbb Z/D\mathbb Z)^\times,
\qquad
\gamma^u=2,
\qquad
\gamma^n=3.
```

A circuit polynomial is **admissible** when
$Q(\gamma)\equiv0\pmod D$. For a bridge boundary, IA-R2 gives

```math
Q_L^{\mathrm K}(\gamma)\equiv0\pmod D
\Longleftrightarrow
D\mid\rho(L).
```

Under admissibility, the dyadic and ternary rational repayment
representatives from IA-R3 are integral:

```math
\beta_Q^{(2)}
=
\mathsf G_{f_1}^{(2)}Q
=
\frac1D[QW^{(2)}]_{P_2},
```

```math
\beta_Q^{(3)}
=
\mathsf G_{P_2}^{(3)}Q
=
-\frac1D[QW^{(3)}]_{P_3}.
```

The external inputs used below are Michel Laurent's Corollary 2 and
Gouillon's Corollary 2.3, in exactly the specializations displayed in
IA-R8.2. No assertion in this file extends either estimate beyond those
declared hypotheses.

## Imported Canonical Foundations

The following proved canonical results are used without changing their
scope.

1. **IA-R2 canonical boundary reconstruction.** For every nonzero legal
   bridge in the displayed row domain,

   ```math
   \lvert\operatorname{supp}(Q_L^{\mathrm K})\rvert
   =
   \operatorname{plat}_{\mathrm K}(L),
   \qquad
   \lVert Q_L^{\mathrm K}\rVert_1
   \le
   (K+1)2^M-K.
   ```

2. **IA-R3 exact integral repayment.** Admissibility is equivalent to
   integrality of the unique repayment representative, and its Knight-order
   coefficients satisfy the exact recurrence used below.

3. **IA-R3.36 all-gap packing.** For a least-period integer-admissible legal
   bridge, if

   ```math
   \delta_{\mathrm{row}}:=\frac D{2^n}
   ```

   is used as a theorem-local abbreviation, then

   ```math
   3^{\lceil u/K\rceil-1}
   <
   \frac{2K\lVert Q_L^{\mathrm K}\rVert_\infty}
   {3\delta_{\mathrm{row}}},
   ```

   and

   ```math
   3^{\lceil u/K\rceil-1}
   <
   \frac{2}{3\delta_{\mathrm{row}}}
   \left((K+1)2^M-K\right).
   ```

These imports are structural prerequisites, not conclusions newly proved in
IA-R8.

## IA-R8.0 — Unit-Free Row-Uniform Boundary Complexity

**Status: Proved** for least-period integer-admissible nonzero legal bridges
in the displayed row domain, using Gouillon's imported estimate. No
coefficientwise $3$-adic-unit hypothesis is imposed.

Put

```math
H_Q:=\lVert Q_L^{\mathrm K}\rVert_\infty,
\qquad
c_{\mathrm{LF}}:=1+\frac2{\log3},
```

and

```math
C_{\mathrm G}
:=
7200(3.409+1.705)\log3
<
40{,}452.
```

Every bridge in the stated domain obeys

```math
\boxed{
\left(
\left\lceil\frac uK\right\rceil-1
\right)\log3
<
C_{\mathrm G}
\max\{\log(c_{\mathrm{LF}}u)+3.1,1000\}
+
\log\left(\frac{4KH_Q}{3}\right).}
\tag{IA-R8.0a}
```

It also obeys the bridge-height form

```math
\boxed{
\left(
\left\lceil\frac uK\right\rceil-1
\right)\log3
<
C_{\mathrm G}
\max\{\log(c_{\mathrm{LF}}u)+3.1,1000\}
+
\log\left(
\frac43\left((K+1)2^M-K\right)
\right).}
\tag{IA-R8.0b}
```

In particular,

```math
\left(\frac uK-1\right)\log3
<
C_{\mathrm G}
\max\{\log(c_{\mathrm{LF}}u)+3.1,1000\}
+
M\log2
+
\log\left(\frac{4(K+1)}3\right).
\tag{IA-R8.0c}
```

Consequently, along every sequence in this domain with $u\to\infty$,

```math
\boxed{
\begin{aligned}
K\left(\log H_Q+\log u\right)&=\Omega(u),\\
K\left(M+\log u\right)&=\Omega(u).
\end{aligned}}
\tag{IA-R8.0d}
```

The height-one specialization is

```math
\boxed{
M=1
\Longrightarrow
K=\Omega\left(\frac{u}{\log u}\right).}
\tag{IA-R8.0e}
```

### Proof

Use the theorem-local natural-log separation

```math
\mathcal L:=n\log2-u\log3>0.
```

Because $0<z<u$, the row lies in the Gouillon specialization's strip
$z\le u$. That imported estimate gives

```math
\log\mathcal L
\ge
-C_{\mathrm G}
\max\{\log(c_{\mathrm{LF}}u)+3.1,1000\}.
```

Since

```math
\delta_{\mathrm{row}}
=
1-e^{-\mathcal L},
```

the elementary estimates

```math
1-e^{-\mathcal L}\ge\frac{\mathcal L}{2}
\quad(0<\mathcal L\le1),
\qquad
1-e^{-\mathcal L}>\frac12
\quad(\mathcal L\ge1)
```

give

```math
\log\frac1{\delta_{\mathrm{row}}}
\le
\log2
+
C_{\mathrm G}
\max\{\log(c_{\mathrm{LF}}u)+3.1,1000\}.
```

Insert this estimate into the two imported IA-R3.36 packing inequalities.
The first gives (IA-R8.0a), and the second gives (IA-R8.0b). The inequalities

```math
\left\lceil\frac uK\right\rceil-1
\ge
\frac uK-1,
\qquad
(K+1)2^M-K\le(K+1)2^M
```

give (IA-R8.0c).

Finally, $K\le u$, so $\log(K+1)=O(\log u)$, and the Gouillon maximum is
$O(\log u)$ as $u\to\infty$. Rearranging (IA-R8.0a) and (IA-R8.0c) proves
(IA-R8.0d). Setting $M=1$ proves (IA-R8.0e). $\square$

The theorem is unit-free because its repayment-gap input is IA-R3.36,
which uses nonvanishing integral repayment coefficients rather than
coefficientwise $3$-adic units of the boundary.

## IA-R8.1 — Sparse Repayment-Span Obstruction

**Status: Proved** for admissible circuit polynomials on the displayed
coprime positive-$D$ row when every nonzero coefficient of $Q$ is a
$3$-adic unit. The dual statement instead assumes every nonzero coefficient
is odd.

Write

```math
\beta_t
:=
\boldsymbol\beta^{(2)}[Q]_{r_t}.
```

The exact repayment recurrence is

```math
\boxed{
3\beta_{t+1}
=
2^{1+a_t}\beta_t
-
[X^{r_{t+1}}]Q.}
\tag{IA-R8.1a}
```

Assume

```math
3\nmid q_r
\qquad
\text{for every }r\in\operatorname{supp}(Q).
```

Then admissibility implies

```math
\boxed{
\left\lVert
\boldsymbol\beta^{(2)}[Q]
\right\rVert_\infty
\ge
3^{\ell_\circ(\mathcal Z_{\mathrm K}(Q))}.}
\tag{IA-R8.1b}
```

With $\delta_{\mathrm{row}}:=D/2^n$ as a theorem-local abbreviation,

```math
\boxed{
\delta_{\mathrm{row}}
<
\frac{
2\lvert\operatorname{supp}(Q)\rvert
\lVert Q\rVert_\infty
}{3}
3^{-\ell_\circ(\mathcal Z_{\mathrm K}(Q))}.}
\tag{IA-R8.1c}
```

Cyclic pigeonhole gives

```math
\ell_\circ(\mathcal Z_{\mathrm K}(Q))
\ge
\left\lceil
\frac{
u-\lvert\operatorname{supp}(Q)\rvert
}{
\lvert\operatorname{supp}(Q)\rvert
}
\right\rceil,
```

and hence

```math
\boxed{
u
<
\lvert\operatorname{supp}(Q)\rvert
\left(
1+
\log_3
\frac{
2\lvert\operatorname{supp}(Q)\rvert
\lVert Q\rVert_\infty
}{
3\delta_{\mathrm{row}}
}
\right).}
\tag{IA-R8.1d}
```

For the dual statement, assume every nonzero coefficient of $Q$ is odd.
Then

```math
\boxed{
\delta_{\mathrm{row}}
\le
\frac{
3\lvert\operatorname{supp}(Q)\rvert
\lVert Q\rVert_\infty
}{2}
2^{-\ell_\circ(\mathcal Z_{\mathrm{dual}}(Q))},}
\tag{IA-R8.1e}
```

where

```math
\ell_\circ(\mathcal Z_{\mathrm{dual}}(Q))
\ge
\left\lceil
\frac{
n-\lvert\operatorname{supp}(Q)\rvert
}{
\lvert\operatorname{supp}(Q)\rvert
}
\right\rceil.
```

### Singleton specialization

Let $L=e_p$ be a legal singleton bridge and put

```math
Q:=Q_{e_p}^{\mathrm K},
\qquad
r_p=[pz]_u.
```

Then

```math
Q
=
2-X^{u-r_p}+X^{u-r_p-1},
```

so

```math
\ell_\circ(\mathcal Z_{\mathrm K}(Q))
\ge
\left\lceil\frac{u-3}{3}\right\rceil.
```

If $D\mid\rho(e_p)$, then

```math
\boxed{
\left\lVert
\boldsymbol\beta^{(2)}[Q]
\right\rVert_\infty
\ge
3^{\ell_\circ(\mathcal Z_{\mathrm K}(Q))},
\qquad
\frac D{2^n}
<
4\,
3^{-\ell_\circ(\mathcal Z_{\mathrm K}(Q))}.}
\tag{IA-R8.1f}
```

### Proof

Coefficient comparison in the exact IA-R3 repayment identity gives
(IA-R8.1a). Across a Knight-ordered zero run of length $\ell$, iteration
gives

```math
3^\ell\beta_{t+\ell}
=
2^{\ell+\sum_{j=0}^{\ell-1}a_{t+j}}\beta_t.
```

The entrance coefficient cannot vanish: otherwise the homogeneous recurrence
keeps the whole run zero, and its following nonzero impulse would give
$3\beta=-q$ with $3\nmid q$. Therefore
$3^\ell\mid\beta_t\ne0$, proving (IA-R8.1b).

The reduced coefficients of $W^{(2)}$ are

```math
\omega_t
=
2^{t+\lfloor tz/u\rfloor}3^{u-1-t},
\qquad
\max_t\omega_t<\frac{2^n}{3}.
```

A degree-$<u$ monomial product wraps at most once modulo $P_2=X^u-2$.
The exact identity

```math
D\beta_Q^{(2)}
=
[QW^{(2)}]_{P_2}
```

therefore yields

```math
D
\left\lVert
\boldsymbol\beta^{(2)}[Q]
\right\rVert_\infty
<
\frac{
2^{n+1}
\lvert\operatorname{supp}(Q)\rvert
\lVert Q\rVert_\infty
}{3}.
```

Combining this with (IA-R8.1b) proves (IA-R8.1c). Cyclic pigeonhole proves
the zero-run estimate and (IA-R8.1d). The ternary quotient recurrence and
$W^{(3)}$ give (IA-R8.1e) by the same argument with $2$ and $3$
interchanged.

For a singleton, the displayed boundary has three nonzero coefficients, all
of absolute value at most $2$ and prime to $3$. The three occupied positions
leave $u-3$ zeros in three cyclic gaps. Apply (IA-R8.1b)--(IA-R8.1c) with
$\lvert\operatorname{supp}(Q)\rvert=3$ and
$\lVert Q\rVert_\infty=2$ to obtain (IA-R8.1f). $\square$

The coefficientwise-unit hypothesis is stronger than content-primitivity.
This result does not apply merely because the coefficients of $Q$ have gcd
one.

## IA-R8.2 — Quantitative Laurent–Gouillon Sparse-Repayment Bound

**Status: Proved** in the displayed coprime IA strip for admissible
polynomials whose nonzero coefficients are $3$-adic units, using the stated
external two-logarithm estimates.

Use the theorem-local natural-log separation

```math
\mathcal L:=n\log2-u\log3>0
```

and put

```math
c_{\mathrm{LF}}:=1+\frac2{\log3}.
```

For

```math
m\in\{10,12,\ldots,30\},
```

let $C_2(m)$ be Laurent's Corollary 2 constant; in particular,
$C_2(10)=25.2$ and $C_2(26)=18.4$. Define the theorem-local bound

```math
\mathcal L_m(u)
:=
C_2(m)\log3
\left[
\max\{\log(c_{\mathrm{LF}}u)+0.38,m,1\}
\right]^2.
\tag{IA-R8.2a}
```

Every admissible $Q$ in the stated coefficient domain obeys

```math
\boxed{
\ell_\circ(\mathcal Z_{\mathrm K}(Q))\log3
<
\mathcal L_m(u)
+
\log\left(
\frac{
4\lvert\operatorname{supp}(Q)\rvert
\lVert Q\rVert_\infty
}{3}
\right).}
\tag{IA-R8.2b}
```

Gouillon's estimate specializes to

```math
\boxed{
\log\mathcal L
\ge
-C_{\mathrm G}
\max\{\log(c_{\mathrm{LF}}u)+3.1,1000\},}
\tag{IA-R8.2c}
```

where

```math
C_{\mathrm G}
=
7200(3.409+1.705)\log3
<
40{,}452.
```

Consequently, every admissible height-one cap boundary satisfies

```math
\boxed{
\lvert\operatorname{supp}(Q_J^{\mathrm K})\rvert
=
\Omega\left(\frac{u}{\log u}\right).}
\tag{IA-R8.2d}
```

### Coprime singleton large-row exclusion

If

```math
1\le u<n<2u,
\qquad
\gcd(n,u)=1,
\qquad
D>0,
\qquad
u>137{,}500{,}000{,}000,
```

then no legal singleton $e_p$ is integer admissible:

```math
\boxed{
D\nmid\rho(e_p).}
\tag{IA-R8.2e}
```

### Proof

Laurent's Corollary 2 applies to
$\mathcal L=n\log2-u\log3$ with field degree $1$,
$\log A_2=1$, $\log A_1=\log3$, and

```math
b'
=
u+\frac n{\log3}
\le
c_{\mathrm{LF}}u,
```

because $n\le2u$. It gives

```math
\log\mathcal L\ge-\mathcal L_m(u).
```

Put

```math
C
:=
\frac{
2\lvert\operatorname{supp}(Q)\rvert
\lVert Q\rVert_\infty
}{3}
3^{-\ell_\circ(\mathcal Z_{\mathrm K}(Q))}.
```

IA-R8.1 gives $\delta_{\mathrm{row}}<C$. If $C\ge1/2$,
(IA-R8.2b) is immediate. If $C<1/2$, then

```math
\mathcal L
=
-\log(1-\delta_{\mathrm{row}})
<
2\delta_{\mathrm{row}}
<
2C.
```

Comparison with Laurent's lower bound again gives (IA-R8.2b). Gouillon's
Corollary 2.3 gives (IA-R8.2c) in the displayed specialization. A height-one
cap boundary has nonzero coefficients in $\{-1,1\}$, so IA-R8.1 applies;
combining its cyclic support bound with (IA-R8.2b) proves (IA-R8.2d).

For the singleton exclusion, suppose instead that $D\mid\rho(e_p)$.
IA-R8.1f and (IA-R8.2b), with

```math
\lvert\operatorname{supp}(Q)\rvert=3,
\qquad
\lVert Q\rVert_\infty=2,
\qquad
m=10,
\qquad
C_2(10)=\frac{126}{5},
```

give

```math
\frac{u-3}{3}\log3
<
\frac{126}{5}\log3
\left[
\max\{\log(c_{\mathrm{LF}}u)+0.38,10\}
\right]^2
+
\log8.
```

Put

```math
U:=137{,}500{,}000{,}000,
\qquad
h(u):=\log(c_{\mathrm{LF}}u)+\frac{19}{50}.
```

The elementary bounds

```math
\frac23<\log2<\frac7{10},
\qquad
1<\log3,
\qquad
c_{\mathrm{LF}}<3,
\qquad
U>2^{15},
\qquad
3U<2^{39}
```

give $10<h(U)<28$. Thus the maximum is $h(u)$ for $u\ge U$. Define

```math
G(u)
:=
\frac{u-3}{3}\log3
-
\frac{126}{5}\log3\,h(u)^2
-
\log8.
```

Because $\log8/\log3<2$,

```math
\frac{G(U)}{\log3}
>
\frac{U-3}{3}
-
\frac{126}{5}\,28^2
-
2
>
0.
```

Moreover,

```math
G'(u)
=
\frac{\log3}{3}
-
\frac{252\log3\,h(u)}{5u}
>
0
\qquad
(u\ge U),
```

because $h(u)/u$ decreases and

```math
\frac{252h(u)}{5u}
\le
\frac{252\cdot28}{5U}
<
\frac13.
```

Hence $G(u)>0$ for $u>U$, contradicting the necessary strict inequality.
This proves (IA-R8.2e). $\square$

## IA-R8.3 — Endpoint Compression And Exact Jump Valuations

**Status: Proved** for an admissible nonnegative Knight-ordered legal bridge
profile. The endpoint compression and valuation formulas are unconditional
within that domain; the cost conclusion additionally assumes that every
nonzero endpoint coefficient is a $3$-adic unit.

Let

```math
[a_j,b_j],
\qquad
1\le j\le K,
```

be the maximal linear constant-height intervals of $L^{\mathrm K}$, in
increasing order. Put

```math
h_j:=L_{a_j}^{\mathrm K},
\qquad
M:=\operatorname{ht}(L),
\qquad
C_j:=2^{M-h_j}.
```

Admissibility implies vanishing at $\gamma$ of the explicit endpoint
polynomial

```math
\boxed{
Q_L^{\mathrm K}(X)
=
(2C_1-C_K)
+
\sum_{j=2}^K
(C_j-C_{j-1})X^{u-a_j}.}
\tag{IA-R8.3a}
```

It satisfies

```math
\boxed{
\lvert\operatorname{supp}(Q_L^{\mathrm K})\rvert
\le K,
\qquad
\lVert Q_L^{\mathrm K}\rVert_\infty
\le2^{M+1}.}
\tag{IA-R8.3b}
```

For an internal endpoint with nonzero coefficient, the exact valuation is

```math
\boxed{
v_3(2^A-2^B)
=
\begin{cases}
0,
&|A-B|\text{ odd},\\
1+v_3(|A-B|/2),
&|A-B|\text{ even}.
\end{cases}}
\tag{IA-R8.3c}
```

Thus an odd height jump gives a $3$-adic-unit impulse. The wrapped
coefficient

```math
2C_1-C_K
=
2^{M+1}-2^{M-h_K}
```

has the same valuation formula with effective jump $h_K+1$.

If every nonzero coefficient in (IA-R8.3a) is a $3$-adic unit, then

```math
\boxed{
\left\lceil\frac{u-K}{K}\right\rceil\log3
<
\mathcal L_m(u)
+
\log\left(\frac{4K2^{M+1}}3\right).}
\tag{IA-R8.3d}
```

For fixed $K$ this forces

```math
\boxed{
M
\ge
\frac{\log_2 3}{K}u
-
O_K((\log u)^2).}
\tag{IA-R8.3e}
```

### Proof

The IA-R2 endpoint derivative, multiplied by $2^M\gamma^u$ and simplified
using $\gamma^u=2$, telescopes over adjacent constant-height intervals and
gives (IA-R8.3a). The support and height estimates are immediate.

For an internal jump, factor

```math
2^A-2^B
=
2^{\min(A,B)}
\left(2^{|A-B|}-1\right)
```

and apply the lifting-the-exponent identity to the odd factor. This proves
(IA-R8.3c), including the wrapped coefficient after using its effective
jump $h_K+1$.

Under the coefficientwise-unit hypothesis, apply IA-R8.2b with

```math
\lvert\operatorname{supp}(Q_L^{\mathrm K})\rvert\le K,
\qquad
\lVert Q_L^{\mathrm K}\rVert_\infty\le2^{M+1},
```

and the cyclic pigeonhole bound

```math
\ell_\circ(\mathcal Z_{\mathrm K}(Q_L^{\mathrm K}))
\ge
\left\lceil\frac{u-K}{K}\right\rceil.
```

This gives (IA-R8.3d). Rearrangement with $K$ fixed gives
(IA-R8.3e). $\square$

Even height jumps can create nonunit coefficients. In that case the
compression and exact valuations survive, but the cost alternative
(IA-R8.3d)--(IA-R8.3e) is not available from this theorem.

## IA-R8.4 — Exact All-Row Cyclotomic Two-Cap Exclusion

**Status: Proved** on every coprime positive-$D$ row in the displayed IA
strip on which the height-one cap $J=\{1,3\}$ is legal.

For

```math
J=\{1,3\},
\qquad
B=1+\max J=4,
```

the canonical cap boundary is

```math
Q_J^{\mathrm K}(X)
=
X^4-X^3+X^2-X+1
=
\Phi_{10}(X).
```

Its exact dyadic resultant is

```math
\boxed{
\left|
\operatorname{Res}_2(\Phi_{10})
\right|
=
\begin{cases}
11,
&\gcd(u,10)=1,\\
31,
&\gcd(u,10)=2,\\
81,
&\gcd(u,10)=5,\\
1,
&\gcd(u,10)=10.
\end{cases}}
\tag{IA-R8.4a}
```

Uniformly on the legal cap domain,

```math
\boxed{
D\nmid\operatorname{Res}_2(\Phi_{10}).}
\tag{IA-R8.4b}
```

Therefore the cap is never integer admissible:

```math
\boxed{
D\nmid\rho(L_J).}
\tag{IA-R8.4c}
```

### Proof

The cyclotomic resultant formula gives (IA-R8.4a). If the cap were
admissible, evaluation at the common Knight unit would force

```math
D\mid\operatorname{Res}_2(\Phi_{10}).
```

Because $D$ is odd and coprime to $3$, the four values in (IA-R8.4a) leave
only

```math
D\in\{1,11,31\}.
```

The cap domain has $u\ge4$ and $n>u$, so reduction of
$D=2^n-3^u$ modulo $8$ excludes $D=1$ and $D=11$. If $D=31$, reduction
modulo $3$ forces $n$ even. Reduction modulo $16$ forces
$u\equiv0\pmod4$. Reduction modulo $5$ then forces
$n\equiv1\pmod4$, contradicting that $n$ is even. Thus every possible
divisor value is excluded, proving (IA-R8.4b).

The exact IA-R2 bridge-boundary equivalence converts the failure of boundary
admissibility into (IA-R8.4c). $\square$

## Family Boundary

IA-R8 supplies two distinct complexity mechanisms.

- IA-R8.0 is unit-free and applies to canonical boundaries of least-period
  integer-admissible legal bridges. It forces support-height complexity but
  is not itself an exclusion theorem.
- IA-R8.1--IA-R8.3 give sharper sparse-repayment costs when every nonzero
  coefficient is a $3$-adic unit. Content-primitivity alone does not meet
  that hypothesis, and even height jumps can create nonunit endpoint
  coefficients.

The family excludes legal singleton bridges only above the explicit
coprime threshold in IA-R8.2, and excludes the single legal cap
$J=\{1,3\}$ on all coprime rows in IA-R8.4. It does not reduce arbitrary
legal bridges to either class, close the noncoprime cofactor layer, prove a
row-uniform bounded-height exclusion, or exclude all nontrivial positive
integer cycles.

## Source Map

- CBR-R8 supplies IA-R8.0. Its packing inequalities are imported canonically
  from IA-R3.36, and its row-only lower bound is Gouillon's Corollary 2.3.
- RBN-R8 and RBN-R8.6 supply IA-R8.1 and its singleton specialization.
- RBN-R9 and RBN-R9.5 supply IA-R8.2 and the explicit coprime singleton
  threshold. The external source is Laurent, *Linear forms in two logarithms
  and interpolation determinants II*, Corollary 2 and Table 1; the row-only
  companion is Gouillon, *Explicit lower bounds for linear forms in two
  logarithms*, Corollary 2.3.
- RBN-R11 supplies IA-R8.3; its endpoint relation imports the canonical
  IA-R2/CRF-R50 boundary derivative.
- RBN-R12c supplies IA-R8.4 and its exact cyclotomic resultant evaluation.
