# OTTER12 / 02 — independent selected-tail audit

## Verdict and domain

The root/helper synthesis is **accepted** on the stated actual-cycle domain.
It gives a low-side harmonic and logarithmic mass bound for the exact selected
cell, without the previous shifted-lattice size condition.

This receipt audits the formulas sent by root and their finite-tail issue,
using the already independently accepted SC selected-cell inequality from
`otter12-exact-cell-mass-independent-audit.md`. It is a proof audit, not an
independent priority audit of PUMA09 or later sources. No research computation,
enumeration, or remote mutation was used.

Let the actual odd-state cycle have minimum $m\ge257$, length $u$,
exponents $e_t$, gaps $g_t=e_t-1$, and total $z=\sum g_t$. Assume
every positive gap is at least $a$, with $a\ge6$; in particular this
holds when the positive-gap gcd is $a$. Retain the licensed bound
$s=z/u<3/5$ and the third-shell cyclic tiling by `1110` and `11110`.

Write

~~~math
R=(2^{(u+z)/u}-3)^{-1},\qquad L_R=(4R-1)/5,
~~~
~~~math
I=\{t:d_t^{(3)}=1,\ e_{t-1}=e_t=1\},\qquad
I_{\rm low}=I\cap\{X_t\le L_R\}.
~~~
The low endpoint is included. The complementary tail used in the proof is
$X_t>L_R$, so there is no gap or overlap at the threshold.

Let

~~~math
H(A)=\sum_{t\in A}\frac1{X_t},\qquad
J(A)=\sum_{t\in A}\frac1{X_t+1},\qquad
\mathcal W(A)=\sum_{t\in A}\log\left(1+\frac1{3X_t}\right).
~~~
Unsubscripted totals mean the whole actual cycle. These logarithmic weights
are distinct from the scaled canonical weights denoted by $W$ in the FR
OAK/ELM papers.

## 1. Shifted-weight stationarity and the accepted selected-cell input

For an exponent-one transition, shifted weights satisfy the exact relation
$J_{t+1}=(2/3)J_t$. More generally,

~~~math
\frac{J_{t+1}}{J_t}
=\frac{2^{e_t}(X_t+1)}{3X_t+1+2^{e_t}}.
~~~
On non-one branches this ratio increases with $X_t$ and with $2^{e_t}$. If $a\ge6$,
each non-one branch has $e_t\ge7$, so its ratio is at least
$128\cdot258/900>36$. Let $J_N$ denote the shifted mass at all
non-one sources. Summing $J_{t+1}-J_t$ around the cycle gives

~~~math
J-J_N>105J_N,\qquad J_N<J/106.
~~~
If $a\ge7$, the minimum non-one ratio is at least
$256\cdot258/1028>64$, giving $J_N<J/190$.

The previously audited exact selected-cell estimate is

~~~math
J(I)\ge\frac{76}{195}J-\frac{433}{195}J_N.
\tag{ST1}
~~~
Consequently

~~~math
a\ge6:\quad J(I)>\frac{2541}{6890}J,
\qquad
a\ge7:\quad J(I)>\frac{4669}{12350}J.
\tag{ST2}
~~~
Pointwise $J_t=\frac{X_t}{X_t+1}H_t$, so
$J\ge(257/258)H$.

## 2. The finite selected-tail bound

Set $\rho=2/3$. In a maximal one-run, actual states strictly increase.
Thus its states above $L_R$, if any, form one terminal interval. Starting
at the first such state, the shifted weights on that finite interval are
exactly $J_0\rho^j$.

The third-shell tiling has at most four consecutive one bits. Starting from
any index, its first zero occurs by index four, and successive zeros are at
distance at most five. Extend the third-shell bit sequence indefinitely along
the cycle, and assign the *comparison* weights $J_0\rho^j$ after the actual
one-run ends. This extension is used only as a numerical upper bound; it does
not assert further exponent-one branches.

If the zero positions are $z_0,z_1,\ldots$, then
$z_j\le4+5j$. Since $0<\rho<1$, the infinite zero mass is at least

~~~math
J_0\sum_{j\ge0}\rho^{4+5j}
=J_0\frac{\rho^4}{1-\rho^5}.
~~~
The finite selected mass is no greater than the infinite comparison selected
mass: all newly added terms are nonnegative. Therefore it is at most

~~~math
J_0\left(\frac1{1-\rho}-\frac{\rho^4}{1-\rho^5}\right)
=\frac{585}{211}J_0.
\tag{ST3}
~~~
This proves the estimate even when the finite tail ends before its first
forced zero. Directly subtracting an unobserved zero from the finite total
would be invalid; the infinite nonnegative extension supplies the missing
justification.

The exact cell $I$ is a subset of these selected one-run positions. Including
a run start that fails the incoming-one condition can only enlarge this
upper bound. Since the first high state satisfies $X_0>L_R$,
$J_0<1/(L_R+1)$.

Let $k$ be the number of maximal one-runs. Each has a distinct incoming
non-one phase, so $k\le\#\{g_t>0\}\le z/a$. Summing (ST3) yields

~~~math
J(I\cap\{X>L_R\})
<\frac{585k}{211(L_R+1)}
\le\frac{2925z}{844a(R+1)}.
\tag{ST4}
~~~
The closure product implies $H\ge u/R$, with strictness for a nonconstant
cycle. Together with $s<3/5$ and $R/(R+1)<1$, this gives

~~~math
J(I\cap\{X>L_R\})<\frac{1755}{844a}H.
\tag{ST5}
~~~
The run decomposition is cyclically well-defined because an actual positive
cycle cannot consist only of exponent-one branches. No selected phase is
counted in two runs.

## 3. Exact low-side constants

For $a\ge6$, subtract (ST5) from (ST2) and use
$J\ge257H/258$:

~~~math
J(I_{\rm low})>
\left(\frac{2541}{6890}\frac{257}{258}-\frac{585}{1688}\right)H
=\frac{5201563}{250051880}H.
~~~
The exact comparison with $1/49$ is

~~~math
5201563\cdot49=254876587>250051880.
~~~
Because $H(I_{\rm low})\ge J(I_{\rm low})$,

~~~math
\boxed{a\ge6\quad\Longrightarrow\quad H(I_{\rm low})>H/49.}
\tag{ST6}
~~~
For $a\ge7$, the corresponding coefficient is

~~~math
\frac{4669}{12350}\frac{257}{258}-\frac{1755}{5908}.
~~~
To verify it exceeds $1/13$, subtract $1/13$ from the first term:
the result is $954833/3186300$. The needed cross-product comparison is

~~~math
954833\cdot5908-1755\cdot3186300
=49196864>0.
~~~
Thus

~~~math
\boxed{a\ge7\quad\Longrightarrow\quad H(I_{\rm low})>H/13.}
\tag{ST7}
~~~
All displayed decimal-free comparisons are analytic integer arithmetic, not a
research run or a scan of cycle data. Both conclusions concern the same actual
exact selected cell, with the same threshold $L_R$.

## 4. Logarithmic conversion

For $X\ge m$,

~~~math
\log(1+1/(3X))>\frac1{3X+1}
\ge\frac{m}{3m+1}\frac1X,
\qquad \mathcal W<H/3.
~~~
Hence a harmonic share greater than $1/q$ gives a logarithmic share greater
than $\frac{3m}{3m+1}\frac1q$, which is at least
$\frac{771}{772q}$ on $m\ge257$. The exact comparisons

~~~math
771\cdot50>772\cdot49,\qquad
771\cdot14>772\cdot13
~~~
give

~~~math
\boxed{a\ge6:\quad \mathcal W(I_{\rm low})>\mathcal W/50,}
\qquad
\boxed{a\ge7:\quad \mathcal W(I_{\rm low})>\mathcal W/14.}
\tag{ST8}
~~~
## 5. Scope and consequences

The proof needs no lower bound on the shifted-lattice factor $G$, no native
weight estimate at past forcing sources, and no selection of an independently
constructed packet. It uses the exact global selected cell already present in
SC and removes its own high tails. The earlier incoming-one transport can
therefore be applied to these low sources to retain their exact-cell residue
condition, when that condition is needed separately.

The statement supplies a compulsory low selected population in harmonic and
logarithmic mass. It is not itself a capacity contradiction or a row exclusion.
Any later capacity comparison must retain this same cycle, threshold and exact
cell. The low-cell result improves the earlier coarse $a\ge7$, $H/28$,
$\mathcal W/29$ consequence; that weaker bound remains valid but is no
longer the strongest result of this audit.
