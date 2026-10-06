# IA-R5 — Low-Height Span Circuits And Closest-Row Localization

Date: 2026-07-26

Status: comparison-audited canonical-family draft; source files and monolithic canonical file remain unchanged

This file follows [`results-file-standard.md`](../../../results-file-standard.md), including its stable-label, status, scope, derivation, and reusable-named-subresult rules. It is the contained canonical draft for the `IA-R5` family and uses [`ia-canonical-symbol-glossary.md`](../../reference/ia-canonical-symbol-glossary.md).

## Definitions And Scope

Fix a coprime positive-determinant row

```math
\gcd(n,u)=1,
\qquad
0<z=n-u<u,
\qquad
D=2^n-3^u>0.
```

Put

```math
\lambda_3:=\log_2 3,
\qquad
\varepsilon_{n,u}:=n-u\lambda_3,
\qquad
\Lambda_{n,u}:=\frac{2^n}{3^u}=2^{\varepsilon_{n,u}}.
```

Let $L=(L_t)_{t\in\mathbb Z/u\mathbb Z}$ be a least-period, integer-admissible nonzero legal bridge. Write

```math
a_t
:=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor,
\qquad
L_r^{\mathrm K}:=L_{\pi(r)},
```

where $\pi$ inverts $t\mapsto[tz]_u$. Its bridge height and Knight boundary polynomial are

```math
\operatorname{ht}(L)
:=
\max_tL_t
=
\max_rL_r^{\mathrm K},
```

```math
v_r(L)
:=
2^{\operatorname{ht}(L)-L_r^{\mathrm K}},
\qquad
\mathbf v(L)
:=
\bigl(v_0(L),\ldots,v_{u-1}(L)\bigr),
```

```math
\partial^{\mathrm K}v
:=
(2v_0-v_{u-1})
+
\sum_{r=1}^{u-1}(v_r-v_{r-1})X^{u-r},
\qquad
Q_L^{\mathrm K}
:=
\partial^{\mathrm K}\mathbf v(L).
```

Define the canonical span cost

```math
P_2(X):=X^u-2,
\qquad
f_1(X):=2X^z-3,
```

and the dyadic repayment representative

```math
\beta_Q^{(2)}
:=
\mathsf G_{f_1}^{(2)}Q
=
\frac1D[QW^{(2)}]_{P_2}.
```

Integer admissibility means that $\beta_{Q_L^{\mathrm K}}^{(2)}$ has integral coefficients. For temporal phase $t$, put

```math
r_t:=[tz]_u,
\qquad
q_t:=[X^{r_t}]Q_L^{\mathrm K},
\qquad
\beta_t^{\mathrm{temp}}
:=
\boldsymbol\beta^{(2)}[Q_L^{\mathrm K}]_{r_t}.
```

Assume throughout the core theorem that

```math
\operatorname{ht}(L)\le2.
```

Let

```math
\operatorname{Src}(Q_L^{\mathrm K})
:=
\{t\in\{0,\ldots,u-1\}:q_t\ne0\}.
```

Enumerate this set in cyclic order as

```math
0\le
t_1^\star<\cdots<t_m^\star<u,
\qquad
t_{m+1}^\star:=t_1^\star+u,
\qquad
m:=\#\operatorname{Src}(Q_L^{\mathrm K}),
```

and define

```math
r_i^\star:=[zt_i^\star]_u,
\qquad
\ell_i:=t_{i+1}^\star-t_i^\star,
```

```math
z_i
:=
\sum_{t=t_i^\star}^{t_{i+1}^\star-1}a_t,
\qquad
n_i^{\mathrm{sp}}
:=
\ell_i+z_i,
```

```math
y_i
:=
\frac{
\boldsymbol\beta^{(2)}[Q_L^{\mathrm K}]_{r_i^\star}
}{
3^{\ell_i-1}
}.
```

Thus

```math
\sum_i\ell_i=u,
\qquad
\sum_i z_i=z,
\qquad
\sum_i n_i^{\mathrm{sp}}=n.
```

The contracted span transfer matrix is the cyclic matrix

```math
\left(
\mathcal C_{\mathrm{span}}\mathbf y
\right)_i
:=
2^{n_i^{\mathrm{sp}}}y_i
-
3^{\ell_{i+1}}y_{i+1}.
```

All contracted indices are cyclic modulo $m$.

## Imported Foundations

The family uses the following proved inputs.

1. The IA-R2 legal-boundary construction gives $Q_L^{\mathrm K}$ and the coefficient bounds for bridges of height at most two.
2. The IA-R3 integral-repayment criterion identifies integer admissibility with integrality of $\beta_{Q_L^{\mathrm K}}^{(2)}$; least-period admissibility supplies full coefficient support.
3. The IA-R4 positive-circuit and pin framework supplies exact positive CRT representatives and finite correction circuits once positivity has been established.
4. The row-locality conclusion uses the explicit linear-forms estimate imported in RBN-R9.3 from Gouillon.

The proofs below restate every additional low-height argument used in this family.

## IA-R5.0 — Low-Height Span-Circuit And Closest-Row Theorem

**Status: Proved under the displayed family hypotheses.**

The temporal repayment recurrence is

```math
\boxed{
q_{t+1}
=
2^{1+a_t}\beta_t^{\mathrm{temp}}
-
3\beta_{t+1}^{\mathrm{temp}}.}
\tag{IA-R5.1}
```

If

```math
q_{t+1}=\cdots=q_{t+\ell}=0,
```

then the source-free temporal run of length $\ell$ forces

```math
\boxed{
3^\ell\mid\beta_t^{\mathrm{temp}},
\qquad
\left|\beta_t^{\mathrm{temp}}\right|\ge3^\ell.}
\tag{IA-R5.2}
```

Every sign-changing edge satisfies $\lvert q_{t+1}\rvert\ge5$. More generally, if at most one source coefficient has magnitude at least five, then all coefficients of $\beta_{Q_L^{\mathrm K}}^{(2)}$ are positive. The height-at-most-two boundary alphabet satisfies this hypothesis. Let $x_t$ be the positive odd-phase orbit coordinates and put $x_{\min}:=\min_t x_t$. If the theorem-local scaled coordinates are

```math
\widetilde x_r
:=
2^{\operatorname{ht}(L)-L_r^{\mathrm K}}x_{\pi(r)},
```

then positivity is equivalent to

```math
\boxed{
\widetilde x_0
<
\widetilde x_1
<
\cdots
<
\widetilde x_{u-1}
<
2\widetilde x_0.}
\tag{IA-R5.3}
```

Every $y_i$ is a positive integer, and the integral repayment contracts exactly to

```math
\boxed{
2^{n_i^{\mathrm{sp}}}y_i
-
3^{\ell_{i+1}}y_{i+1}
=
q_{t_{i+1}^\star},
\qquad
i\pmod m.}
\tag{IA-R5.4}
```

The contracted circuit satisfies

```math
\boxed{
\det\mathcal C_{\mathrm{span}}=D,
\qquad
\operatorname{SNF}(\mathcal C_{\mathrm{span}})
=
\operatorname{diag}(1,\ldots,1,D).}
\tag{IA-R5.5}
```

Its adjacent pins are

```math
\boxed{
\begin{aligned}
y_i
&\equiv
2^{-n_i^{\mathrm{sp}}}q_{t_{i+1}^\star}
&&\pmod{3^{\ell_{i+1}}},\\
y_i
&\equiv
-3^{-\ell_i}q_{t_i^\star}
&&\pmod{2^{n_{i-1}^{\mathrm{sp}}}}.
\end{aligned}}
\tag{IA-R5.6}
```

Define the weighted bridge area and exact available budget by

```math
\operatorname{area}(L;\theta)
:=
\sum_{r=0}^{u-1}
\left(
1-2^{-L_r^{\mathrm K}}
\right)
\theta^{u-1-r},
```

```math
\operatorname{budget}(L)
:=
2^{\operatorname{ht}(L)}
\left[
1-
\left(2^{1/u}-1\right)
\operatorname{area}\left(L;2^{1/u}\right)
\right].
```

The exact positive span-area budget is

```math
\boxed{
\sum_{i=1}^m
2^{r_i^\star/u}
y_i3^{\ell_i}
\left(
\Lambda_{n,u}^{\ell_i/u}-1
\right)
=
\operatorname{budget}(L).}
\tag{IA-R5.7}
```

It implies the repayment-mass coordinate floor

```math
\boxed{
\widetilde x_0\ge u,
\qquad
x_{\min}\ge
\frac{u}{2^{\operatorname{ht}(L)}}.}
\tag{IA-R5.8}
```

The low-height closest-row conclusion is

```math
\boxed{
0<\varepsilon_{n,u}<1,
\qquad
n=\lceil u\lambda_3\rceil.}
\tag{IA-R5.9}
```

At height one, the stronger quantitative estimate is

```math
\boxed{
\varepsilon_{n,u}
\le
u\log_2\left(1+\frac{2}{3u}\right)
<
\frac{2}{3\log2}
<
1.}
```

For $u\ge67$,

```math
\boxed{
\frac zu
=
\lambda_3-1+\frac{\varepsilon_{n,u}}u,
\qquad
\frac12<\frac zu<\frac35.}
```

Consequently, the lower-mechanical increment word contains neither `00` nor `111`. Every contracted span satisfies

```math
\boxed{
\ell_i3^{\ell_i}
\left(
\Lambda_{n,u}^{1/u}-1
\right)
\le
3^{\ell_i}
\left(
\Lambda_{n,u}^{\ell_i/u}-1
\right)
\le
Q_L^{\mathrm K}(2^{1/u})
\le
2^{\operatorname{ht}(L)}
\le4,
\qquad
y_i
\le
\frac{4}{
3\left(\Lambda_{n,u}^{1/u}-1\right)
}.}
\tag{IA-R5.10}
```

If the reduced fraction $n/u$ is not a continued-fraction convergent of $\lambda_3$, then

```math
\boxed{
\Lambda_{n,u}^{1/u}-1
\ge
\frac{\log2}{2u^2},
\qquad
\ell_i3^{\ell_i}
\le
\frac{8u^2}{\log2}.}
\tag{IA-R5.11}
```

Hence

```math
\max_i\ell_i
\le
2\log_3u+O(1),
\qquad
\#\operatorname{Src}(Q_L^{\mathrm K})
\ge
\frac{u}{2\log_3u+O(1)}.
```

Put

```math
c_G:=1+\frac2{\log3},
\qquad
C_G:=7200(3.409+1.705)\log3,
```

```math
\mathcal L_G(u)
:=
C_G
\max\{\log(c_Gu)+3.1,1000\}.
```

For every closest row, including upper convergents, the imported Gouillon estimate gives

```math
\boxed{
\Lambda_{n,u}^{1/u}-1
\ge
\frac{e^{-\mathcal L_G(u)}}u,
\qquad
\ell_i3^{\ell_i}
\le
4u e^{\mathcal L_G(u)}.}
\tag{IA-R5.12}
```

Consequently the largest span has length $O(\log u)$ and

```math
\#\operatorname{Src}(Q_L^{\mathrm K})
=
\Omega\left(\frac{u}{\log u}\right)
```

along every sequence in this low-height closest-row domain.

### Proof

The identity

```math
f_1\beta_{Q_L^{\mathrm K}}^{(2)}
=
Q_L^{\mathrm K}
\quad\text{in }\mathbb Z[X]/(P_2)
```

and coefficient comparison in temporal order give (IA-R5.1). Iteration across a zero-source run gives

```math
2^{\ell+\sum a_t}\beta_t^{\mathrm{temp}}
=
3^\ell\beta_{t+\ell}^{\mathrm{temp}}.
```

Coprimality of two and three gives the divisibility in (IA-R5.2), while full support and integrality give its size bound.

Across a zero source, (IA-R5.1) shows that adjacent repayment coefficients have the same sign. Across a sign-changing edge,

```math
\left|q_{t+1}\right|
=
2^{1+a_t}
\left|\beta_t^{\mathrm{temp}}\right|
+
3
\left|\beta_{t+1}^{\mathrm{temp}}\right|
\ge5.
```

The height-at-most-two boundary alphabet has at most one coefficient of magnitude at least five. A zero-free cyclic sequence has an even number of sign changes, so none occurs. Since

```math
\beta_{Q_L^{\mathrm K}}^{(2)}(1)
=
\widetilde x_0
>
0,
```

all coefficients are positive. Applying the definition of $\partial^{\mathrm K}$ to the scaled orbit coordinates gives

```math
[X^{u-r}]\beta_{Q_L^{\mathrm K}}^{(2)}
=
\widetilde x_r-\widetilde x_{r-1}
\quad(1\le r<u),
```

and

```math
[X^0]\beta_{Q_L^{\mathrm K}}^{(2)}
=
2\widetilde x_0-\widetilde x_{u-1}.
```

This proves (IA-R5.3).

Iterating (IA-R5.1) from $t_i^\star$ to $t_{i+1}^\star$ gives

```math
2^{n_i^{\mathrm{sp}}}
\beta_{t_i^\star}^{\mathrm{temp}}
-
3^{\ell_i}
\beta_{t_{i+1}^\star}^{\mathrm{temp}}
=
3^{\ell_i-1}q_{t_{i+1}^\star}.
```

The divisibility in (IA-R5.2) and the definition of $y_i$ give (IA-R5.4). In the determinant expansion of $\mathcal C_{\mathrm{span}}$, the diagonal permutation contributes $2^n$ and the cyclic permutation contributes $-3^u$. A proper minor supported on the diagonal is a power of two, while a complementary proper minor supported on the cyclic off-diagonal is a power of three. Their gcd is one, so the Smith divisibility chain proves (IA-R5.5). Reduction of (IA-R5.4) modulo its two coprime edge coefficients proves (IA-R5.6).

At $2^{1/u}$, the source-free response on each span is a geometric progression. Summing those progressions gives the left side of (IA-R5.7). Direct evaluation of $Q_L^{\mathrm K}=\partial^{\mathrm K}\mathbf v(L)$ gives

```math
Q_L^{\mathrm K}(2^{1/u})
=
\operatorname{budget}(L),
```

which proves the identity. Positivity and integrality make all $u$ repayment coefficients at least one, so their sum is $\widetilde x_0\ge u$. The factor-two ordering and the definition of $\widetilde x_r$ then give (IA-R5.8).

For height one, torus closure and (IA-R5.8) give

```math
\varepsilon_{n,u}
\le
u\log_2\left(1+\frac{2}{3u}\right)
<
\frac{2}{3\log2}
<
1.
```

For height two, suppose $\varepsilon_{n,u}>1$. Set, within this paragraph only,

```math
\theta:=2^{1/u},
\qquad
\eta:=\Lambda_{n,u}^{1/u}.
```

Then $\eta-1>\theta-1$. The budget identity, the pointwise bound

```math
\operatorname{area}(L;\theta)
\ge
\operatorname{area}(L;1),
```

IA-R5.16, and IA-R5.17 give

```math
4
\ge
Q_L^{\mathrm K}(\theta)
+
4(\theta-1)\operatorname{area}(L;1)
>
3
+
6(\eta-1)(u-m)
+
\frac52(\theta-1)(m-1).
```

Because $6(\eta-1)>(5/2)(\theta-1)$, the right side is minimized at $m=u$. Hence

```math
4
>
3
+
\frac52
\left(2^{1/u}-1\right)
(u-1).
```

The added term exceeds one for $u=2$ directly and for $u\ge3$ from

```math
2^{1/u}-1>\frac{\log2}{u}.
```

The case $u=1$ is immediate, so this is a contradiction. Irrationality of $\lambda_3$ rules out $\varepsilon_{n,u}=1$. Since $D>0$ already gives $\varepsilon_{n,u}>0$, this proves (IA-R5.9).

The identity

```math
\frac zu
=
\lambda_3-1+\frac{\varepsilon_{n,u}}u
```

and $u\ge67$ give $1/2<z/u<3/5$. Balancedness of the lower-mechanical word therefore forbids `00` and `111`. Each positive summand in (IA-R5.7) is at most $\operatorname{budget}(L)\le2^{\operatorname{ht}(L)}\le4$. Dropping positive factors and using

```math
\Lambda_{n,u}^{\ell_i/u}-1
\ge
\ell_i
\left(
\Lambda_{n,u}^{1/u}-1
\right)
```

proves (IA-R5.10).

Off the continued-fraction convergents, Legendre's theorem gives

```math
\frac{\varepsilon_{n,u}}u
\ge
\frac1{2u^2}.
```

Since $e^x-1\ge x$, this and (IA-R5.10) prove (IA-R5.11). The imported Gouillon estimate gives

```math
\varepsilon_{n,u}\log2
\ge
e^{-\mathcal L_G(u)}.
```

Applying $e^x-1\ge x$ again and then (IA-R5.10) proves (IA-R5.12). Taking logarithms bounds every $\ell_i$ by $O(\log u)$; because $\sum_i\ell_i=u$, the source-count lower bound follows. $\square$

## IA-R5.13 — Low-Height Normal Forms And Exact Span Reconstruction

**Status: Proved under the displayed row and bridge hypotheses; the normal forms require only legality, the integral reconstruction requires integer admissibility, and positivity requires least period and height at most two.**

If $\operatorname{ht}(L)=1$, put

```math
J:=\{r:L_r^{\mathrm K}=1\}.
```

If $\operatorname{ht}(L)=2$, put

```math
J_1:=\{r:L_r^{\mathrm K}\ge1\},
\qquad
J_2:=\{r:L_r^{\mathrm K}=2\}\subseteq J_1.
```

Then

```math
\operatorname{ht}(L)=1:
\qquad
Q_L^{\mathrm K}
=
2-\partial^{\mathrm K}\mathbf1_J,
\tag{IA-R5.13a}
```

and

```math
\operatorname{ht}(L)=2:
\qquad
Q_L^{\mathrm K}
=
4
-
2\partial^{\mathrm K}\mathbf1_{J_1}
-
\partial^{\mathrm K}\mathbf1_{J_2}.
\tag{IA-R5.13b}
```

At height one, the constant coefficient is $2$ or $3$, every internal nonzero coefficient belongs to $\{\pm1\}$, and the internal signs alternate across the endpoints of the linear intervals of $J$. At height two, the constant coefficient is $4$, $6$, or $7$, and every internal nonzero coefficient belongs to

```math
\{\pm1,\pm2,\pm3\}.
```

In both cases,

```math
\left|\operatorname{supp}(Q_L^{\mathrm K})\right|
=
\#\operatorname{Src}(Q_L^{\mathrm K}),
\qquad
Q_L^{\mathrm K}(1)
=
2^{\operatorname{ht}(L)}.
```

The contracted system (IA-R5.4) is equivalent to the full integral repayment problem: every integral solution $\mathbf y$ reconstructs each omitted coefficient of $\beta_{Q_L^{\mathrm K}}^{(2)}$ integrally by the zero-source recurrence, and every integral repayment contracts to that $\mathbf y$.

Each edge also satisfies

```math
\boxed{
\gcd(y_i,y_{i+1})
\mid
q_{t_{i+1}^\star}.}
\tag{IA-R5.13c}
```

Under the least-period low-height hypotheses, every $y_i>0$ and the signed compressed closure is

```math
\boxed{
\Lambda_{n,u}
=
\prod_{i=1}^m
\left(
1+
\frac{q_{t_i^\star}}{3^{\ell_i}y_i}
\right),}
\tag{IA-R5.13d}
```

equivalently

```math
\boxed{
\varepsilon_{n,u}
=
\sum_{i=1}^m
\log_2
\left(
1+
\frac{q_{t_i^\star}}{3^{\ell_i}y_i}
\right).}
\tag{IA-R5.13e}
```

### Proof

At height one,

```math
v_r(L)=2-\mathbf1_J(r),
```

and at height two,

```math
v_r(L)
=
4-2\mathbf1_{J_1}(r)-\mathbf1_{J_2}(r).
```

Apply the linear boundary map $\partial^{\mathrm K}$ to obtain (IA-R5.13a)--(IA-R5.13b); coefficient comparison gives the alphabets and endpoint claims. The contraction and zero-source divisibility were proved in IA-R5.0. Iterating the zero-source recurrence in the reverse direction reconstructs all omitted coefficients without division by a nonunit, proving equivalence. Reducing one contracted edge modulo common divisors proves (IA-R5.13c). Finally divide (IA-R5.4) by $3^{\ell_{i+1}}y_{i+1}$ and multiply cyclically. The amplitude ratios telescope, proving (IA-R5.13d), and base-two logarithms give (IA-R5.13e). $\square$

## IA-R5.14 — Exact Span-Area Rearrangement Bounds

**Status: Proved whenever the dyadic repayment is coefficientwise positive; the amplitude-free bounds additionally require integrality.**

For every positive rational repayment,

```math
\boxed{
Q_L^{\mathrm K}(2^{1/u})
=
\sum_{i=1}^m
2^{r_i^\star/u}
y_i3^{\ell_i}
\left(
\Lambda_{n,u}^{\ell_i/u}-1
\right)
=
\operatorname{budget}(L).}
\tag{IA-R5.14a}
```

Every term is positive, and

```math
\operatorname{area}\left(L;2^{1/u}\right)
\ge
\frac{
\#\operatorname{Src}(Q_L^{\mathrm K})-1
}{
2^{\operatorname{ht}(L)+1}
},
\tag{IA-R5.14b}
```

```math
Q_L^{\mathrm K}(2^{1/u})
\le
2^{\operatorname{ht}(L)}
-
\frac{
\#\operatorname{Src}(Q_L^{\mathrm K})-1
}{2}
\left(2^{1/u}-1\right).
\tag{IA-R5.14c}
```

Order the explicit positive quantities

```math
\left[
y_i3^{\ell_i}
\left(
\Lambda_{n,u}^{\ell_i/u}-1
\right)
\right]_{(1)}^\downarrow
\ge\cdots\ge
\left[
y_i3^{\ell_i}
\left(
\Lambda_{n,u}^{\ell_i/u}-1
\right)
\right]_{(m)}^\downarrow.
```

The distinct exponents $r_i^\star$ give

```math
\boxed{
Q_L^{\mathrm K}(2^{1/u})
\ge
\sum_{j=1}^m
2^{(j-1)/u}
\left[
y_i3^{\ell_i}
\left(
\Lambda_{n,u}^{\ell_i/u}-1
\right)
\right]_{(j)}^\downarrow.}
\tag{IA-R5.14d}
```

If the repayment is integral, then $y_i\ge1$, so

```math
\boxed{
\sum_{j=1}^m
2^{(j-1)/u}
\left[
3^{\ell_i}
\left(
\Lambda_{n,u}^{\ell_i/u}-1
\right)
\right]_{(j)}^\downarrow
\le
2^{\operatorname{ht}(L)}
-
\frac{m-1}{2}
\left(2^{1/u}-1\right),}
\tag{IA-R5.14e}
```

and

```math
\boxed{
u3^{u/m}
\left(
2^{\varepsilon_{n,u}/u}-1
\right)
\le
2^{\operatorname{ht}(L)}
-
\frac{m-1}{2}
\left(2^{1/u}-1\right).}
\tag{IA-R5.14f}
```

### Proof

The geometric span decomposition and direct boundary evaluation in IA-R5.0 prove (IA-R5.14a). Scalar coarea gives

```math
\sum_r
\left(
1-2^{-L_r^{\mathrm K}}
\right)
=
\sum_{h\ge1}2^{-h}
\left|\{r:L_r^{\mathrm K}\ge h\}\right|.
```

Every nonempty linear component contributes an endpoint to the boundary. The closing coefficient has magnitude at least $2^{\operatorname{ht}(L)}$, while each of the other $m-1$ supported coefficients has magnitude at least one. This gives (IA-R5.14b), and substituting it into the budget identity gives (IA-R5.14c).

The $r_i^\star$ are distinct residues in $\{0,\ldots,u-1\}$. Rearrangement minimizes their weighted sum by pairing the largest explicit unweighted span quantities with $1,2^{1/u},\ldots,2^{(m-1)/u}$, proving (IA-R5.14d). Integrality gives $y_i\ge1$, proving (IA-R5.14e). Finally,

```math
\Lambda_{n,u}^{\ell/u}-1
\ge
\ell
\left(
\Lambda_{n,u}^{1/u}-1
\right),
```

and convexity gives

```math
\sum_i\ell_i3^{\ell_i}
\ge
u3^{u/m}.
```

These inequalities prove (IA-R5.14f). $\square$

## IA-R5.15 — CRT Amplitude Floors And Neutral-Segment Restrictions

**Status: Proved for every positive integral contracted system in the declared low-height domain.**

The adjacent pin modulus is

```math
\mathcal N_i^{\mathrm{pin}}
:=
2^{n_{i-1}^{\mathrm{sp}}}3^{\ell_{i+1}}.
```

Let $\mu_i^{\mathrm{pin}}\in[1,\mathcal N_i^{\mathrm{pin}}]$ be the least positive representative satisfying the two congruences in (IA-R5.6). Then

```math
\boxed{
y_i\ge\mu_i^{\mathrm{pin}}.}
\tag{IA-R5.15a}
```

With decreasing rearrangement denoted by a down arrow,

```math
\boxed{
\sum_{j=1}^m
2^{(j-1)/u}
\left[
\mu_i^{\mathrm{pin}}3^{\ell_i}
\left(
\Lambda_{n,u}^{\ell_i/u}-1
\right)
\right]_{(j)}^\downarrow
\le
\operatorname{budget}(L)
\le
2^{\operatorname{ht}(L)}
-
\frac{m-1}{2}
\left(2^{1/u}-1\right).}
\tag{IA-R5.15b}
```

If $y_i=y_{i+1}=1$, then

```math
\boxed{
\left(
n_i^{\mathrm{sp}},
\ell_{i+1},
q_{t_{i+1}^\star}
\right)
\in
\{(2,1,1),(1,1,-1),(3,2,-1)\}.}
\tag{IA-R5.15c}
```

A height-one contracted cycle cannot have every amplitude equal to one. More generally,

```math
\boxed{
2\mid q_{t_{i+1}^\star}
\Longrightarrow
2\mid y_{i+1},
\qquad
3\mid q_{t_{i+1}^\star}
\Longrightarrow
3\mid y_i.}
\tag{IA-R5.15d}
```

For every nonempty segment $I$ of consecutive contracted edges, repeated elimination gives

```math
2^{n(I)}y_{\mathrm{in}}
-
3^{\ell(I)}y_{\mathrm{out}}
=
\operatorname{source}(I),
\tag{IA-R5.15e}
```

where $n(I)$ and $\ell(I)$ are the summed physical and odd-step lengths and $\operatorname{source}(I)$ is the corresponding integral contracted source sum. If $\operatorname{source}(I)=0$, the first source of $I$ is divisible by three and its last source is even.

No nonempty proper segment of a height-one contracted circuit is neutral. At height two, the only neutral two-source motif using two internal sources is

```math
\boxed{
\left(
n(I),\ell(I),q_{\mathrm{first}},q_{\mathrm{last}}
\right)
=
(1,1,3,-2)}
\tag{IA-R5.15f}
```

or its simultaneous sign reverse.

### Proof

The two pin moduli in (IA-R5.6) are coprime, so the Chinese remainder theorem gives a unique class modulo $\mathcal N_i^{\mathrm{pin}}$. Positivity proves (IA-R5.15a). Substitute this lower bound into IA-R5.14d and use IA-R5.14a--IA-R5.14c to prove (IA-R5.15b).

If two adjacent amplitudes are one, (IA-R5.4) becomes

```math
q_{t_{i+1}^\star}
=
2^{n_i^{\mathrm{sp}}}-3^{\ell_{i+1}}.
```

The positive solutions of $2^A-3^\ell=1$ and $3^\ell-2^A=1$ are respectively $(A,\ell)=(2,1)$ and $(1,1),(3,2)$, proving (IA-R5.15c). The height-one anchor is two or three and cannot equal such a difference, which proves the all-unit exclusion. Reduction of (IA-R5.4) modulo two and three proves (IA-R5.15d).

Successive substitution proves (IA-R5.15e). In its explicit source sum, only the first term need not contain a factor of three and only the last need not contain a factor of two. Neutrality therefore forces the endpoint divisibilities. The height-one alphabet has either anchor three and no even source, or anchor two and no source divisible by three, so no proper neutral segment exists. For two internal height-two sources, neutrality has the form

```math
2^Aq_{\mathrm{first}}
+
3^\ell q_{\mathrm{last}}
=
0,
\qquad
q_{\mathrm{first}},q_{\mathrm{last}}
\in
\{\pm1,\pm2,\pm3\}.
```

Unique factorization gives $A=\ell=1$ and the motif in (IA-R5.15f). $\square$

## IA-R5.16 — Baseline Span And Divisibility Cost

**Status: Proved under the family hypotheses with $\operatorname{ht}(L)=2$.**

Let $E_2$ and $E_3$ count occupied sources whose coefficients are divisible by two and three, respectively.

Then

```math
\boxed{
\sum_i
2^{r_i^\star/u}
3^{\ell_i-1}
\sum_{k=0}^{\ell_i-1}
\Lambda_{n,u}^{k/u}
\ge
\frac1{2^{1/u}-1}
+
2
\left(
u-\#\operatorname{Src}(Q_L^{\mathrm K})
\right),}
\tag{IA-R5.16a}
```

```math
\boxed{
\sum_i(y_i-1)
\ge
E_2+2E_3,}
\tag{IA-R5.16b}
```

and

```math
\boxed{
Q_L^{\mathrm K}(2^{1/u})
\ge
3
\left(
\Lambda_{n,u}^{1/u}-1
\right)
\left[
\frac1{2^{1/u}-1}
+
2
\left(
u-\#\operatorname{Src}(Q_L^{\mathrm K})
\right)
+
E_2+2E_3
\right].}
\tag{IA-R5.16c}
```

### Proof

The spans partition all Knight exponent residues. A unit span pays its one $2^{1/u}$-weight exactly. For $\ell_i\ge2$, the quantity $\ell_i3^{\ell_i-1}$ exceeds the sum of its fewer than $2\ell_i$ assigned $2^{1/u}$-weights by at least $2(\ell_i-1)$. Summing and using

```math
\sum_{r=0}^{u-1}2^{r/u}
=
\frac1{2^{1/u}-1}
```

proves (IA-R5.16a). The divisibility implications in IA-R5.15d force one unit of amplitude cost for each even source and two for each source divisible by three; a joint hit costs at least five. This proves (IA-R5.16b). Substitution into the span identity IA-R5.14a proves (IA-R5.16c). $\square$

## IA-R5.17 — Three-Level Area–Pin Incidence

**Status: Proved under the family hypotheses with $\operatorname{ht}(L)=2$.**

Let $N_{01},N_{02},N_{12}$ count the $\#\operatorname{Src}(Q_L^{\mathrm K})-1$ ordinary internal transitions between the three Knight-height levels $0,1,2$.

Then

```math
\boxed{
3(E_2+2E_3)+4\operatorname{area}(L;1)
\ge
\frac52
\left(
\#\operatorname{Src}(Q_L^{\mathrm K})-1
\right).}
\tag{IA-R5.17}
```

### Proof

The source alphabet gives

```math
E_2\ge N_{01},
\qquad
E_3\ge N_{02}.
```

If $N_h$ counts Knight residues at height $h$, then

```math
4\operatorname{area}(L;1)=2N_1+3N_2.
```

Charge half of each vertex weight to each of its at most two incident transition edges. This gives

```math
4\operatorname{area}(L;1)
\ge
N_{01}
+
\frac32N_{02}
+
\frac52N_{12}.
```

Add the pin costs and use

```math
N_{01}+N_{02}+N_{12}
=
\#\operatorname{Src}(Q_L^{\mathrm K})-1
```

to obtain (IA-R5.17). $\square$

## Consequences And Interfaces

The shared output to IA-R6 is the exact integral contracted circuit

```math
\mathcal C_{\mathrm{span}}\mathbf y=\mathbf q,
\qquad
\det\mathcal C_{\mathrm{span}}=D,
\qquad
\operatorname{SNF}(\mathcal C_{\mathrm{span}})
=
\operatorname{diag}(1,\ldots,1,D).
```

IA-R6 may apply prime-depth and chord-resonance arguments to this matrix. Its adjugate numerator vector and scalar elimination numerator are IA-R6-local objects and are not defined here.

## Open Boundary

Closest-row localization is not a cycle exclusion. This family does not prove a pin-perfect obstruction, a row-uniform determining radius, high-rank sign control, or nonexistence of nontrivial positive integer cycles. General sparse-boundary complexity beyond height two belongs to IA-R8.

## Source Map

| Canonical result | Principal source | Preserved content |
|---|---|---|
| `IA-R5.0`, equations `IA-R5.1`--`IA-R5.12` | monolithic `IA-R5`; CBR-R5, CBR-R7, CBR-R9, CBR-R13, CBR-R18, CBR-R19 | Recurrence, positivity, contraction, Smith form, pins, exact budget, closest-row theorem, grammar, and locality |
| `IA-R5.13` | CBR-R9 | Low-height alphabets, exact reverse reconstruction, gcd pins, and signed closure |
| `IA-R5.14` | CBR-R13 | Scalar coarea, rearrangement, and amplitude-free span inequality |
| `IA-R5.15` | CBR-R14 | CRT amplitude floor, unit transitions, divisibility, and neutral segments |
| `IA-R5.16` | CBR-R18.3 | Baseline span and divisibility cost |
| `IA-R5.17` | CBR-R18.4 | Three-level area--pin incidence |

The source files and [`ia-canonical-results.md`](../../results/ia-canonical-results.md) remain unchanged for side-by-side comparison.
