# IA-R7 — Direct Row-Floor Bounds

Date: 2026-07-26

Status: comparison-audited canonical-family draft; source files and monolithic canonical file remain unchanged

This file follows [`results-file-standard.md`](../../../results-file-standard.md), including its stable-label, status, scope, derivation, and reusable-named-subresult rules. It is the contained canonical draft for the `IA-R7` family and uses [`ia-canonical-symbol-glossary.md`](../../reference/ia-canonical-symbol-glossary.md).

## Definitions And Scope

Fix a row

```math
(n,u),
\qquad
n\ge2,
\qquad
1\le u<n,
\qquad
D=2^n-3^u>0.
```

For a rooted binary word $w$ of length $n$ and one-count $u$, let
$\rho_j(w)$ be the translation numerator at cyclic root $j$ and put

```math
X_j(w):=\frac{\rho_j(w)}D.
```

The fixed-row floor is

```math
m_{\mathrm{mech}}(n,u)
:=
\max_{\substack{w\in\{0,1\}^n\\ \sum_jw_j=u}}
\min_{0\le j<n}X_j(w).
```

On the AB strip used below, the AB minimax theorem proves that this maximum
is attained by the cyclic mechanical word, which justifies the canonical
subscript. Define the top positive one-count at length $n$ by

```math
u_{\mathrm{top}}(n)
:=
\max\{u:2^n-3^u>0\}
=
\left\lfloor\frac n{\lambda_3}\right\rfloor,
\qquad
\lambda_3:=\log_2 3.
```

The certificate-local integers are

```math
n_{\mathrm{cert}}
:=
114{,}208{,}327{,}603,
\qquad
u_{\mathrm{cert}}
:=
72{,}057{,}431{,}990,
```

and the relevant upper continued-fraction approximants are

```math
\frac{p_{\mathrm{cert}}}{q_{\mathrm{cert}}}
:=
\frac{10{,}439{,}860{,}591}{6{,}586{,}818{,}670},
```

```math
\frac{p_{\mathrm{next}}}{q_{\mathrm{next}}}
:=
\frac{114{,}208{,}327{,}604}{72{,}057{,}431{,}991}.
```

These four decorated letters are family-local certificate data, not new
global canonical symbols.

## IA-R7.0 — Strict One-Count Monotonicity

**Status: Proved for every fixed length and pair of positive-denominator
rows in the displayed domain.**

Fix $n\ge2$. If

```math
1\le u'<u\le u_{\mathrm{top}}(n),
```

then

```math
\boxed{
m_{\mathrm{mech}}(n,u')
<
m_{\mathrm{mech}}(n,u).}
```

Consequently every positive-denominator row at length $n$ is bounded by the
top positive row:

```math
m_{\mathrm{mech}}(n,u)
\le
m_{\mathrm{mech}}
\left(
n,u_{\mathrm{top}}(n)
\right).
```

### Proof

It is enough to compare adjacent one-counts. Let $w$ be any word on row
$(n,u-1)$, and change one zero-bit to a one-bit. At every cyclic root, every
old positive term in the affine numerator remains unchanged or gains a
factor of $3$, and the new one-bit contributes a positive term. Hence every
rooted translation numerator strictly increases.

At the same time,

```math
0<D(n,u)<D(n,u-1).
```

Thus every cyclic coordinate of the modified word is strictly larger than
the corresponding coordinate of $w$. Apply this construction to a
row-$(n,u-1)$ maximizer, take the cyclic minimum, and then maximize over the
row $(n,u)$. Iteration proves the result. $\square$

## IA-R7.1 — Direct Mechanical-Floor Envelope

**Status: Proved on every positive-denominator AB-strip row.**

If

```math
D>0,
\qquad
\frac32<\frac nu<2,
```

then

```math
\boxed{
m_{\mathrm{mech}}(n,u)
\le
\frac1{3\left(2^{n/u}/3-1\right)}
=
\frac1{3\left(2^{\bar\varepsilon_{n,u}}-1\right)},}
```

where

```math
\bar\varepsilon_{n,u}
=
\frac nu-\lambda_3.
```

### Proof

Root the lower mechanical representative at the one-bit positions

```math
p_t
:=
\left\lfloor\frac{tn}{u}\right\rfloor,
\qquad
0\le t<u.
```

Set $r:=2^{n/u}/3>1$. Since $p_t\le tn/u$,

```math
\rho_0
=
\sum_{t=0}^{u-1}
2^{p_t}3^{u-1-t}
\le
3^{u-1}
\sum_{t=0}^{u-1}r^t.
```

The identities

```math
r^u-1
=
\frac{2^n-3^u}{3^u}
=
\frac D{3^u}
```

and

```math
\sum_{t=0}^{u-1}r^t
=
\frac{r^u-1}{r-1}
```

give

```math
\rho_0
\le
\frac D{3(r-1)}.
```

The AB minimax theorem identifies
$m_{\mathrm{mech}}(n,u)$ with the mechanical cyclic floor, which is no
greater than this rooted coordinate $\rho_0/D$. Finally,
$2^{n/u}/3=2^{\bar\varepsilon_{n,u}}$. $\square$

## IA-R7.2 — Exact Continued-Fraction Certificate

**Status: Computer-assisted proved by exact rational arithmetic for the
declared 40-term certificate.**

For $a\in\{2,3\}$, set

```math
y_a:=\frac{a-1}{a+1}.
```

The 40-term rational atanh enclosure

```math
2\sum_{k=0}^{39}
\frac{y_a^{2k+1}}{2k+1}
<
\log a
<
2\sum_{k=0}^{39}
\frac{y_a^{2k+1}}{2k+1}
+
\frac{2y_a^{81}}{81(1-y_a^2)}
```

induces exact rational bounds

```math
\underline{\lambda}_3
<
\lambda_3
<
\overline{\lambda}_3
```

and an exact rational lower bound

```math
0<\underline{\log2}<\log2.
```

They certify

```math
\boxed{
u_{\mathrm{top}}(n_{\mathrm{cert}})
=
u_{\mathrm{cert}}}
```

and the continued-fraction prefix

```math
[1;1,1,2,2,3,1,5,2,23,2,2,1,1,55,1,4,3,1,1,15,1,9,2,5].
```

Among all upper rationals $p/q>\lambda_3$ with
$q\le u_{\mathrm{cert}}$, the least positive gap
$p/q-\lambda_3$ is attained by
$p_{\mathrm{cert}}/q_{\mathrm{cert}}$. The next upper
semiconvergent is
$p_{\mathrm{next}}/q_{\mathrm{next}}$, with

```math
q_{\mathrm{next}}
=
u_{\mathrm{cert}}+1.
```

The exact threshold comparison is

```math
\boxed{
3\cdot2^{71}\,
\underline{\log2}
\left(
\frac{p_{\mathrm{cert}}}{q_{\mathrm{cert}}}
-
\overline{\lambda}_3
\right)
>1.}
```

### Certificate derivation and reproducibility

The displayed atanh remainder is a positive geometric tail bound. Dividing
the rational enclosures for $\log3$ by those for $\log2$ gives
$[\underline{\lambda}_3,\overline{\lambda}_3]$. Exact interval
continued-fraction arithmetic gives the common prefix and exact convergent
and semiconvergent data. Both interval endpoints give the same value of
$\lfloor n_{\mathrm{cert}}/\lambda_3\rfloor$, and direct rational comparison
proves the boxed threshold inequality.

The exact implementation is
[`collatz/cycle_bounds.py`](../../../../../collatz/cycle_bounds.py), and its
focused certificate checks are
[`tests/test_cycle_bounds.py`](../../../../../tests/test_cycle_bounds.py).
They use integer and `Fraction` arithmetic only; no floating-point comparison
is part of the proof.

## IA-R7.3 — Exact Finite Top-Row Floor Theorem

**Status: Computer-assisted proved for every integer
$2\le n\le n_{\mathrm{cert}}$.**

For every

```math
2\le n\le n_{\mathrm{cert}},
```

one has

```math
\boxed{
m_{\mathrm{mech}}
\left(
n,u_{\mathrm{top}}(n)
\right)
<2^{71}.}
```

Together with IA-R7.0, every positive-denominator row in the same length
range satisfies

```math
\boxed{
m_{\mathrm{mech}}(n,u)
<2^{71}.}
```

### Proof

The three initial top rows are exact:

```math
m_{\mathrm{mech}}(2,1)=1,
\qquad
m_{\mathrm{mech}}(3,1)=\frac15,
\qquad
m_{\mathrm{mech}}(4,2)=1.
```

For $n\ge5$, elementary slope estimates give

```math
n-u_{\mathrm{top}}(n)
\le
u_{\mathrm{top}}(n)
<
2\left(n-u_{\mathrm{top}}(n)\right),
```

with strict left inequality. Thus the top row lies in the IA-R7.1 AB strip.

If $n\le n_{\mathrm{cert}}$, then
$u_{\mathrm{top}}(n)\le u_{\mathrm{cert}}$. The one-sided
best-approximation theorem and IA-R7.2 imply

```math
\bar\varepsilon_{n,u_{\mathrm{top}}(n)}
\ge
\frac{p_{\mathrm{cert}}}{q_{\mathrm{cert}}}
-
\lambda_3
>
\frac{p_{\mathrm{cert}}}{q_{\mathrm{cert}}}
-
\overline{\lambda}_3.
```

For $x>0$, $e^x-1\ge x$. Hence

```math
2^{\bar\varepsilon_{n,u_{\mathrm{top}}(n)}}-1
\ge
\bar\varepsilon_{n,u_{\mathrm{top}}(n)}\log2
>
\underline{\log2}
\left(
\frac{p_{\mathrm{cert}}}{q_{\mathrm{cert}}}
-
\overline{\lambda}_3
\right).
```

The exact threshold comparison in IA-R7.2 and the envelope in IA-R7.1 now
give the strict $2^{71}$ bound. IA-R7.0 transfers it from the top row to
every lower positive row. $\square$

## IA-R7.4 — Exact Endpoint Of The Present Certificate

**Status: Computer-assisted proved by exact rational arithmetic for the
declared direct-envelope certificate.**

The first upper semiconvergent after the denominator range used in IA-R7.2
has

```math
p_{\mathrm{next}}
=
n_{\mathrm{cert}}+1,
\qquad
q_{\mathrm{next}}
=
u_{\mathrm{cert}}+1.
```

The same exact logarithm enclosure gives

```math
u_{\mathrm{top}}(p_{\mathrm{next}})
=
q_{\mathrm{next}}.
```

At that next top row, the exact sufficient margin satisfies

```math
\boxed{
0
<
3\cdot2^{71}\,
\underline{\log2}
\left(
\frac{p_{\mathrm{next}}}{q_{\mathrm{next}}}
-
\overline{\lambda}_3
\right)
<1.}
```

Its decimal value is approximately $0.542$. Therefore
$n_{\mathrm{cert}}$ is the exact last length reached by this particular
one-sided continued-fraction certificate combined with the IA-R7.1 envelope
at the numerical threshold $2^{71}$.

### Scope boundary

The strict inequality above proves failure of a sufficient certificate, not
failure of the desired row-floor inequality. In particular, it does not
prove

```math
m_{\mathrm{mech}}
\left(
n_{\mathrm{cert}}+1,
u_{\mathrm{top}}(n_{\mathrm{cert}}+1)
\right)
\ge2^{71}.
```

It also does not show that a sharper mechanical-floor estimate, a different
one-sided approximation argument, or a larger numerical threshold must stop
at the same row.

## Family Boundary

IA-R7 proves a row reduction, an analytic mechanical-floor envelope, an exact
finite certificate, the resulting finite row-floor theorem, and the exact
boundary of that certificate. The family is independent of any assertion
that integers below $2^{71}$ reach the trivial cycle.

Consequently IA-R7.3 is a row-floor theorem, not by itself a cycle-exclusion
theorem. Turning it into a positive-cycle exclusion additionally requires an
imported verified-basin theorem and the argument that a cycle coordinate
below that basin ceiling must lie on the trivial cycle. The stronger external
positive-cycle length theorem belongs to IA-R9 and is not derived from
IA-R7.
