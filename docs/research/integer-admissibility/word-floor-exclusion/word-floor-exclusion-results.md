# Word-Floor Exclusion — Results

Date: 2026-07-16  
Status: active standalone results file

This file records theorem-oriented word-floor results for the parallel
Archimedean exclusion program. Empirical findings are kept separately in
[`word-floor-exclusion-emp-results.md`](./word-floor-exclusion-emp-results.md).
The active development ledger is
[`word-floor-exclusion-work.md`](./word-floor-exclusion-work.md).  R35–R36 are
imported from the
[`constrained-$\rho$ results`](../constrained-rho-families/constrained-rho-families-results.md).

Fix a row $(n,u)$ with

```math
z=n-u,
\qquad
D=2^n-3^u>0,
\qquad
\Lambda_{n,u}=\frac{2^n}{3^u}.
```

For a word $w$, put

```math
m(w)=\frac{\rho_{\min}(w)}D.
```

In the AB strip $0<z\le u$, let $m_A$ be the mechanical AB necklace floor.

## Deterministic results

### W1 — Exact dyadic bridge-mass ceiling

**Status: Proved from R35–R36.**  Let
$L=(L_0,\ldots,L_u)$ be any legal canonical bridge in the AB strip, with
$L_u=L_0=0$, and define

```math
Q_2(L)=\sum_{p=0}^{u-1}2^{-L_p},
\qquad
S_u(\Lambda)=\sum_{t=0}^{u-1}\Lambda^{t/u}.
```

Then, with $\pi_i(p)$ the R36 Green-column probability weights,

```math
\boxed{
\frac{m(L)}{m_A}
\le
\sum_{p=0}^{u-1}2^{-L_p}\pi_0(p)
<
\frac{4\Lambda_{n,u}}{S_u(\Lambda_{n,u})}Q_2(L).
}
```

In particular, since $S_u(\Lambda)\ge u$ and $n\le2u$ in the AB strip,

```math
\boxed{
\frac{m(L)}{m_A}
<\frac{4\Lambda_{n,u}}uQ_2(L)
\le\frac{8\Lambda_{n,u}}nQ_2(L).
}
```

**Proof.**  In R35 notation, $\mathcal G_a\alpha=\mathbf1$ and
$\mathcal G_a y=(2^{-L_p})_p$.  R36 defines

```math
\pi_i(p)
=\frac{(\mathcal G_a^{-1}e_p)_i}{\alpha_i}.
```

Linearity therefore gives the exact identity

```math
\frac{y_i}{\alpha_i}
=\sum_{p=0}^{u-1}2^{-L_p}\pi_i(p).
```

At the canonical mechanical trough, $L_0=0$, so the inverse gauge gives
$x_0(L)=y_0$, while $\alpha_0=m_A$.  The cyclic floor is no greater than
this particular coordinate, hence

```math
\frac{m(L)}{m_A}
\le\frac{x_0(L)}{\alpha_0}
=\sum_p2^{-L_p}\pi_0(p).
```

Apply R36's strict column bound
$\pi_0(p)<4\Lambda_{n,u}/S_u(\Lambda_{n,u})$ and sum.  Finally,
$\Lambda>1$ makes every term of $S_u(\Lambda)$ at least $1$, with at least
one strict inequality when $u>1$; the AB-strip relation $z\le u$ gives
$n=u+z\le2u$. $\square$

For a class with $Q_2(L)\le K$, the exact sufficient basin predicate is

```math
\frac{4\Lambda_{n,u}}{S_u(\Lambda_{n,u})}m_AK<X_{\mathrm{IA}}.
```

This is a deterministic $C/n$ relative-floor ceiling whenever $K$ and
$\Lambda_{n,u}$ are bounded.  It is not by itself an asymptotic basin theorem:
the product with $m_A$ must still satisfy the displayed predicate.

### W2 — Low-height mass identity

**Status: Proved.**  For $h\ge1$, put

```math
N_h(L)=|\{p:0\le p<u,\ L_p<h\}|.
```

Then

```math
\boxed{
Q_2(L)=\sum_{h\ge1}2^{-h}N_h(L).
}
```

Consequently any deterministic profile $N_h(L)\le B_h$ gives
$Q_2(L)\le\sum_{h\ge1}2^{-h}B_h$ and may be inserted directly into W1.

**Proof.**  For every nonnegative integer $\ell$,
$2^{-\ell}=\sum_{h>\ell}2^{-h}$.  Sum this identity over the bridge phases
and exchange the finite phase sum with the nonnegative geometric series.
$\square$

### W3 — Exact two-block necklace floor

**Status: Proved.**  Let $a,b,c,d$ be positive integers and consider the
two-one-run necklace

```math
w=[1^a0^b1^c0^d],
\qquad
u=a+c,
\qquad
z=b+d,
```

in a positive-denominator row.  Define

```math
R(a,b,c)
=3^u-2^a3^c+2^{a+b}(3^c-2^c).
```

Then

```math
\boxed{
\rho_{\min}(w)
=\min\{R(a,b,c),R(c,d,a)\},
\qquad
m(w)=\frac{\min\{R(a,b,c),R(c,d,a)\}}D.
}
```

Thus the family has the exact basin predicate

```math
\min\{R(a,b,c),R(c,d,a)\}<DX_{\mathrm{IA}}.
```

**Proof.**  Every cyclic coordinate is positive.  Along a one-bit it changes
by $T_1(x)-x=(x+1)/2>0$, while along a zero-bit it changes by
$T_0(x)-x=-x/2<0$.  Hence the only cyclic minima are the two `01` boundaries,
rooting the word respectively as $1^a0^b1^c0^d$ and
$1^c0^d1^a0^b$.

At the first root, the one-positions are
$0,\ldots,a-1$ and $a+b,\ldots,a+b+c-1$.  The rooted numerator is therefore

```math
\begin{aligned}
\rho(1^a0^b1^c0^d)
&=\sum_{j=0}^{a-1}2^j3^{u-1-j}
  +\sum_{t=0}^{c-1}2^{a+b+t}3^{c-1-t}\\
&=3^u-2^a3^c+2^{a+b}(3^c-2^c)\\
&=R(a,b,c).
\end{aligned}
```

The other boundary gives $R(c,d,a)$ by the same calculation. $\square$

### W4 — Uniform two-block floor ceiling

**Status: Proved from W3 and the mechanical weight bound.**  Every two-block
necklace in W3 satisfies

```math
\boxed{
\rho_{\min}(w)
\le3^u(1+\sqrt{\Lambda_{n,u}}).
}
```

Consequently

```math
\boxed{
m(w)
\le\frac{1+\sqrt{\Lambda_{n,u}}}{\Lambda_{n,u}-1},
\qquad
\frac{m(w)}{m_A}
<\frac{6(1+\sqrt{\Lambda_{n,u}})}{S_u(\Lambda_{n,u})}
<\frac{12(1+\sqrt{\Lambda_{n,u}})}n.
}
```

Thus the entire two-block family is discharged by the finite basin whenever

```math
\frac{1+\sqrt{\Lambda_{n,u}}}{\Lambda_{n,u}-1}<X_{\mathrm{IA}}.
```

**Proof.**  Put $r=2/3$ and normalize W3's two boundary numerators:

```math
\frac{R(a,b,c)}{3^u}
=1-r^a+2^br^a(1-r^c),
```

with the rotated expression obtained by interchanging $(a,b)$ and $(c,d)$.
Set

```math
X=2^br^a,
\qquad
Y=2^dr^c.
```

Their product is

```math
XY=2^{b+d}r^{a+c}
=\frac{2^{u+z}}{3^u}
=\Lambda_{n,u}.
```

At least one of $X,Y$ is no greater than $\sqrt{\Lambda_{n,u}}$.  Select its
boundary expression and discard the two negative terms to obtain
$\rho_{\min}(w)/3^u\le1+\sqrt{\Lambda_{n,u}}$.

Since $D=3^u(\Lambda_{n,u}-1)$, division by $D$ gives the absolute ceiling.
The balanced mechanical-weight estimate used in R36 gives

```math
M_{u,z}=Dm_A
>\frac12\,3^{u-1}S_u(\Lambda_{n,u}).
```

Dividing the numerator ceiling by this lower bound gives the first relative
ceiling.  Finally $S_u(\Lambda)>u\ge n/2$ in the AB strip. $\square$

For bounded $\Lambda_{n,u}$, W4 is the desired deterministic $C/n$ theorem
for a complete rotation-invariant family.  Its absolute form also makes the
remaining obstruction explicit: rows with exceptionally small
$\Lambda_{n,u}-1$ may still escape a fixed basin.

### W5 — Cyclic block-count ceiling

**Status: Proved.**  Let $w$ have $k\ge1$ cyclic one-runs, and write it from
any `01` boundary as

```math
w=[1^{a_0}0^{b_0}\cdots1^{a_{k-1}}0^{b_{k-1}}],
```

where all $a_i,b_i$ are positive, $\sum_i a_i=u$, and $\sum_i b_i=z$.
Then

```math
\boxed{
\rho_{\min}(w)\le3^uS_k(\Lambda_{n,u}),
\qquad
S_k(\Lambda)=\sum_{j=0}^{k-1}\Lambda^{j/k}.
}
```

In the AB strip this implies

```math
\boxed{
m(w)\le\frac{S_k(\Lambda_{n,u})}{\Lambda_{n,u}-1},
\qquad
\frac{m(w)}{m_A}
<\frac{6S_k(\Lambda_{n,u})}{S_u(\Lambda_{n,u})}.
}
```

Thus every necklace with exactly $k$ one-runs is discharged whenever

```math
\frac{S_k(\Lambda_{n,u})}{\Lambda_{n,u}-1}<X_{\mathrm{IA}}.
```

**Proof.**  Put $r=2/3$ and associate to each run pair the positive
multiplier

```math
X_i=2^{b_i}r^{a_i}.
```

The row totals give $\prod_iX_i=2^zr^u=\Lambda_{n,u}$.  At boundary $i$,
geometric summation within each one-run gives the exact normalized rooted
numerator

```math
\frac{\rho_i(w)}{3^u}
=\sum_{j=0}^{k-1}
\left(\prod_{t=0}^{j-1}X_{i+t}\right)
\left(1-r^{a_{i+j}}\right),
```

where indices are cyclic and the empty product is $1$.

It remains to select a boundary.  Put
$q_i=\log X_i-k^{-1}\log\Lambda_{n,u}$, so $\sum_iq_i=0$.
Choose $i$ immediately after a maximum of the cyclic cumulative sums of the
$q_i$.  Every cyclic prefix from $i$ then has nonpositive sum.  Therefore,
for $0\le j<k$,

```math
\prod_{t=0}^{j-1}X_{i+t}\le\Lambda_{n,u}^{j/k}.
```

Since $0<1-r^{a_{i+j}}<1$, the selected boundary has
$\rho_i(w)<3^uS_k(\Lambda_{n,u})$; the displayed weak bound follows.  Divide
first by $D=3^u(\Lambda_{n,u}-1)$ and then by the mechanical lower bound
$M_{u,z}>\tfrac12 3^{u-1}S_u(\Lambda_{n,u})$ to obtain the two consequences.
$\square$

For every family with bounded $\Lambda_{n,u}$ and $k=o(u)$,
$S_k(\Lambda_{n,u})/S_u(\Lambda_{n,u})=O(k/u)=o(1)$.  Fixed block count is
the simplest case.  W4 is exactly the $k=2$ specialization; $k=1$ recovers
the clumped scale up to the discarded factor $1-(2/3)^u$.

### W6 — Few-low-contact bridge ceiling

**Status: Proved from W1–W2.**  Fix integers $H\ge1$ and $1\le B\le u$.  Every
legal canonical bridge satisfying

```math
N_H(L)=|\{p:L_p<H\}|\le B
```

obeys

```math
\boxed{
Q_2(L)\le B+(u-B)2^{-H},
}
```

and therefore

```math
\boxed{
\frac{m(L)}{m_A}
<\frac{4\Lambda_{n,u}}{S_u(\Lambda_{n,u})}
\left(B+(u-B)2^{-H}\right).
}
```

In particular, if $H=\lceil\log_2u\rceil+s$ for an integer $s\ge0$, then

```math
\boxed{
Q_2(L)\le B+2^{-s},
\qquad
\frac{m(L)}{m_A}
<\frac{8\Lambda_{n,u}}n(B+2^{-s}).
}
```

The corresponding exact sufficient basin predicate is

```math
\frac{4\Lambda_{n,u}}{S_u(\Lambda_{n,u})}
m_A\left(B+(u-B)2^{-H}\right)<X_{\mathrm{IA}}.
```

**Proof.**  At most $B$ phases have height below $H$, and each contributes at
most $1$ to $Q_2$.  Every other phase contributes at most $2^{-H}$.  This
proves the first bound; W1 gives the floor ceiling.  If
$H=\lceil\log_2u\rceil+s$, then $u2^{-H}\le2^{-s}$, and W1's
$S_u(\Lambda)\ge u\ge n/2$ consequence gives the final display. $\square$

Equivalently, failure of the displayed floor ceiling forces more than $B$
bridge contacts below height $H$.  This is a deterministic first localization
of the high-floor tail: a survivor cannot have both a logarithmically high
bridge interior and only boundedly many low contacts.

### W7 — Exact clumped endpoint

**Status: Imported proved.**  The clumped necklace has

```math
\rho_{\min}(1^u0^z)=3^u-2^u,
\qquad
m(1^u0^z)=\frac{3^u-2^u}{D}.
```

This is the imported rooted fixed-row minimum together with its cyclic
endpoint statement.  Writing $\epsilon=n-u\log_2 3>0$ gives the stable
evaluation formula

```math
\log_2m(1^u0^z)
=-\epsilon+\log_2\!\left(1-(2/3)^u\right)
-\log_2\!\left(1-2^{-\epsilon}\right).
```

The first identity is the imported rooted fixed-row minimum together with its
cyclic endpoint statement. The logarithmic formula follows by factoring
$3^u$ from the numerator and $2^n$ from the denominator. The associated
finite-catalog basin evaluation is E3 in the empirical-results file.

## Source map

- Active ledger:
  [`word-floor-exclusion-work.md`](./word-floor-exclusion-work.md)
- Empirical results:
  [`word-floor-exclusion-emp-results.md`](./word-floor-exclusion-emp-results.md)
- Imported Green results:
  [`constrained-rho-families-results.md`](../constrained-rho-families/constrained-rho-families-results.md)
