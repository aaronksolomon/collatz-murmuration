# IA State Packet 13 Build Note

Date: 2026-08-15

Status: required import for the next major packet; Packet 12.3 remains frozen

## Missing Full-Cycle Row Bound

Packet 12.3 retains the exact odd-state product as
`IA-SP12.1R-AOP2` and separately states the proper-first-hit bound
`IA-SP12.3R-AOP37`, but it does not state the immediate full-cycle
Archimedean consequence of the product and the imported verified basin.

For a hypothetical nontrivial positive cycle, let $\mathcal O$ be its odd
states and assume the imported bound $x\ge2^{71}$ for every
$x\in\mathcal O$. Then

```math
\frac{2^n}{3^u}
=
\prod_{x\in\mathcal O}
\left(1+\frac1{3x}\right)
```

implies

```math
\boxed{
0<\bar\varepsilon_{n,u}
:=\frac nu-\lambda_3
=\frac1u\sum_{x\in\mathcal O}
\log_2\left(1+\frac1{3x}\right)
<\log_2\left(1+\frac1{3\cdot2^{71}}\right)
<2.036684\times10^{-22}.}
```

Equivalently, with $\beta_3:=\lambda_3-1$,

```math
\boxed{
\beta_3<\frac zu
<\beta_3+2.036684\times10^{-22}.}
```

In particular, whenever

```math
u<
\left[
\log_2\left(1+\frac1{3\cdot2^{71}}\right)
\right]^{-1}
=4.909942519\ldots\times10^{21},
```

one has $0<\varepsilon_{n,u}<1$ and therefore
$n=\lceil u\lambda_3\rceil$. Packet 13 should place this near the retained
actual-state product and use it to type the cycle-relevant row domain before
presenting special-row exact separators. It must distinguish this full-cycle
bound from the stronger proper-first-hit bound on $(N,K)$.

## Strategic Scope

The exact $z=u-1$ exclusion remains an unconditional row theorem and a
successful bounded-lift model, but its ratios
$z/u=1-1/u$ lie outside the verified-basin cycle corridor for every $u\ge3$.
Packet 13 should state that distinction explicitly so special-row mechanism
value is not mistaken for surviving-row coverage.
