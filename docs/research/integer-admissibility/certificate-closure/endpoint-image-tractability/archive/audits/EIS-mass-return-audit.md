# EIS Mass/Target Theory-Return Audit

Date: 2026-08-18

Status: completed claim, computation, overlap, proof, and notation audit

Source snapshot:
[`EIS-return-20260818.txt`](./snapshots/EIS-return-20260818.txt), SHA-256
`db0337813f927d879acfdf8a2c4006863d115af8216140d69648989811798512`.

## Disposition Summary

| Return package | Disposition | Canonical home |
|---|---|---|
| Affine positive-mass endpoint coordinate, fixed target residue, collision/gcd equivalence, and component mass circuits | Verified and promoted | `EIS-R6` |
| Fixed-row injectivity of the integer mass and nonzero modular wraps | Verified from the established loss identity and repeated $2$-adic decoding; promoted with the endpoint coordinate | `EIS-R6` |
| Universal dyadic--ternary cell refinement | Verified with a legal-triangle domain repair and promoted | `EIS-R7` |
| Unit-gauge invariance and gcd-orbit classification | Verified; promoted after explicitly proving unit reduction is surjective on every divisor modulus | `EIS-R8` |
| Target-anchored polynomial, one-sign-change structure, fixed-ray real separation, and positive cleared integer | Verified and promoted | `EIS-R9` |
| Near-critical target-specific entropy-loss threshold and cube-overlap deficit | Verified as a sufficient bound, not a biconditional obstruction | `EIS-R10` |
| Exact reconstruction of the two $(13,8)$ collisions | Independently reproduced from the raw CSV; retained as compute support and ledger evidence, not a standalone empirical or theoretical result | `EIS-R7` compute support |
| Independent-hash and injective-code null calculations | Independently reproduced; retained as finite calibration only | Work ledger |
| Bounded component count | Falsified by the sampled $261$-component interval; recorded as a strategy boundary, not a named result | Direction 12 and ledger |
| CRT Helly number | Definition accepted after setting the empty-nonface convention; finite values remain supporting evidence | Glossary, Direction 12, ledger |
| Signed-circuit/OAC containment firewall | Existing `OAC-R13` carry restriction plus the finite $m=1$ examples; no duplicate theorem promotion | Direction 12 and ledger |
| Proper-gcd factor examples | Received attained examples are descriptive, not bounds or asymptotic laws | Work ledger only |
| Endpoint-image nontraction principle | Accepted as a typed mechanism boundary, not a universal impossibility theorem | Direction 12 |

## Independent Exact Checks

The complete collision CSV contains exactly two off-diagonal flat collisions,
both at $(u,z,D)=(13,8,502829)$. Direct evaluation of
$s_+(\Phi(p,q))=2^{u+p-q}3^q/24$ gives

```math
S_+(\{3,11,19\})=124659,
```

and gives mass $627488$ for each large component. Hence each signed wrap is
$627488-124659=D$. The large components differ by

```math
\{1\}
\longleftrightarrow
\{22,30,33,38,46\},
```

with mass $69984$ on each side. This is exactly the $k=4$ instance of
`EIS-R7.1`.

Recalculation from the 22-row exact census gives

```math
\sum\frac{\binom{N_{u,z}}2}{D}=985.069594347447\ldots,
```

two observed unordered collisions, expected independent-map distinct-class
total $215263.44415326475\ldots$, observed total $216243$ among $216245$
profiles,

```math
\sum\frac{N_{u,z}}D=1.4203895464856688\ldots,
```

and independent-injection no-zero probability
$0.16898221740217165\ldots$. These numbers calibrate the finite panel only.

## Proof Repairs And Scope Controls

1. The endpoint/mass formula uses $M>1$ with $M\mid D$; all denominators are
   units because $D$ is coprime to $6$.
2. The fixed-row injectivity theorem is not a new compression theorem.
   $S_+$ reconstructs $\rho$, which reconstructs every one-bit position.
3. `EIS-R7` proves an equality of positive cell-set masses. It does not prove
   that both supports occur as skew components in every legal interval, that
   the rewrite system is confluent, or that its moves generate all mass
   equalities.
4. The unit-gauge orbit theorem permits arbitrary relabeling only within a
   profile's fixed gcd orbit. It cannot move a profile between coverage
   divisors or into/out of zero.
5. The anchored polynomial has one positive real root only for nonempty
   $I$; the empty ideal is never a closure witness and is excluded in
   `EIS-R9`.
6. The fixed-ray cleared integer is made explicit as
   $-s^{\deg A_I}A_I(q/s)$. Positivity and divisibility are proved; no
   useful upper bound by $D$ is claimed.
7. The exponent condition $\eta<c_*$ is sufficient for eventual exclusion
   from the displayed hit bound. An estimate with $\eta\ge c_*$ is merely
   inconclusive at that resolution.
8. The two exact $m=1$ signed wraps do not satisfy the one-sided containment
   premise of OAC descent; `OAC-R13` separately excludes a legal exact unit
   carry on the cycle-facing first-crossing branch.
9. The sampled component maximum $261$ falsifies bounded component count as
   a row-uniform simplification but supplies no growth law.
10. The exact panel's minimal nonfaces have orders one or two only. This does
    not establish a bounded CRT Helly theorem.

## Symbol Reconciliation

| Received notation | Canonical disposition |
|---|---|
| $S_+(A)$ | Existing canonical normalized positive mass; retained |
| $\kappa_M$ | Retained as the typed endpoint-mass multiplier |
| $\tau_M$ | Replaced by $\operatorname{Tgt}_{S_+}(M)$ to avoid the established GES threshold family $\tau_M(h)$ |
| $\mathscr S_{u,z}$ | Not promoted; use the descriptive set $\{S_+(I):I\in\mathcal J_{u,z}\}$ when needed |
| $h_{\mathrm{CRT}}(u,z)$ | Retained with $\max\varnothing:=0$ |
| $A_I(Y)$ | Retained for the target-anchored legal polynomial; distinct from profile-indexed Apéry polynomials $A_L$ |
| $\operatorname{AnchInt}_{a,b}(I)$ | Added as the typed positive cleared anchored integer; avoids collision with `RayInt` for generic signed polynomials |
| $\operatorname{ncsupp}$ and $\operatorname{Circ}^{\mathrm{red}}$ | Not promoted; no canonical normal form or quotient has been proved |
| $\operatorname{codim}_D^*$ | Not promoted; the sampled proper-gcd statistic has no theorem-level use |

No state packet was edited. The material strategy change is preserved in the
2026-08-18 reset snapshot and activated as IA Direction 12.
