# UF3-R: every declared root occurrence obeys the stronger root cap

Author: internal support `actual_continuation` for ORCA15, 2026-10-18,
America/Los_Angeles. Status: **candidate analytic strengthening;
independent delta review pending**. No research computation or external
publication is performed by this support agent.

Dependency: [the complete UF3 note](actual-continuation-uf3.md), exactly
26,352 bytes, SHA-256
`e04a37e8ceec13e42e90d017993dfe6d356e9f5b02da245715e090664a41deb0`.
Its independent ACCEPT is recorded in
[the arithmetic_routes receipt](arithmetic_routes_uf3_review.md), SHA-256
`ab7772fd365a928a5d5bea5b7d4a1566f878ea2a9cd58d584f7e478daef8a0a2`.
That review does not yet cover this extension. All original source pins,
word conventions, native/PIN hypotheses and omission clauses are inherited.

## 1. Outcome and reason to add this gate

UF3, like UF2, assigns one root below $M$ but gives other independently
reconstructed phase-zero occurrences only their physical cap $U_0=2M$.
This extension makes **every phase-zero occurrence in every declared
two-sided history** strictly less than $q_0\le M$, on the same integer
moment family with both product signs. It pays for this stronger gate by
freezing a short interval of assigned centers below their references and
enlarging the positive direction elsewhere.

The new price still allows both history depths to tend to infinity.
Neither consistent overlaps, compensation, distinctness nor an exact
ordinary integer product root is obtained. This is a uniform all-word
physical attachment; it does not assert a genuine closed integer orbit.

## 2. Domain and constants

Retain UF3's canonical bounded-exponent word, $E\ge2$, $K,F\ge1$,
$T\ge1$, $u<n<2u$, $0<\eta\le1$, original reference $q_j$, root $M$,
and physical caps $U_j$. Let

```math
m=K+F+1,\qquad
\mathcal I=\{-F,-F+1,\ldots,K\}\pmod u.
\tag{UF3R.1}
```

Require

```math
u\ge\max\{12,6(m+1),4(E-1)m\}.
\tag{UF3R.2}
```

This implies $m<u$ and hence proper combined histories $K+F<u$.
Use the same exact reference classes

```math
Q_{\mathrm{hist}}=3^K2^{E(F-1)},\qquad
d_j=2^{e_j+1}Q_{\mathrm{hist}},\qquad
x_j\equiv q_j\pmod{d_j},
```

and the same constants

```math
c=2^E-3,\quad V=4(E-1)+1,\quad
c_E=\max\{2^{E+1},4(6c+2)\},\quad
h_E=2^{E+1}(12Vc+1).
```

Replace UF3's parameter radius by

```math
A_m=96m(9/4)^m,\qquad
J_{E,m}=\left\lceil\frac{(A_m+1)c_E}{4}\right\rceil,
```

```math
\beta_{E,m}=c_E+J_{E,m}h_E,\qquad
C=c_EQ_{\mathrm{hist}},\qquad
B=\beta_{E,m}Q_{\mathrm{hist}},
```

```math
A_{\mathrm{hist}}=\max\{2^{EK},(3/2)^F\},\qquad
\kappa=\frac1{3(2^\eta-1)}.
\tag{UF3R.3}
```

The sufficient physical condition is

```math
\boxed{\kappa>T+3A_{\mathrm{hist}}B.}
\tag{UF3R.4}
```

The positive scalar $A_m$ is a local size allowance, not an additional
invariant or source of product budget. All use of the letter $Q$ remains
the explicitly defined common history modulus.

## 3. Freeze the entire required center interval

Choose every $a_j$ as UF3's greatest integer in its exact reference
class strictly below $q_j$. Thus

```math
0<q_j-a_j\le d_j\le C.
```

Leave every coordinate in $\mathcal I$ equal to this fixed $a_j$.
Perform moment repair only at exponent-one phases outside $\mathcal I$.

To verify that enough repair and direction phases remain, let $p_*$
and $r_*$ count exponent-one and higher-exponent phases outside
$\mathcal I$. The same estimates as UF2 give total counts
$p>u/3-1$ and $r>u/[2(E-1)]$. Consequently (UF3R.2) yields

```math
p_*>u/3-1-m\ge u/6,\qquad
r_*>\frac{u}{2(E-1)}-m
\ge\frac{u}{4(E-1)},\qquad p_*>2.
\tag{UF3R.5}
```

The rounded moment still belongs to $2Q_{\mathrm{hist}}\mathbb Z$
and has magnitude at most $2Q_{\mathrm{hist}}cu$, exactly as proved
in UF3. Corrections $4Q_{\mathrm{hist}}k_j$ at those $p_*$ phases,
with $|k_j|\le6c+1$, make the first moment exactly zero while
preserving the reference classes. Therefore one baseline $x^0$ has

```math
\mathcal M(x^0)=0,\quad
|x_j^0-q_j|\le C\quad(j<u),\quad
x_j^0=a_j<q_j\quad(j\in\mathcal I).
\tag{UF3R.6}
```

Construct UF3's positive integer weights only on the complement of
$\mathcal I$: give each outside higher-exponent phase weight $V$,
distribute the resulting moment total among outside exponent-one
phases, and reserve one such phase with weight one. The count bounds
(UF3R.5) give the same weight ceiling $12Vc+1$. Put
$w_j=d_jv_j$ outside $\mathcal I$ and $w_j=0$ inside it. Then

```math
\sum_j(3/2^{e_j}-1)w_j=0,\qquad
4Q_{\mathrm{hist}}\le w_j\le h_EQ_{\mathrm{hist}}
\quad(j\notin\mathcal I).
```

For $x(t)=x^0+t w$ and $|t|\le J_{E,m}$,

```math
|x_j(t)-q_j|\le B\quad(j<u),\qquad
x_j(t)=a_j<q_j\quad(j\in\mathcal I).
\tag{UF3R.7}
```

Every integer parameter retains the exact zero moment and all the
specified native/PIN/future residue classes. The past and future
histories and their physical estimates in UF3 apply verbatim with
this larger $B$ and threshold (UF3R.4).

## 4. Every root occurrence has the stronger cap

Because $K+F<u$, the declared interval of phases from $j-K$ through
$j+F$ contains phase zero at most once. It contains that phase if and
only if $j\in\mathcal I$. Every such center has strictly negative
reference displacement, by (UF3R.7).

Both the forward and backward affine transfer coefficients from a
center to any state of its declared history are strictly positive.
Therefore its reconstructed root-labeled state satisfies

```math
z^{(j)}_s-q_0
=c_{j,s}(a_j-q_j)<0
\quad\text{whenever }-K\le s\le F, j+s\equiv0\pmod u,
```

```math
\boxed{\qquad T<z^{(j)}_s<q_0\le M.\qquad}
\tag{UF3R.8}
```

All other history states retain their own $U_{j+s}$ cap. This is a
same-family statement for every integer parameter, every center,
and every declared root occurrence, including mechanical words where
$q_0=M$. It supplies no equality between different histories sharing
an index label.

The oldest-state three-unit qualification is unchanged. To pay that
gate by one extra ternary digit, replace $K$ by $K+1$ everywhere,
including the frozen center interval, count conditions, modulus,
amplification and physical threshold. This supplies the stronger
root cap for the correspondingly enlarged declared histories too.

## 5. Opposite product signs survive all frozen deficits

At the negative endpoint $t=-J_{E,m}$, every free coordinate lies
below its reference by at least $A_mC$, and every frozen coordinate
is strictly below its reference. Thus $\Pi(x(-J_{E,m}))>1$.

At $t=J_{E,m}$, each free coordinate satisfies

```math
x_j(J_{E,m})-q_j\ge4J_{E,m}Q_{\mathrm{hist}}-C\ge A_m C.
\tag{UF3R.9}
```

Choose the first free phase after the interval,
$j_*=K+1$. It is outside $\mathcal I$ because $m<u$.
For every $j\in\mathcal I$, the forward distance from $j$ to $j_*$
is between one and $m$. The one-step recurrence gives

```math
q_{i+1}+1\le\frac32(q_i+1).
```

Since every $q_i>\kappa>1$, iteration along that declared interval
yields

```math
q_{j_*}<2(3/2)^m q_j\quad(j\in\mathcal I),\qquad
\frac1{q_j^2}<\frac{4(9/4)^m}{q_{j_*}^2}.
\tag{UF3R.10}
```

Set $g(x)=\log(1+1/(3x))$. At a frozen phase, the displacement has
magnitude at most $C$ and $q_j>2C$, so

```math
0<g(a_j)-g(q_j)\le\frac{4C}{3q_j^2}.
```

Their entire logarithmic product excess is therefore bounded by

```math
\sum_{j\in\mathcal I}(g(a_j)-g(q_j))
<\frac{16mC}{3q_{j_*}^2}(9/4)^m.
\tag{UF3R.11}
```

The free phase $j_*$ has $x_{j_*}\le q_{j_*}+B<2q_{j_*}$ and
$x_{j_*}-q_{j_*}\ge A_mC$. Since $q_{j_*}>1$,

```math
g(q_{j_*})-g(x_{j_*})
\ge\frac{A_mC}{x_{j_*}(3x_{j_*}+1)}
>\frac{A_mC}{14q_{j_*}^2}
=\frac{48mC}{7q_{j_*}^2}(9/4)^m.
\tag{UF3R.12}
```

The coefficient $48/7$ exceeds $16/3$, so this single free phase
outweighs all frozen phases. Every other free phase decreases the
logarithmic product. Hence

```math
\boxed{\quad
\mathcal M(x(-J_{E,m}))=\mathcal M(x(J_{E,m}))=0,
\qquad\Pi(x(-J_{E,m}))>1>\Pi(x(J_{E,m})).
\quad}
\tag{UF3R.13}
```

This uses only a bounded-step comparison within the frozen interval,
not a bound on global height or reference ratios. The enlarged
parameter radius is fully charged through (UF3R.4).

The product is strictly decreasing along the real segment because
there are free coordinates and each increases. As before it has one
real root, and the reserved weight-one phase makes integer-lattice
admission equivalent to integer parameter. At most one integer root
is possible; its existence is not supplied.

All integer members retain at least two false original indexed joins
because their assigned root is below $q_0$ and their seam sum is zero.
At every such false join there are at least $F-1$ further correct
actual prescribed steps, just as in UF3. If exact product is later
added, apply AOP-R61 with its actual domain; no new unconditional
three-break statement is intended.

## 6. Explicit growing-depth price

For a clean sufficient bound set

```math
\gamma_E=c_E+h_E(c_E/2+1).
```

Because $A_m\ge1$ and
$J_{E,m}\le A_m(c_E/2+1)$,

```math
\beta_{E,m}\le\gamma_E A_m
=96\gamma_E m(9/4)^m.
\tag{UF3R.14}
```

Choose $K=F=\ell$, so $m=2\ell+1$, and define fixed constants

```math
G_E=243\,2^{2E-4},\qquad
C_E^{\mathrm{occ}}=216\,2^{-E}\gamma_E.
```

Then

```math
A_{\mathrm{hist}}B
\le C_E^{\mathrm{occ}}(2\ell+1)G_E^\ell.
\tag{UF3R.15}
```

On an ultra-close row $0<\eta<1/u$, if $u>6T$, the finite count
conditions (UF3R.2) hold, and

```math
C_E^{\mathrm{occ}}(2\ell+1)G_E^\ell\le u/36,
\tag{UF3R.16}
```

then (UF3R.4) follows from $\kappa>u/3$ exactly as in UF3.
For sufficiently large $u$, a completely explicit sufficient choice is

```math
\ell(u)=\left\lfloor
\log_{G_E}\left(
\frac{u}{36C_E^{\mathrm{occ}}(2\log_{G_E}u+1)}
\right)\right\rfloor.
\tag{UF3R.17}
```

Indeed $\ell\le\log_{G_E}u$, and substitution proves (UF3R.16).
Eventually this depth is positive and satisfies all finite size and
properness conditions. It has

```math
\ell(u)=\frac{\log u}{\log G_E}-O_E(\log\log u)
\longrightarrow\infty.
```

No optimality is asserted. The construction pays the extra root
occurrences with a slower sufficient rate than UF3. The same independent
upper-convergent word supply establishes nonemptiness; every other
eligible canonical word under the same exponent ceiling is also covered.
There is no implied survival of all other word exclusions.

## 7. Actual first loss and exact remaining boundary

The UF3 first-loss derivation holds with $\beta_E$ replaced by the
larger $\beta_{E,m}$, because the root remains its strict lower CRT
rounding and the physical threshold has the same form. Therefore the
actual orbit from the one fixed root has

```math
F\le j_{\mathrm{first\ wrong}}\le u-K-1.
```

Every earlier state and the source of that wrong outgoing step remain
above $T$ and below their original phase caps; all declared local
root occurrences satisfy the stronger $M$ bound throughout the integer
family. Thus the new root-occurrence gate neither gives consistent
overlap nor removes UF3's actual proper-prefix loss on its nonreference
root.

The comparison remains scoped. HERON's selected moment histories
already pay stronger occurrence-level root caps in their declared
domains. This extension supplies that cap together with UF3's
uniform bounded-word/future/product-range conjunction, including the
mechanical root case. It does not supply HERON's or IAHS-R6's other
independent properties by combination of different witnesses.

The negative product endpoint fails single-sign compensation. The
positive endpoint has many positive coordinates and the short frozen
negative interval; mixed signs alone are not a proof of R53's mass
conditions. The real exact-product point satisfies only whatever
necessary real inequalities have their hypotheses verified; it still
has no asserted integer parameter. The exact ordinary product,
compensation/history-compatible member remains the next arithmetic
discriminator, and consistent global overlap remains unpaid.
