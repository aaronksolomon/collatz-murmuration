# BISON10 B7 — Growing prime-spectrum avoidance

Created 2026-10-02. Owner: BISON10/06.
Status: author proof, independent review pending. B2 is independently accepted; B7 does not inherit its review.
Correction receipt 2026-10-02, BISON10/08: adopt PUMA10/14's correction `Q_t <= Q`, not `Q_t | Q`; use a uniform LOWER bound for candidate counts, not an unnecessary uniform Theta equality. Restore mathematical notation damaged by the earlier text transport. Neither correction enlarges the intended claim. Prior blob: `921956f75b95c2ce8e90d7a64543f3a5a94b891a`.

## Statement and quantifiers

Retain every hypothesis of [B2 / TF-R0](../../2026-10-02-cr10-BISON10-01-files/results/trace-forest-r0.md), including fixed height H, positive-height density, u tending to infinity, 0 < ell = log(Lambda) <= 1/u and k=o(u). Write

```math
Q=2^{H+3}3^{\beta}9^k.
```

For each row supply a set P of s=s(u) distinct primes, all at least 5. They may depend on the row and be arbitrarily large. The root is chosen AFTER P is supplied. If

```math
5^s Q k^2\ell\longrightarrow0, \tag{B7.1}
```

then B2's two assignments can be chosen with

```math
p\nmid x_t,\qquad p\nmid f(x_t)
\quad(t=0,\ldots,u-1;\ p\in P). \tag{B7.2}
```

All B2 conclusions persist: one common root, exact centered traces, all same-root ceilings, all-node noncollision, zero selected-successor incidence, total gap and strict product bracketing. Exact product over ALL primes remains omitted. This is NOT an avoidance theorem for prime factors of a preassigned root that must remain fixed.

## Uniform sieve on one actual progression

At a fixed phase the ordinary B2 progression is x_j=a+j Q_t. Its modulus has only prime factors 2 and 3, and Q_t <= Q. No divisibility Q_t | Q is required or asserted. For p in P, the conditions p | x_j and p | (3x_j+1) exclude two distinct residue classes of j modulo p. Division by the actual successor's power-of-two denominator does not change its p-valuation.

Among any N consecutive indices, inclusion-exclusion counts the safe ones with error at most 3^s from

```math
N\prod_{p\in P}(1-2/p).
```

Indeed at each prime there are three choices: ignore it, use its first forbidden class, or use its second. Each nonempty combined congruence fixes one class modulo a product of distinct primes by CRT; its count differs from N divided by that modulus by at most one. Terms selecting both forbidden classes of one prime are empty and omitted. Since p>=5,

```math
N_{\rm safe}\ge N(3/5)^s-3^s
=3^s(N/5^s-1). \tag{B7.3}
```

Prime sizes and identities do not occur in this lower bound.

## Nonroot anchors and nonreuse

Each B2 half-band has length w/2, with w=Theta_H(1/ell). It contains at least w/(2Q_t)-1 >= w/(2Q)-1 progression points. Consequently its number N of candidates has a uniform positive lower bound of order 1/(Q ell) for sufficiently large rows. It may be larger; a two-sided Theta bound is not needed.

Condition B7.1 implies N/(5^s k^2) tends to infinity. Thus B7.3 leaves asymptotically more than any fixed multiple of k^2 safe candidates. B2's phase-separated construction excludes at most (2k+1)^2 anchors to avoid all previously occupied local nodes at equal phase labels. A safe noncolliding anchor therefore remains in each half-band. Different phase labels cannot collide by B2's real band separation. Construct the minus and plus assignments separately.

## Root and product brackets

A block of N=2*5^s consecutive root-progression points contains at least 3^s safe points by B7.3. Choose such a block adjoining the real balance point R_*; some safe root is within O(5^s Q) of R_*.

B7.1 gives 5^s Q ell -> 0. Since R_*/u=Theta_H(1/ell), the rounding displacement is o(R_*/u). B2's strict mechanical-root margin, local positivity, phase separation and ceilings persist. The induced objective error is

```math
O_H(u5^sQ/r^2)=o(1/r),
```

while the common nonroot displacement in each chosen half-band changes the sum of product costs by a fixed positive multiple of 1/r in the required direction. Both strict product brackets survive, without asserting discrete equality. This proves the candidate statement.

## Standard logarithmic-depth interpretation

For fixed H,beta and 0<eta<1, take k=floor((1-eta) log_9 u), so Q=O_H(u^(1-eta)). When ell is of order 1/u, a sufficient condition is, for any fixed 0<delta<eta,

```math
5^s\le u^{\eta-\delta},\qquad
s\le\frac{\eta-\delta}{\log 5}\log u. \tag{B7.4}
```

Thus certain row-dependent prime sets of logarithmically growing cardinality can be avoided while observation depth also grows logarithmically. This is a sufficient scale, not an optimal barrier, and uses no prime-distribution theorem.

## Exact scope and prior comparison

R3V's contradiction using primes 10427 and 14029 remains exact for its fixed two-anchor cube. B7 varies representatives in the much larger TF/R0 carrier and therefore does not contradict that finite rejection. It does not construct an exact-J2 selection, a zero parent, a phase-correct seam or a cycle.

B6's product-of-primes CRT condition is weaker for this particular avoidance problem. B7 exploits the two excluded classes per prime rather than imposing one full residue class. Coupled exact-product, FALC seam equations, prescribed phase identifications, and adaptive factors of an already pinned endpoint remain outside B7's conclusion.

A stronger scalable arithmetic route must retain information not supplied by this sparse avoidable spectrum. Failure of B7.1 alone is not such a route: the condition is sufficient for construction, and its failure neither proves impossibility nor supplies a compulsory event.

Independent non-coauthor review is requested on the corrected exact statement, inclusion-exclusion, root perturbation and collision budget. No computation is used.
