# AOP Direction-04 Viability Return Audit

Date: 2026-08-14

Status: claim-level audit, notation reconciliation, and promotion record for
`AOP-R41`--`AOP-R43`

## 1. Disposition

| Returned claim | Audit status | Disposition |
|---|---|---|
| Coefficient ballot implies root order for arbitrary one-even odd-run lengths | proved | `AOP-R41` |
| Maximal-run ballot-cylinder pressure has base $1/2$ | proved | `AOP-R41` |
| Short ballot prefixes extend to the declared row totals | proved under the displayed content conditions | `AOP-R42` |
| A short prefix can rejoin the mechanical word with $O(R)$ defect | proved with the explicit room condition $K+3D<u$ | `AOP-R42` |
| Pressure-dominant depth is linear and every $S_R=o(R)$ hierarchy is exponentially negligible | proved for the natural cylinder measure | `AOP-R43` |
| $k=4$ is the first bounded alphabet with negative coefficient-debt drift | proved | `AOP-R43` |
| A polynomial-times-pressure maximum-gap bound holds for the actual residue union | open target | retained only in Direction 05 |
| The optimizer-bootstrap form of AOP is universally impossible | not a theorem | adopted only as a mechanism-specific stopping decision |

## 2. Symbol Reconciliation

The return's “full face” is the maximal-run one-even face
$b_1^{\mathrm{tail}}=z$; it is not the full admissible profile domain. The
odd-run total of a radius-$R$ prefix is denoted $K=\sum_i k_i$, while the
proper-first-hit determinant remains $D_K=2^N-3^K$.

For the least-lift witness the reconciled data are

```math
(K,N,D_K)=(3,5,5),
\qquad
(j_0,j_1,j_2):(0,1,3)\longmapsto(0,1,2),
```

with

```math
(\rho,\operatorname{Lift}_K,x_{\max}^{\mathrm{FH}})
:(23,4,-21)\longmapsto(19,2,-9).
```

This is the exact witness already represented by the delay-vector comparison
in Entry 25; it adds no new universal theorem beyond falsifying the proposed
scalar monotonicity.

## 3. Exact Checks And Scope Repairs

The affine excursion formula, CRT exponent, martingale normalization,
$11/216$ survival lower bound, optimizer entropy rate, length-four normalized
mean, and least-lift witness were independently recomputed. The returned
constants agree:

```math
q_\star=0.2792908889545114\ldots,
\qquad
(2q_\star)^{38}=2.4507388335\ldots\times10^{-10},
```

and

```math
\frac{26}{15}>\frac1{\beta_3}>\frac{11}{7}.
```

Two claims are promoted with explicit hypotheses absent from the prose
summary. Defect-efficient rejoining requires enough row length for catch-up,
$K+3D<u$. The cylinder-pressure and translation-average estimates do not
imply that a fixed return interval contains a root; actual residue phases and
their maximum gaps remain uncontrolled.

The six-row pressure-radius estimates and translated candidate-root counts
are informative asymptotic diagnostics only. They are neither empirical
results nor premises of `AOP-R41`--`AOP-R43`.

## 4. Program Disposition

The following combined architecture is closed as the primary AOP
cycle-exclusion program:

```math
\text{raw optimizer}
+\text{independent matching}
+S_R=o(R)\text{ windows}
+\text{scalar delay metrics}.
```

This conclusion combines the actual-profile transfer failure in `AOP-R36`,
the pressure separation in `AOP-R43`, and the exact least-lift reversal from
the completed fast-fail round. Exact optimizer exclusions remain valid finite
subclass theorems.

Only two materially different interfaces survive: a profile-independent
residue-gap theorem for the coefficient-ballot cylinder union, with
$k\le4$ as the minimal finite-language test, and proper-first-hit modular
anti-concentration over the full delay language. Neither is established or
active by default.

This local disposition does not close IA Direction 10 Route C or debt
`IA-10/D3`, which ask for any genuinely coercive actual-orbit or cross-row
invariant. No IA direction change follows from this audit alone.

## 5. Provenance

The received return is preserved byte-for-byte in
[`snapshots/AOP-D04-viability-return-20260814.txt`](./snapshots/AOP-D04-viability-return-20260814.txt),
SHA-256
`cefbb62d21000283e52ab9adffdd4e09b8a49c657bc7f2f0caa89f77a0f786e6`.
