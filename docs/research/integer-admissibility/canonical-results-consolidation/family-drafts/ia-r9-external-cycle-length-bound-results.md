# IA-R9 — External Positive-Cycle Length Bound

Date: 2026-07-27

Status: comparison-audited canonical-family draft; source files and monolithic canonical file remain unchanged

This file follows [`results-file-standard.md`](../../../results-file-standard.md), including its stable-label, status, scope, derivation, and reusable-named-subresult rules. It is the contained canonical draft for the one-result `IA-R9` family.

## Definitions And Scope

Use the accelerated Collatz branches

```math
T_0(x):=\frac{x}{2},
\qquad
T_1(x):=\frac{3x+1}{2}.
```

Let a positive integer cycle have total parity length $n$ and odd-member count $u$. Equivalently, $u$ is the number of $T_1$ steps in one least period. Put

```math
D:=2^n-3^u.
```

A **nontrivial positive integer cycle** is a positive integer cycle other than the cycle $\{1,2\}$. Every positive cycle with $u>0$ has $D>0$, and therefore

```math
n>u\log_2 3.
```

For an external convergence verification, let $X_{\mathrm{known}}$ denote a threshold such that every positive integer $x<X_{\mathrm{known}}$ reaches $\{1,2\}$.

## Imported Foundations

1. **Hercher's odd-member theorem.** Christian Hercher, “There Are No Collatz $m$-Cycles with $m\le91$,” *Journal of Integer Sequences* **26** (2023), Article 23.3.5, Corollary 29, proves the following statement. Hercher's source notation $X_0$ is $X_{\mathrm{known}}$ here:

   ```math
   X_{\mathrm{known}}\ge1536\cdot2^{60}=3\cdot2^{69}
   \quad\Longrightarrow\quad
   u>1.375\cdot10^{11}
   ```

   for every nontrivial positive integer cycle.

2. **Bařina's verified convergence range.** David Bařina, “Improved Verification Limit for the Convergence of the Collatz Conjecture,” *The Journal of Supercomputing* **81** (2025), Article 810, DOI [10.1007/s11227-025-07337-0](https://doi.org/10.1007/s11227-025-07337-0), gives a published computer-assisted proof that every positive integer below

   ```math
   X_{\mathrm{known}}=2^{71}
   ```

   reaches $\{1,2\}$.

The exact source locators and convention checks are recorded in the reviewed [literature matrix](../../archive/manuscripts/manuscript-v2/literature-matrix.md).

## IA-R9.0 — Hercher–Bařina Positive-Cycle Length Bound

**Status: Imported proved theorem combined with imported computer-assisted proved verification.**

Every nontrivial positive integer cycle has odd-member count and total parity length satisfying

```math
u>1.375\cdot10^{11},
```

```math
n
>
u\log_2 3
>
1.375\cdot10^{11}\log_2 3
>
2.179\cdot10^{11}.
```

### Derivation

Bařina's strict verified domain contains Hercher's required threshold because

```math
3\cdot2^{69}<2^{71}.
```

Hence Hercher's Corollary 29 gives $u>1.375\cdot10^{11}$. Positivity gives $D>0$, so $2^n>3^u$ and therefore $n>u\log_2 3$. Finally,

```math
1.375\log_2 3
=
2.179323438\ldots
>
2.179.
```

Combining the inequalities proves the result. $\square$

## Boundary

IA-R9.0 is an externally imported global cycle-length bound. It is not derived from the IA-R7 direct row-floor certificate, the IA-R8 boundary-complexity family, or the internal transfer framework. It does not exclude every nontrivial positive integer cycle; it excludes only cycles at or below the displayed odd-count or total-length thresholds. Any improvement depending on a later verified convergence range requires a new audit of Hercher's exact premise before the numerical conclusion is changed.

## Source Map

| Canonical result | Principal source | Preserved content |
|---|---|---|
| `IA-R9.0` | [CB-R11](../../../cycle-bounds/cycle-bounds-results.md#cb-r11--hercherbarina-combined-lower-bound) | Hercher's odd-member lower bound under the verified-convergence premise, Bařina's published verification supplying that premise, and the positive-$D$ conversion to total parity length |

CB-R10's weaker total-length bound is numerically subsumed by IA-R9.0 and remains in the provenance crosswalk rather than receiving a second IA-R9 code. The source files and [`ia-canonical-results.md`](../../results/ia-canonical-results.md) remain unchanged for side-by-side comparison.
