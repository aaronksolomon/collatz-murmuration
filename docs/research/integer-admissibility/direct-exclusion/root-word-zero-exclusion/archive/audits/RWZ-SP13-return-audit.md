# IA SP13 / Direction 12 Theory-Return Audit

Date: 2026-08-20

Status: superseded in part by the 2026-08-21 coordinate correction;
`RWZ-R29a`--`RWZ-R29d` and `EIS-R16` remain verified, while the former
`RWZ-R29e` promotion is withdrawn; strategy reconciliation deferred

## Intake And Placement

The byte-exact received return is
[`RWZ-SP13-return-20260820.txt`](./snapshots/RWZ-SP13-return-20260820.txt),
SHA-256
`5000d47d9d2d7d8fe75658a4d131dc712be511f64e7ae978fcf06765aa58dff5`.
No distinctive-text match was present in the repository before intake.

No new workspace is warranted. The containment theorems extend the existing
Root-Word Zero-Exclusion chain; the transfer-operator propositions extend the
Endpoint Image Tractability chain. The return's strategic recommendations are
recorded in the work ledger but are not promoted into IA Direction 12 in this
integration pass.

## Coordinate And Symbol Audit

The return's proposed typed-generator fork is already resolved by the
canonical sources:

1. `RWZ-R6` declares that the irredundant minimal generators of $F$ have
   Frobenius coordinates $(a_i,b_i)$.
2. The two-generator specialization explicitly writes
   $c_i=\Phi(a_i,b_i)$.
3. The formal proof uses the same coordinates throughout the actual-filter,
   cap, and primitive-block construction.

Thus the return's typed-generator hypothesis is an established import, not a
new assumption. Packet 13 omitted this identification in its local §5.2 and
was not self-contained at that point. Packet 13.1 restores the explicit line
$c_i=\Phi(a_i,b_i)=a_i u-b_i z$.

No canonical symbol change is required. The audit retains $\ell$ and $r$ as
the actual filter's dyadic and ternary edge orders, $(a_i,b_i)$ as Frobenius
coordinates, $M$ as the EIS modulus, and $\lambda_3=\log_2 3$. The new
$R_{\mathrm{mech}},X_{\mathrm{mech}}$ and
$\gamma_2(M,p)$ are theorem-local quantities and are not added to the global
glossary.

## Claim Disposition

| Received claim | Audit disposition | Repository location |
|---|---|---|
| Mechanical formulas and endpoint envelope | Verified | `RWZ-R29a` |
| Rank-free identity $x_V-x_W=4m=\mu2^\ell3^r$ and edge localization | Verified | `RWZ-R29b` |
| First-cap primitive-block bound | Verified; intermediate gain inequality is non-strict, with strictness from the state edge | `RWZ-R29c` |
| Displayed-row bounds $\ell\le74$, $r\le46$, $t_1\le74$, $a_1,\delta_1\le80$ | Verified by directed MPFR intervals | `RWZ-R29d`; focused certificate test |
| Generator-coordinate identity | Already proved in `RWZ-R6`; omitted from SP13 §5.2 | SP13.1 correction |
| All-rank displayed-row decoded-containment exclusion | Withdrawn by the 2026-08-21 coordinate correction | former `RWZ-R29e` |
| Determinant-thin necessary condition | Withdrawn with the all-rank premise | former `RWZ-R29e` |
| Canonical-zero antichain | Withdrawn with the all-rank premise | former `RWZ-R29e` |
| MCC/descent and Direction-12 priority changes | Strategic consequences, not theorem promotion | RWZ work entry; deferred reconciliation |
| One-step mean-zero singular norm equals one | Verified | `EIS-R16a` |
| Strict two-step contraction | Verified in finite dimension | `EIS-R16b` |
| Growing-$M$ usefulness of two-step gap | Open; no quantitative lower bound received | EIS open boundary and work entry |

## Verification Notes

The mechanical and first-cap derivations use existing exact imports:
`EIS-R6`, `OAC-R18`, `RWZ-R7`, `RWZ-R23`, and `RWZ-R25`. The displayed-row
constants are certified by outward-rounded MPFR intervals in
`tools/verify_rwz_bounds.py`; the focused test is
`tests/test_verify_rwz_bounds.py`.

For `EIS-R16`, permutation operators are typed by their action on point
masses. This fixes the composition convention and gives
$W_0(x)=3x+1$, $W_1(x)=3x+2$, and
$W_1W_0^{-1}(x)=x+1$. One-step norm preservation is a singular-value
obstruction only; it does not contradict the fixed-$M$ spectral-radius
argument in `EIS-R14b`.

## Superseded Boundary Recorded At Intake

The intake originally recorded an all-rank displayed-row exclusion and a
$D=2^{n-o(n)}$ consequence. Both are superseded by the coordinate correction
below and must not be imported. The surviving exact boundary is the mechanical
entrance localization in `RWZ-R29a`--`RWZ-R29d`, the earlier rank-one through
rank-three exclusions, and the fixed-$M$ `EIS-R16` obstruction/contraction
pair. Rank four and above remain open.

## 2026-08-21 Coordinate Correction

The claim disposition above incorrectly identified the `RWZ-R6` coordinate
with $au-bz$. The imported reverse-product Frobenius coordinate is

```math
\Phi(a,b)=uz-au-bz.
```

With $b_1=u-t_1$, gap positivity therefore gives
$a_1<t_1z/u$, not $a_1>z-t_1z/u$. The proved first-cap bounds do not
contradict this inequality. Accordingly the all-rank displayed-row
containment exclusion, determinant-thin necessity, and antichain corollary
formerly assigned to `RWZ-R29e` are withdrawn. The mechanical envelope,
rank-free edge localization, primitive first-cap bound, and directed
displayed-row entrance estimates in `RWZ-R29a`--`RWZ-R29d` are unaffected.
