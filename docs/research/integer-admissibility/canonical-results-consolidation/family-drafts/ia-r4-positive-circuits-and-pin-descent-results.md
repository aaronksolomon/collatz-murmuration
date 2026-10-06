# IA-R4 — Positive Circuits And Finite Pin Descent

Date: 2026-07-26

Status: comparison-audited canonical-family draft; source files and monolithic canonical file remain unchanged

This file follows [`results-file-standard.md`](../../../results-file-standard.md), including its stable-label, status, scope, derivation, and reusable-named-subresult rules. It is the contained canonical draft for the `IA-R4` family and uses [`ia-canonical-symbol-glossary.md`](../../reference/ia-canonical-symbol-glossary.md).

## Definitions And Scope

All indices in the abstract circuit below are cyclic modulo a fixed integer
$m\ge1$. Consider

```math
A_iv_i-B_iv_{i+1}=q_i,
\qquad
0\le v_i\le Y_i,
\tag{IA-R4.1}
```

where every $A_i\ge2$ is a power of two and every $B_i\ge3$ is a power of
three. In particular, every dyadic coefficient is coprime to every ternary
coefficient. Assume throughout that

```math
\prod_iA_i\ne\prod_iB_i.
```

The variables in this abstract circuit are theorem-local. The canonical
contracted-span specialization is stated separately below, where the
persistent pin-lift notation of the IA glossary applies.

## IA-R4.0 — Positive Circuit And Finite Pin-Descent Theorem

**Status: Proved.**

### Adjacent CRT descent

Let $\bar\mu_i$ be the least nonnegative simultaneous solution of

```math
v_i\equiv A_i^{-1}q_i\pmod{B_i},
\qquad
v_i\equiv-B_{i-1}^{-1}q_{i-1}\pmod{A_{i-1}},
```

and put

```math
\mathcal N_i:=A_{i-1}B_i.
```

Every nonnegative integral solution has the unique form

```math
\boxed{
v_i=\bar\mu_i+\mathcal N_iv_i',
\qquad
v_i'\in\mathbb Z_{\ge0},}
\tag{IA-R4.2}
```

where

```math
\boxed{
A_{i-1}v_i'-B_{i+1}v_{i+1}'
=
\frac{q_i-A_i\bar\mu_i+B_i\bar\mu_{i+1}}{A_iB_i}.}
\tag{IA-R4.3}
```

The right side is integral, and the residual circuit has the same dyadic and
ternary coefficient products as the original circuit. Its coordinate caps
are

```math
0\le v_i'
\le
\left\lfloor
\frac{Y_i-\bar\mu_i}{\mathcal N_i}
\right\rfloor.
```

Iteration therefore decides bounded nonnegative solvability after at most

```math
\boxed{
R:=
\left\lceil
\log_6\left(1+\max_iY_i\right)
\right\rceil}
\tag{IA-R4.4}
```

levels.

More precisely, suppose descent level $a$ has the exact budget

```math
\operatorname{gap}^{(a)}
+
\sum_i\operatorname{basewt}_i^{(a)}v_i^{(a)}
=0,
\qquad
\operatorname{basewt}_i^{(a)}>0,
```

and write

```math
v_i^{(a)}
=
\bar\mu_i^{(a)}
+
\mathcal N_i^{(a)}v_i^{(a+1)}.
```

Define

```math
\operatorname{gap}^{(a+1)}
:=
\operatorname{gap}^{(a)}
+
\sum_i
\operatorname{basewt}_i^{(a)}
\bar\mu_i^{(a)},
\qquad
\operatorname{basewt}_i^{(a+1)}
:=
\operatorname{basewt}_i^{(a)}
\mathcal N_i^{(a)}.
```

Every accepted solution obeys the exact monotone chain

```math
\operatorname{gap}^{(0)}
\le
\operatorname{gap}^{(1)}
\le\cdots\le
\operatorname{gap}^{(R)}
=0
```

at the terminal zero vector.

### Positive normalization and exact budget

For strictly positive solutions, define

```math
\epsilon_i:=\mathbf1_{\{\bar\mu_i=0\}},
\qquad
\mu_i^+:=\bar\mu_i+\epsilon_i\mathcal N_i.
```

Then every positive integral solution has the unique form

```math
\boxed{
v_i=\mu_i^++\mathcal N_it_i,
\qquad
t_i\in\mathbb Z_{\ge0}.}
\tag{IA-R4.5}
```

Define the nonnegative and positive defect sources by

```math
\delta_i^0
:=
\frac{q_i-A_i\bar\mu_i+B_i\bar\mu_{i+1}}{A_iB_i},
\qquad
\delta_i^+
:=
\frac{q_i-A_i\mu_i^++B_i\mu_{i+1}^+}{A_iB_i}.
```

They satisfy

```math
\boxed{
\delta_i^+
=
\delta_i^0
-A_{i-1}\epsilon_i
+B_{i+1}\epsilon_{i+1}.}
\tag{IA-R4.6}
```

The two digit systems are affinely conjugate:

```math
v_i'=t_i+\epsilon_i,
```

```math
A_{i-1}t_i-B_{i+1}t_{i+1}=\delta_i^+
\iff
A_{i-1}v_i'-B_{i+1}v_{i+1}'=\delta_i^0.
```

Suppose an exact affine budget

```math
\operatorname{gap}_{\mathrm{raw}}
+
\sum_i\operatorname{basewt}_iv_i
=0,
\qquad
\operatorname{basewt}_i>0,
```

is imposed. Put

```math
\operatorname{wt}_i
:=
\operatorname{basewt}_i\mathcal N_i,
```

```math
\operatorname{gap}^0
:=
\operatorname{gap}_{\mathrm{raw}}
+
\sum_i\operatorname{basewt}_i\bar\mu_i,
\qquad
\operatorname{gap}^+
:=
\operatorname{gap}_{\mathrm{raw}}
+
\sum_i\operatorname{basewt}_i\mu_i^+.
```

Then

```math
\boxed{
\operatorname{gap}^+
=
\operatorname{gap}^0
+
\sum_i\operatorname{wt}_i\epsilon_i,
\qquad
0
=
\operatorname{gap}^0
+
\sum_i\operatorname{wt}_iv_i'
=
\operatorname{gap}^+
+
\sum_i\operatorname{wt}_it_i.}
\tag{IA-R4.7}
```

The positive correction circuit is

```math
A_{i-1}t_i-B_{i+1}t_{i+1}=\delta_i^+.
\tag{IA-R4.8}
```

It satisfies

```math
\boxed{
\delta_i^+=0\ \text{for every }i
\iff
(\mu_i^+)_i
\text{ is the exact positive integral solution}.}
\tag{IA-R4.8a}
```

Every nonzero defect gives the signed demand

```math
\boxed{
\begin{aligned}
\delta_i^+>0
&\Longrightarrow
t_i\ge
\left\lceil\frac{\delta_i^+}{A_{i-1}}\right\rceil,\\
\delta_i^+<0
&\Longrightarrow
t_{i+1}\ge
\left\lceil\frac{-\delta_i^+}{B_{i+1}}\right\rceil.
\end{aligned}}
\tag{IA-R4.9}
```

Assume the defect vector is nonzero. For a proper maximal zero-defect block
$\mathcal I=(i_0,\ldots,i_\ell)$, define its primitive profile by

```math
\pi_{i_j}
:=
\left(
\prod_{h=0}^{j-1}A_{i_h-1}
\right)
\left(
\prod_{h=j}^{\ell-1}B_{i_h+1}
\right).
```

The correction on $\mathcal I$ is either zero or has the unique form

```math
t_i=c_{\mathcal I}\pi_i
\qquad
(i\in\mathcal I)
```

for an integer $c_{\mathcal I}\ge1$. Let $\lambda_{\mathcal I}$ be the
maximum of zero and all applicable boundary demands

```math
\left\lceil
\frac{\delta_i^+}{A_{i-1}\pi_i}
\right\rceil
\quad
(\delta_i^+>0,\ i\in\mathcal I),
```

```math
\left\lceil
\frac{-\delta_i^+}{B_{i+1}\pi_{i+1}}
\right\rceil
\quad
(\delta_i^+<0,\ i+1\in\mathcal I).
```

Put

```math
\operatorname{blockcost}(\mathcal I)
:=
\sum_{i\in\mathcal I}\operatorname{wt}_i\pi_i,
\qquad
\operatorname{lb}_1
:=
\sum_{\mathcal I}
\lambda_{\mathcal I}\operatorname{blockcost}(\mathcal I).
```

Then

```math
\boxed{
\sum_i\operatorname{wt}_it_i\ge\operatorname{lb}_1,
\qquad
\operatorname{gap}^++\operatorname{lb}_1>0
\Longrightarrow
\text{no positive integral solution}.}
\tag{IA-R4.10}
```

If $\operatorname{wt}_i\ge\operatorname{wt}_{\min}>0$ for every $i$, then

```math
\boxed{
\operatorname{gap}^+=0
\quad\text{or}\quad
\operatorname{gap}^+\le-\operatorname{wt}_{\min}.}
\tag{IA-R4.10a}
```

### Two-sided window pins

For an integer $b\ge1$, define

```math
\operatorname{comp}_i^{(b)}
:=
\sum_{j=0}^{b-1}
q_{i+j}
\left(
\prod_{\ell=0}^{j-1}B_{i+\ell}
\right)
\left(
\prod_{\ell=j+1}^{b-1}A_{i+\ell}
\right).
```

Eliminating the $b$ consecutive edges beginning at $i$ gives

```math
\boxed{
\left(
\prod_{j=0}^{b-1}A_{i+j}
\right)v_i
-
\left(
\prod_{j=0}^{b-1}B_{i+j}
\right)v_{i+b}
=\operatorname{comp}_i^{(b)}.}
\tag{IA-R4.11}
```

A forward radius $b_+\ge1$ and backward radius $b_-\ge1$ pin $v_i$ to one
CRT class modulo

```math
\boxed{
\mathcal N_i^{(b_-,b_+)}
:=
\left(
\prod_{j=1}^{b_-}A_{i-j}
\right)
\left(
\prod_{j=0}^{b_+-1}B_{i+j}
\right).}
\tag{IA-R4.12}
```

Refining either radius gives a subclass of the preceding class, so its least
nonnegative and least positive representatives cannot decrease. A symmetric
radius-$b$ window uniquely determines $v_i$ whenever

```math
6^b>Y_i.
```

### All-radius positive-cost hull

The positive-cost principle extends to arbitrary positive integral
coefficients. Consider

```math
A_it_i-B_it_{i+1}=\delta_i,
\qquad
t_i\in\mathbb Z_{\ge0}.
\tag{IA-R4.13}
```

For a directed interval $I=[r,s)$, put

```math
A_I:=\prod_{i=r}^{s-1}A_i,
\qquad
B_I:=\prod_{i=r}^{s-1}B_i,
```

```math
\Theta_I(\boldsymbol\delta)
:=
\sum_{j=r}^{s-1}
\delta_j
\left(
\prod_{h=r}^{j-1}B_h
\right)
\left(
\prod_{h=j+1}^{s-1}A_h
\right).
```

Exact interval elimination gives

```math
\boxed{
A_It_r-B_It_s
=
\Theta_I(\boldsymbol\delta).}
\tag{IA-R4.14}
```

Consequently,

```math
\boxed{
\begin{aligned}
\Theta_I(\boldsymbol\delta)>0
&\Longrightarrow
t_r\ge
\left\lceil
\frac{\Theta_I(\boldsymbol\delta)}{A_I}
\right\rceil,\\
\Theta_I(\boldsymbol\delta)<0
&\Longrightarrow
t_s\ge
\left\lceil
\frac{-\Theta_I(\boldsymbol\delta)}{B_I}
\right\rceil.
\end{aligned}}
\tag{IA-R4.15}
```

For $b\ge1$, let $\ell_i^{[b]}$ be the maximum of zero and every bound in
(IA-R4.15) forced at endpoint $i$ by an interval of length at most $b$. If

```math
\operatorname{gap}_0
+
\sum_i\operatorname{wt}_it_i
=0,
\qquad
\operatorname{wt}_i>0,
```

then

```math
\boxed{
\operatorname{gap}_0
+
\sum_i\operatorname{wt}_i\ell_i^{[b]}
>0
\Longrightarrow
\text{no nonnegative integral solution}.}
\tag{IA-R4.16}
```

For $b=1$, (IA-R4.15) recovers (IA-R4.9). For $b=2$,

```math
\boxed{
\Theta_{[i,i+2)}(\boldsymbol\delta)
=
A_{i+1}\delta_i+B_i\delta_{i+1}.}
\tag{IA-R4.17}
```

### Proof

The two equations adjacent to $v_i$ give the displayed coprime ternary and
dyadic congruences. CRT gives (IA-R4.2). Substitution into (IA-R4.1), followed
by division by $A_iB_i$, gives (IA-R4.3); the two pin congruences prove
integrality. The new dyadic coefficients and the new ternary coefficients are
cyclic reindexings of the old ones, so both coefficient products and the
nonzero determinant are preserved. Every $\mathcal N_i\ge6$, so the largest
cap decreases by at least a factor of six per level. This proves (IA-R4.4).
Substitution at every level gives the displayed recurrences for
$\operatorname{gap}^{(a+1)}$ and
$\operatorname{basewt}_i^{(a+1)}$; nonnegative representatives make the gap
sequence monotone, and an accepted terminal zero vector gives
$\operatorname{gap}^{(R)}=0$.

If $\bar\mu_i>0$, positivity permits exactly the nonnegative digits
$v_i'\ge0$. If $\bar\mu_i=0$, positivity forces
$v_i=\mathcal N_i(1+t_i)$, so $v_i'=1+t_i$. This proves (IA-R4.5).
Substitution of
$\mu_i^+=\bar\mu_i+\epsilon_iA_{i-1}B_i$ into the defect numerator proves
(IA-R4.6). Substitution of $v_i'=t_i+\epsilon_i$ proves the displayed
correction-circuit conjugacy, and the same affine substitution in the exact
budget proves (IA-R4.7).

The definition of $\delta_i^+$ proves (IA-R4.8a) in one direction. In the
other, a homogeneous correction satisfies

```math
\left(\prod_iA_i-\prod_iB_i\right)t_j=0
```

after one turn around the circuit, and hence vanishes. Rearranging
(IA-R4.8) and discarding the remaining nonnegative term proves (IA-R4.9).
On a zero-defect edge,
$A_{i-1}t_i=B_{i+1}t_{i+1}$. Coprimality propagates the displayed primitive
profile through every proper maximal zero block, and its entries have gcd
one. The boundary demands therefore force
$c_{\mathcal I}\ge\lambda_{\mathcal I}$. Summing the resulting positive
costs and applying (IA-R4.7) proves (IA-R4.10). If some correction digit is
positive, its budget cost is at least $\operatorname{wt}_{\min}$; otherwise
every digit vanishes. This proves (IA-R4.10a).

Repeated substitution eliminates the interior coordinates and proves
(IA-R4.11). Reduction modulo the coprime endpoint products gives the forward
and backward congruences and hence (IA-R4.12). A refined window gives a
subclass of the preceding CRT class. The symmetric modulus is at least
$2^b3^b=6^b$, so a modulus larger than the coordinate cap contains at most
one allowed value.

The same elimination applied to (IA-R4.13) proves (IA-R4.14).
Nonnegativity gives (IA-R4.15). Every solution satisfies all endpoint lower
bounds simultaneously, hence $t_i\ge\ell_i^{[b]}$. Multiplication by the
positive weights and comparison with the exact budget proves (IA-R4.16).
Direct substitution at length two proves (IA-R4.17). $\square$

## Canonical Contracted-Span Specialization

The following specialization preserves the named CBR-R16.1--CBR-R17.6
corollaries in the canonical pin-lift notation. Retain the displayed CBR-R2
row and legality hypotheses under which CBR-R9 constructs the contracted
system. Assume that $Q$ has a coefficientwise-positive rational repayment;
where integrality or a positive lift is asserted below, assume that repayment
is positive integral. The latter follows from the source least-period
admissibility hypotheses in the low-height domain where CBR-R7 is invoked.
Let

```math
A_i:=2^{n_i^{\mathrm{sp}}},
\qquad
B_i:=3^{\ell_{i+1}},
\qquad
q_i:=q_{t_{i+1}^\star},
```

so that

```math
A_iy_i-B_iy_{i+1}=q_i.
```

Define

```math
\mathcal N_i^{\mathrm{pin}}
:=
A_{i-1}B_i
=
2^{n_{i-1}^{\mathrm{sp}}}3^{\ell_{i+1}},
```

and let $\mu_i^{\mathrm{pin}}$ be the least positive representative of the
adjacent CRT class. IA-R4.5 gives the exact pin lift

```math
\boxed{
y_i
=
\mu_i^{\mathrm{pin}}
+
\mathcal N_i^{\mathrm{pin}}\tau_i^{\mathrm{pin}},
\qquad
\tau_i^{\mathrm{pin}}\in\mathbb Z_{\ge0}.}
```

The canonical pin defect is

```math
\delta_i^{\mathrm{pin}}
:=
\frac{
q_{t_{i+1}^\star}
-2^{n_i^{\mathrm{sp}}}\mu_i^{\mathrm{pin}}
+3^{\ell_{i+1}}\mu_{i+1}^{\mathrm{pin}}
}{
2^{n_i^{\mathrm{sp}}}3^{\ell_{i+1}}
},
```

and IA-R4.8 becomes

```math
\boxed{
2^{n_{i-1}^{\mathrm{sp}}}\tau_i^{\mathrm{pin}}
-3^{\ell_{i+2}}\tau_{i+1}^{\mathrm{pin}}
=
\delta_i^{\mathrm{pin}}.}
```

The shifted ternary exponent is $\ell_{i+2}$: the defining defect on edge
$i$ uses $B_i=3^{\ell_{i+1}}$, while the correction coefficient is
$B_{i+1}=3^{\ell_{i+2}}$.

For a legal bridge $L$, the exact span identity is

```math
\sum_i
\operatorname{cost}_i^{\mathrm{sp}}y_i
=
\operatorname{budget}(L),
```

where

```math
\operatorname{cost}_i^{\mathrm{sp}}
:=
2^{r_i^\star/u}
3^{\ell_i}
\left(
\Lambda_{n,u}^{\ell_i/u}-1
\right),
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

Thus the one-unit lift cost and pin-base budget gap are

```math
\operatorname{cost}_i^{\mathrm{lift}}
:=
\mathcal N_i^{\mathrm{pin}}
\operatorname{cost}_i^{\mathrm{sp}},
```

```math
\operatorname{gap}_0^{\mathrm{pin}}(L)
:=
\sum_i
\operatorname{cost}_i^{\mathrm{sp}}
\mu_i^{\mathrm{pin}}
-
\operatorname{budget}(L),
```

and the exact budget is

```math
\boxed{
\operatorname{gap}_0^{\mathrm{pin}}(L)
+
\sum_i
\operatorname{cost}_i^{\mathrm{lift}}
\tau_i^{\mathrm{pin}}
=0.}
```

This is CBR-R16.1--CBR-R16.3 in canonical notation, and it gives the
pin-perfect equivalence CBR-R17.4:

```math
\boxed{
\delta_i^{\mathrm{pin}}=0\ \text{for every }i
\iff
(\mu_i^{\mathrm{pin}})_i
\text{ is the exact positive integral contracted solution}.}
```

The same exact budget gives

```math
\operatorname{gap}_0^{\mathrm{pin}}(L)>0
\Longrightarrow
\text{no positive integral repayment},
```

whereas

```math
\operatorname{gap}_0^{\mathrm{pin}}(L)=0
\Longrightarrow
\tau_i^{\mathrm{pin}}=0
\quad\text{for every }i.
```

In the pin-perfect case the gap is zero, and the nonzero circuit determinant
also makes the homogeneous correction unique.

Since

```math
\mathcal N_i^{\mathrm{pin}}\ge6,
\qquad
\operatorname{cost}_i^{\mathrm{sp}}
\ge
3\left(\Lambda_{n,u}^{1/u}-1\right),
```

every one-unit lift costs at least
$18(\Lambda_{n,u}^{1/u}-1)$. Hence CBR-R16.4 becomes

```math
\boxed{
\operatorname{gap}_0^{\mathrm{pin}}(L)=0
\quad\text{or}\quad
\operatorname{gap}_0^{\mathrm{pin}}(L)
\le
-18\left(\Lambda_{n,u}^{1/u}-1\right).}
```

Thus no positive integral contracted solution has pin-base budget gap in

```math
\left(
-18\left(\Lambda_{n,u}^{1/u}-1\right),
0
\right).
```

The signed demands CBR-R17.1 are

```math
\boxed{
\begin{aligned}
\delta_i^{\mathrm{pin}}>0
&\Longrightarrow
\tau_i^{\mathrm{pin}}
\ge
\left\lceil
\frac{\delta_i^{\mathrm{pin}}}
{2^{n_{i-1}^{\mathrm{sp}}}}
\right\rceil,\\
\delta_i^{\mathrm{pin}}<0
&\Longrightarrow
\tau_{i+1}^{\mathrm{pin}}
\ge
\left\lceil
\frac{-\delta_i^{\mathrm{pin}}}
{3^{\ell_{i+2}}}
\right\rceil.
\end{aligned}}
```

On each proper maximal zero-defect block $B$, IA-R4.10 gives the primitive
block profile $(\pi_i)_{i\in B}$ and a certified lower cost. Define the
theorem-local block cost by

```math
\operatorname{blockcost}^{\mathrm{pin}}(B)
:=
\sum_{i\in B}
\operatorname{cost}_i^{\mathrm{lift}}\pi_i.
```

With the canonical source definition

```math
\underline{\operatorname{cost}}_1^{\mathrm{pin}}(L)
:=
\sum_B
\lambda_B
\operatorname{blockcost}^{\mathrm{pin}}(B),
```

CBR-R17.2--CBR-R17.3 become

```math
\boxed{
\sum_i
\operatorname{cost}_i^{\mathrm{lift}}
\tau_i^{\mathrm{pin}}
\ge
\underline{\operatorname{cost}}_1^{\mathrm{pin}}(L),
}
```

```math
\boxed{
\operatorname{gap}_0^{\mathrm{pin}}(L)
+
\underline{\operatorname{cost}}_1^{\mathrm{pin}}(L)
>0
\Longrightarrow
\text{no positive integral repayment}.}
```

For backward and forward radii $b_-,b_+\ge1$, the refined canonical modulus
is

```math
\boxed{
\mathcal N_i^{(b_-,b_+)}
=
\left(
\prod_{k=1}^{b_-}
2^{n_{i-k}^{\mathrm{sp}}}
\right)
\left(
\prod_{k=0}^{b_+-1}
3^{\ell_{i+k+1}}
\right).}
```

This is the CRT refinement in CBR-R17.5. The CBR span budget also gives

```math
y_i
\le
\frac{
2^{\operatorname{ht}(L)}
}{
3\left(\Lambda_{n,u}^{1/u}-1\right)
}.
```

Therefore CBR-R17.6 reads

```math
\boxed{
6^b
>
\frac{
2^{\operatorname{ht}(L)}
}{
3\left(\Lambda_{n,u}^{1/u}-1\right)
}
\Longrightarrow
y_i
\text{ is uniquely determined by its symmetric radius-}b
\text{ window}.}
```

The least positive representative of the refined class cannot decrease when
either $b_-$ or $b_+$ increases. One explicit valid symmetric radius is

```math
1+
\left\lfloor
\log_6
\left(
\frac{
2^{\operatorname{ht}(L)}
}{
3\left(\Lambda_{n,u}^{1/u}-1\right)
}
\right)
\right\rfloor.
```

These quantitative statements use the CBR-R13.5 span identity and its
positive coefficient bounds; they are not consequences of the abstract
circuit theorem without that imported geometric budget.

## Family Boundary

IA-R4 gives an exact finite algorithm for bounded nonnegative circuit
solvability, the affine conversion to positive digits, signed defect and
zero-block lower costs, two-sided CRT determination, and the all-radius
positive-cost hull. In the contracted-span specialization, it recovers the
named CBR pin-lift, budget-gap, first-lift, and bounded-window statements with
their canonical symbols.

Finite descent is an algorithmic equivalence, not a no-acceptance theorem.
This family proves neither universal pin-perfectness, a row-uniform
determining radius, positive repayment for an arbitrary legal bridge, nor
nonexistence of nontrivial positive integer cycles.

## Source Map

- RT-R7 supplies adjacent CRT descent, cap contraction, determinant
  preservation, termination, and the iterated exact-budget chain.
- RT-R7.7--RT-R7.9 supply positive normalization, affine digit conjugacy,
  signed zero-block costs, exact budget quantization, and two-sided window
  refinement.
- RT-R10 supplies the arbitrary-positive-coefficient interval-transfer hull.
- CBR-R16.1--CBR-R17.6 are the named contracted-span specializations; their
  quantitative costs and amplitude bounds additionally import CBR-R13.5
  under its source hypotheses.
