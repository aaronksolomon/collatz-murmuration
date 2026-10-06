# OTTER12 review of MAPLE02/03 and the mechanical-denominator prior

Status: accepted at the scoped statements below. This is an analytic source
review; no new research computation or external theorem import.

Reviewed main: 116a5b79d3e461643a4fa149777c1e5f324a262f.

| Source | Blob | Inspected content |
|---|---|---|
| MAPLE02/03 | 638e7c6c89a4bb25dd0ad0c686aaebee1dc0bd8d | DG1–DG5, RP1–RP3, MG1–MG4 and strongest-prior reconciliation |
| Canonical constrained-rho-families-results.md | a8370aa361380557c3aa66ec1e34658171b4946f | CRF-F7/F7.1 and CRF-R37 |
| Endpoint-image-results.md | e1a5c59574be58ec8a1d261ba1de956274583805 | EIS-R1.2–R1.4 and proof |
| Knight high-cycle bridge | fbb6648ce17696f9fb5f612410cd187d5e9b133d | Exact reverse-root cancellation and Christoffel reversal/rotation |

## 1. The full mechanical gcd result is already implied by stronger prior

Let h be the upper-Christoffel parity word with one-positions
floor(t n/u), on a positive coprime row in the canonical source domain.
CRF-R37 explicitly supplies both the reverse rotation and


```math
3\rho(h)-\rho(h^R)+D=2^{n-1}.
```


EIS-R1.2–R1.4 prove that every rotation multiplies the numerator by a
unit modulo D, so its gcd with D is unchanged. If c divides both
D and rho(h), it consequently divides rho(h^R), and then the displayed
power of two. Since D is odd, c=1. Hence


```math
\gcd(D,\rho(h))=1.
```


CRF-F7 identifies the zero bridge with this exact high-cycle word; F7.1
already handles imprimitive displayed rows by reduction. The exceptional
D=1 gcd assertion is tautological.

**Disposition for OTTER MD1–MD7:** retain the proof, adjacent-gap monomials
and explicit denominator diagnostic, but retire any suggestion that the full
mechanical gcd/nonintegrality conclusion is a new obstruction relative to
the inspected repository. MAPLE MG-r1 correctly identifies its absorption
by Knight plus rotation-unit invariance. This is a prior correction, not a
refutation of MD.

Neither the Knight argument nor the full mechanical denominator diagnostic
extends merely from zero mantissa inversions to nonconstant heights. MR15's
nearcritical target may have I=0 and varying canonical L.

## 2. The ordered difference system retains the common forcing

On the fixed FR target, use angular ranks and the lifted fields
W_(q+u)=2 W_q and kappa_(q+u)=2 kappa_q. The exact law is


```math
2W_{q+z}=3W_q+\kappa_q.
```


For a fixed angular offset d, subtraction gives


```math
2\Delta_{q+z}=3\Delta_q+\kappa_{q+d}-\kappa_q.
```


If the original states are odd integers, normalize
C_q=2^{-v_q}\Delta_q with v_q=v_2(Delta_q). Then C_q is a positive
odd integer and


```math
2^{B_q}C_{q+z}=3C_q+A_q,\qquad
B_q=1+v_{q+z}-v_q.
```


Unequal endpoint dyadic powers make
A_q=±(2^k−1) and B_q>=1. Equal powers give A_q=B_q=0,
and C_(q+z)=3 C_q. A full lifted traversal winds z octaves, so
sum B_q=u+z=n. These are exact identities for the same paired original
phases, not ordinary Collatz dynamics for the primitive C states.

The complete indexed data reconstruct the original fields:


```math
(2^{d/g}-1)W_q=\sum_{j=0}^{u/g-1}\Delta_{q+jd},
\qquad g=\gcd(d,u).
```


The analogous identity reconstructs kappa from the forcing differences.
Thus retaining the full indexed field retains the original state/height
problem. No theorem here rules out every intermediate representation.

## 3. Difference denominators are controlled at prime-power precision

For a rational legal closed word, let Q be the common reduced odd
denominator of the original states. If kz=d mod u, 1<=k<u, and
m=(kn-d)/u, the iterated recurrence gives


```math
2^m\Delta_q=(3^k-2^m)W_q+K_q,\qquad K_q\in\mathbb Z[1/2].
```


After clearing powers of two, the numerator of W_q is a unit modulo Q.
Adding K_q therefore cannot change the gcd with Q contributed by
3^k−2^m. The exact remaining odd denominator is


```math
Q_{\rm gap}=\frac{Q}{\gcd(Q,3^k-2^m)}.
```


If g=gcd(d,u)=gcd(k,u), raising the two determinant congruences gives


```math
\gcd(D,3^k-2^m)\mid 2^{d/g}-1.
```


In particular d=1 preserves all of Q. This verifies DG4 including prime
powers. It is a denominator diagnostic on rational controls; for a genuine
integer target Q=1 and it adds no obstruction.

## 4. The finite reset summary has the stated auxiliary control

Two equal-height exponent-one reset sources give two zero-forcing steps
in their lifted difference system, hence C_1=3 C_0 and C_2=9 C_0.
The exact five-state auxiliary walk

1 -> 3 -> 9 -> 13 -> 5 -> 1

with (B,A) equal to (0,0),(0,0),(1,-1),(3,1),(4,1) satisfies all
five displayed equations. The stated self-loops at state one give the exact
fixed-row length u and exponent sum n. This validates the control for the
extracted primitive summary.

It does not realize one common original height function, the large reset
cohort, or an original integer Collatz cycle. It is not the same witness as
OAK's rational mechanical control.

The root review accepts DG3/RP2's counting implications conditional on their
stated population and height inputs. The full earlier RV/CM packet chain is
not promoted wholesale. A pair selected for a small actual difference need
not be the adjacent angular pair d=1; those selections must not be combined
without proof.

## Final retained interface

MAPLE's live representation correctly preserves the common-height forcing
and distinguishes a useful finite summary from the complete reconstructive
field. Its source explicitly leaves nonconstant heights and a common-root
selected-corridor capacity theorem open. No selector breakthrough or
correction to MR15/PT was found.

