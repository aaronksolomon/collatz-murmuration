# Independent review of the NFI1 same-pair divisor and square criterion

Reviewer: internal support `/root/arithmetic_routes`, supporting ORCA15. Date: 2026-10-19 UTC. **Disposition: ACCEPT of the corrected exact-pair criterion within its fixed-outside, labeled native/history carrier.** No mathematical correction is required. The reviewer did not construct this specialization. The review retains its classification as a dependent AOP-R56 completion criterion, not an attainment theorem or a union exclusion.

## 1. Exact source and governing wording

Reviewed corrected source: `support03/product_geometry_nfi1_exact_pair_attempt_corrected.md`, 7,915 bytes, SHA-256 `c17ad892e440050ff4e033fa1cb54b9f2cd045900747419c33a73217cf9aed15`.

The unchanged predecessor is `support03/product_geometry_nfi1_exact_pair_attempt.md`, 7,916 bytes, SHA-256 `015844454ed6c32b6bad45d14e9a1498175d39a26a424b0e8ac6dfc1ac0ce52c`. The sole governing wording change is “a positive local root” to “a ternary local root,” as recorded in `product_geometry_nfi1_pair_scope_delta.md`. A ternary local root has no real positivity assertion. Neither source proves a positive-real pair root.

The NFI1 premise is independently accepted in `arithmetic_routes_nfi1_review.md`, for the exact theorem prefix preserved by its mechanical successor. Historical review-pending statements in the frozen pair note are superseded only by these separate receipts, not by an author relabeling.

## 2. The reduced coefficient and the exact algebraic criterion

All frozen outside starts and terminals are ordinary positive odd three-units. Their reduced terminal/start ratio \(A_o/B_o\) therefore has positive coprime odd three-unit numerator and denominator. The same-current free pair has positive even sum \(S\). Fixing this sum preserves its exponent-group total and exact moment, since the common moment coefficient is nonzero.

For a candidate pair \((r,S-r)\) of product \(P\), the product equation is exactly

```math
A_o(9P+3S+1)=2^{2e}B_oP,
\qquad
D_oP=A_o(3S+1),
\qquad D_o=2^{2e}B_o-9A_o.
```

The integer \(D_o\) is odd and a three-unit. Positivity of both sources requires \(D_o>0\). Also

```math
\gcd(D_o,A_o)=\gcd(2^{2e}B_o,A_o)=1,
```

because \(A_o\) is odd and \(\gcd(A_o,B_o)=1\). Thus an ordinary pair necessarily has \(D_o\mid3S+1\). Conversely, that divisor condition with \(D_o>0\) makes \(P_*=A_o(3S+1)/D_o\) a positive integer, and the only algebraic candidate values of \(r\) are

```math
\Delta=S^2-4P_*,\qquad
r_\pm=(S\pm\sqrt\Delta)/2.
```

An integer pair exists algebraically if and only if \(\Delta\ge0\) is an integer square and the root parity matches \(S\). In this source the parity condition is automatic: \(S\) is even and \(\Delta\) is divisible by four, so an integer square root is even. Since \(P_*>0\), nonnegative \(\Delta\) is strictly less than \(S^2\); both resulting real roots are positive. Oddness is still safely included in the labeled native test. In fact \(P_*\) is odd here, so integral roots of even sum already have odd parity.

The repeated-root case \(\Delta=0\) is correctly retained algebraically and then subjected to the two original labeled classes. The immediate rejection when \(D_o>3S+1\) is valid. Divisibility alone does not imply a nonnegative square or passage through the native/physical interval.

## 3. Necessity and sufficiency on the declared same-assignment carrier

The period \(d=2^{e+1}Q\) preserves exactly the original outgoing valuation, PIN depth and finer future cylinder. Once \(r\equiv x_i\pmod d\), the fixed sum gives \(S-r\equiv x_j\pmod d\). Multiplying the period by \(3^m\) is not necessary for exact product: equality supplies the product congruence without imposing an extra coordinatewise residue.

Each declared history value is affine with positive slope in its own center source. Hence the strict original basin and phase-cap constraints on both centers' histories produce an explicit open interval intersection for \(r\); the second source is \(S-r\). Intersecting with the optional strict NFI1 source-error box gives the stated \(\mathcal I\). The old NFI1 pair belongs to it before imposing product. Real interval membership alone supplies no residue or integrality assertion.

The source's three-condition test is consequently both necessary and sufficient for this fixed-outside repair: the positive divisor condition, a nonnegative integer-square discriminant, and one correctly labeled root in \(\mathcal I\) with the residue modulo \(d\). The second source then passes its own residue, and all declared histories are ordinary and physically admitted. There are at most two labeled candidate values; no enumeration or actual successful candidate is asserted.

The two editable centers are outside the frozen interval \(J\). Their declared histories therefore have no phase-zero occurrence. All previously paid occurrence-root bounds stay attached to unchanged centers. The actual root and its prescribed first-loss behavior are unchanged. Histories from different centers still are not identified with each other; any accidental old agreement or indexed join is not a newly guaranteed shared attachment.

R53 also survives on the same repaired vector. Its total signed displacement is unchanged. Removing at most two more coordinates from NFI1's untouched endpoint set leaves at least \(u-f-9\ge5f-3\ge12\) endpoints, each of displacement at least \(3QR\). The already proved lower bound on \(R\) makes their total absolute displacement exceed \(240Q\), while the signed sum remains at most \(6Q\). The \(39/41\) compensation ratio and the same common-box coefficient therefore remain valid. This is a same-vector argument, not a transfer from another favorable pair.

If an exact repair passes these conditions inside the paid box, the exact convex identity supplies the necessary inequalities for its actual remainder. That implication is correctly conditional on successful exact completion.

## 4. The unresolved implication is correctly isolated

The formula for the old product residual, PAIR1.6, has a three-unit denominator. Its finite product precision yields only PAIR1.7. Since \(D_o\) is a three-unit, these ternary congruences do not imply the ordinary divisor condition at the primes of \(D_o\), the discriminant square, or the labeled interval admission. The guaranteed transverse pair has a ternary parameter root by the unit derivative, with no accompanying positive-real or ordinary exact-root theorem.

NFI1's necessary first-variation interval does not prove the ordinary cancellation or square conditions. Conversely, no uniform reduced-coefficient lower bound is provided that would reject every NFI1 outside. The criterion remains the same-current specialization of AOP-R56 and exposes the exact two-source debt; it adds no independent scalar, no pair-attainment theorem, and no exclusion after changing outside histories or freeing more coordinates.

The review was analytic. Source and document verification supplied the only executed checks; no numerical research, trajectory generation, symbolic computation, Lean/Lake check, installation or remote publication occurred.
