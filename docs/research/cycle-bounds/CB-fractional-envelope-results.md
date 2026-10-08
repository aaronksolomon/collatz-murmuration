# Cycle bounds — fractional mechanical envelope

Date: 2026-10-07. Status: canonical. This file follows the
[results standard](../results-file-standard.md) and continues the CB-R namespace.
It refines CB-R3; it does not replace the AB minimax theorem.

## Common Result Context

Let $n,u$ be positive integers with $D=2^n-3^u>0$ and $3/2<n/u<2$.
Let $M(n,u)$ be the greatest possible minimum rational cycle coordinate on
that row. Put

~~~math
g=\gcd(n,u),\quad d=u/g,\quad r=2^{n/u}/3>1,\quad
\Lambda=r^u,\quad A_d=\frac1d\sum_{j=0}^{d-1}2^{-j/d}.
\tag{CB-FC1}
~~~

[AB-R8](../ab-minimax/ab-minimax-results.md#ab-r8--ab-minimax-theorem)
and [CB-R3](cycle-bounds-results.md#cb-r3--direct-ab-envelope) imply that
$M(n,u)\le\rho_0/D$, where
$\rho_0=\sum_{j=0}^{u-1}2^{\lfloor jn/u\rfloor}3^{u-1-j}$.
No integrality of the extremizing representative is assumed.

## CB-R12 — fractional-part refinement of the mechanical envelope

**Status: Proved.**
**Bound Result.**

~~~math
M(n,u)<\frac{\Lambda A_d}{3(r-1)},\qquad
A_d\le\frac1{2\ln2}+\frac1{2d},\qquad
d\ge100\Longrightarrow A_d<73/100.
\tag{CB-R12.1}
~~~

If a hypothetical positive integer cycle on this row has all states greater
than $B>0$, and $d\ge100$, $u/(3B)<1/4$, then

~~~math
M(n,u)<\frac{73}{75}\frac1{3(r-1)}.
\tag{CB-R12.2}
~~~

**Proof.** With $\theta_j=\{jn/u\}$,
$\rho_0=3^{u-1}\sum_jr^j2^{-\theta_j}$ and
$D=3^u(r^u-1)$. Dividing by the geometric sum gives

~~~math
M(n,u)\le\frac1{3(r-1)}
\frac{\sum_jr^j2^{-\theta_j}}{\sum_jr^j}.
\tag{CB-R12.3}
~~~

Each $r^j<\Lambda$, the denominator is at least $u$, and the fractional
parts comprise $g$ copies of $0,1/d,\ldots,(d-1)/d$. This proves the first
bound in CB-R12.1 strictly. The left Riemann sum for $2^{-x}$ exceeds its
integral by at most $(1-1/2)/d$, giving the second bound.
The first two positive terms of the atanh series imply $\ln2>56/81$, so
for $d\ge100$,
$A_d<81/112+1/200<73/100$.

On the hypothetical cycle,
$\Lambda=\prod_t(1+1/(3X_t))<(1+1/(3B))^u$.
The binomial coefficients are at most $u^k$; comparison with the geometric
series gives $\Lambda<1/(1-u/(3B))<4/3$.
Combining these estimates proves CB-R12.2. $\square$

**Discussion.** The parameterized bound improves the old geometric envelope
when $\Lambda A_d<1$. The general hypotheses alone do not guarantee that
inequality. CB-R12.2 has the additional displayed cycle/basin hypotheses.

## CB-R13 — certified exclusion of the I37 row

**Status: Computer-assisted proved, conditional on the imported verified basin.**
**Bound Result.** Assume every positive integer below $2^{71}$ reaches the
trivial cycle, as imported in
[CB-R8/CB-R11](cycle-bounds-results.md#cb-r11--hercherbarina-combined-lower-bound).
There is no nontrivial positive integer cycle on

~~~math
(n,u)=(238856515799,150701682652).
\tag{CB-R13.1}
~~~

**Proof.** A nontrivial odd cycle has all states greater than $B=2^{71}$:
none is below the verified bound, and the even endpoint cannot be an odd
state. On the named row $\gcd(n,u)=1$, $d>100$,
$3/2<n/u<2$ and $u/(3B)<1/4$.

Let $L_2<\ln2$ and $\alpha_+>\log_2 3$ be the 40-term rational
enclosures defined by CB-R5's atanh construction. The exact certificate gives

~~~math
C_1:=3B L_2(n/u-\alpha_+)>73/75.
\tag{CB-R13.2}
~~~

Since $r-1=2^{n/u-\log_2 3}-1>L_2(n/u-\alpha_+)$,
CB-R12.2 gives $M(n,u)<(73/75)B/C_1<B$.
Every possible cycle minimum is bounded above by $M$, contradicting the
basin premise. $\square$

**Compute Support.** CB-R13.2 discharges the named I37 finite exclusion
obligation in IBEX's four-row I34 branch. The
[BOBCAT21 independent audit](../integer-admissibility/coordination/rounds/cr12/2026-10-07-cr12-BOBCAT12-21-rev.md)
and [CPR1 reproduction](../integer-admissibility/coordination/rounds/cr12/2026-10-07-cr12-CPR1-01-files/run.md)
retain the exact rational comparison and an executable checker.

## Open boundary and source map

CB-R12 promotes IBEX15 I36 after BOBCAT21 A7.5.
CB-R13 promotes IBEX15 I37 after BOBCAT21 A7.6 and Codex reproduction.
The source/audit baseline is 2171b15c. This file proves no exhaustive
classification of the $J=2$ branch and excludes neither the FR02 row nor
the doubled next-upper row.
