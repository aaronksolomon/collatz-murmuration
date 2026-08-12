# Actual-Orbit Packing Proof Audit

Date: 2026-08-11

Status: completed claim-level audit of the first frozen-Packet-12 return

## Claim Disposition

| Received claim | Status | Disposition |
|---|---|---|
| Positive-gap count equals the number of local minima | proved | `AOP-R1.1` |
| Every nontrivial positive cycle has at least $92$ local minima | imported proved | `AOP-R1.2`, from Hercher Theorem 23 |
| June 2026 Hercher corrigendum | verified after the initial audit | publisher-linked correction repairs Theorem 21's proof; corrected record supports Theorem 23 |
| Odd-state product and distinct-integer packing bound | proved | `AOP-R2` |
| Local-minimum excursion product and rank packing bound | proved | `AOP-R3` |
| Closest-row and ground-rung numerical consequences | proved conditional on the displayed imports | `AOP-R4`; parity slightly sharpens the received formulas |
| Exact valuation-class packing envelope | proved | `AOP-R5` |
| Discrete-concave water-filling solution or exclusion region | conjectural | work ledger only |
| Excursion-row chain equation and sign/order equivalence | proved | `AOP-R6` |
| Excursion cancellation-rigidity theorem | conjectural | work ledger only |
| Whole-language affine trace identity | proved | `AOP-R7` |
| Trace decomposition supplies a new coercive sign or valuation | open | not claimed |
| Strategic ranking of future routes | strategy | preserved in snapshot/work only |

## Checks

The proofs of `AOP-R2` and `AOP-R3` use the exact product identity, distinct
odd-state packing, $\log(1+y)<y$, and Jensen's inequality on each centered
unit interval for the convex function $t\mapsto(x_{\min}+2t)^{-1}$.

For `AOP-R5`, an odd state with $v_2(x+1)=j$ lies in the exact class
$2^j-1\pmod{2^{j+1}}$. Along an odd run of length $K$, the valuations are
$K,K-1,\ldots,1$, so the valuation counts are nonincreasing and sum to $u$.

For `AOP-R6`, direct iteration gives

```math
T_1^K(x)+1=\left(\frac32\right)^K(x+1),
```

and division by the following $K^{\mathrm{even}}$ powers of two gives the
displayed excursion equation. Distinct odd local minima make its sign test
strict.

For `AOP-R7`, each coefficient term in the matrix expansion is a permutation
matrix of a length-$n$ affine word modulo $D$. On weight $u$, its linear part
is $3^u2^{-n}=1$ modulo $D$, so its trace is $D$ for zero translation and
$0$ otherwise.

Exact rational evaluation gives

```math
2^{70}\left[\left(\frac{1915}{48}\right)^2-1\right]
=\frac{16901464934340920904515584}{9}
=1.8779405482601023227\ldots\times10^{24},
```

```math
2^{70}\left[\left(\frac{1915}{48}\right)^6-1\right]
=\frac{3470503368458395401957646903803904}{729}
=4.7606356220279772317\ldots\times10^{30}.
```

Multiplication of the latter exact rational by $\log_2 3$ gives
$7.5454289405116796696\ldots\times10^{30}$, confirming that every displayed
decimal in `AOP-R4.3`--`AOP-R4.5` is rounded downward. No numerical search or
empirical extrapolation is used.

## Correction Boundary

The response predates the cyclic-cokernel repair. Its broad phrase “another
additive congruence” is interpreted only for transfer-compatible additive
observables. The promoted actual-orbit statements do not rely on that phrase:
they use absolute integer spacing, order, valuation classes, or an exact trace
of the existing zero fiber.

## Source-Record Addendum — 2026-08-11

The journal page was rechecked after receipt of the corrected follow-up and
now links a corrigendum dated June 14, 2026. The two-page correction identifies
an erroneous inequality derivation in Theorem 21 and replaces it with a
convexity argument. The original audit's statement that no corrigendum was
found is superseded by this addendum. The correction does not weaken the
imported no-$m$-cycle conclusion for $m\le91$.
