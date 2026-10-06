# Complementary numerator content and determinant absorption

Date: 2026-10-05. Status: reviewed analytic result, RBN-R15.
This file follows the [results standard](../../../../results-file-standard.md).
It complements [RBN-R13](RBN-carrier-budget-results.md) and
[RBN-R14](RBN-arc-demand-results.md); it supplies no new closure budget.

## Common Result Context

Let one least-period positive integer odd-state cycle have exponents
$e_i\ge1$, length $u$, total exponent $n$, and $D=2^n-3^u>0$.
For a proper arc of $k$ odd steps with exponent sum $E$, endpoints $X,Y$
and positive odd numerator $C$, its complementary arc has numerator $\bar C$:

```math
2^E Y=3^kX+C,\qquad
2^{n-E}X=3^{u-k}Y+\bar C.
\tag{RBN-C.1}
```

Integer endpoint gcds below require actual integer endpoints, not rational
cyclic profiles. Word-level numerator bounds have their separate stated scope.

## RBN-R15 — Exact complementary-content transfer and absorption bound

**Status: Proved. Bound Result.** Put $g=\gcd(X,Y)$ and
$H=\gcd(C,\bar C)$. Then

```math
H=\gcd(C,DX),\qquad g=\gcd(X,C),\qquad
\frac Hg=\gcd(C/g,D)=\gcd(\bar C/g,D)\mid D.
\tag{RBN-R15.1}
```

In particular $H/\gcd(H,D)\mid g\mid H$; determinant valuations are retained,
not just prime-to-$D$ content. For every positive-exponent word and proper cut,

```math
H\le\sqrt{C\bar C}<2^{(n-u)/2}3^{u/2}<2^{n-u/2}.
\tag{RBN-R15.2}
```

Assuming $n<2u$ and the imported
[CC-R11](../../../../cycle-bounds/cycle-bounds-results.md) bound,

```math
\frac HD<1000n^{13.3}2^{-u/2},\qquad
2^u>10^6n^{26.6}\Longrightarrow H<D.
\tag{RBN-R15.3}
```

The last sufficient condition holds for $u\ge1024$, $n<2u$.
If $D$ is prime in that domain, $H=g$. For composite $D$, the absorber
$d=H/g$ remains a divisor of $D$ and is bounded by $H$; smallness relative
to $D$ does not stop it absorbing all the available numerator content.

**Proof.** Substitute the complementary equation to obtain
$DX=3^{u-k}C+2^E\bar C$. Since $C$ is odd,
$\gcd(C,DX)=\gcd(C,\bar C)$, and the first arc equation gives
$\gcd(X,Y)=\gcd(X,C)$. Divide the endpoints and both arc numerators by $g$.
The divided $X/g$ is coprime to $C/g$, so
$H/g=\gcd(C/g,D)$. Reverse the roles of the complementary arcs to obtain
$\gcd(\bar C/g,D)$.
The positive-block envelope $C<2^{E-k}3^k$ and its complementary version
prove RBN-R15.2. Divide by CC-R11 for RBN-R15.3.
For the stated explicit onset, at $u=1024$ the logarithm of
$2^u/[10^6(2u)^{26.6}]$ is positive, and its derivative
$\log2-26.6/u$ is positive thereafter. Primality and $H<D$ then make the
absorber one. $\square$

## Open Boundary

Nothing forces $H>1$, a repeated prime or a nonabsorbed arc demand.
RBN-R13–R14 still require their actual common partition or fractional-load
hypotheses. Word controls with $H=1$ cannot be described as rational endpoint
gcd statements $g=H$; the identity above uses integral endpoints.

## Source Map

LYNX CNG, IBEX CNG/PCD and ORCA PCD/EDS are consolidated at the exact stronger
identity reviewed by [PACG1/01 A03](../../../coordination/rounds/cr11/2026-10-04-cr11-PACG1-01-rev.md).
Its [PACG1/03 overlay](../../../coordination/rounds/cr11/2026-10-05-cr11-PACG1-03-int.md)
retains review scopes and later corrections. The older sandwich is a corollary,
not a second transfer resource. No computational result is promoted here.
