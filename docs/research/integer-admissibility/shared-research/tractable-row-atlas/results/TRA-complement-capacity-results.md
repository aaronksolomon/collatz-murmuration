# Closure-complement capacity and the all-row singleton horizon

Date: 2026-10-05. Status: reviewed analytic result, TRA-S140.
This file follows the [results standard](../../../../results-file-standard.md).
It extends [TRA-S135–S139](TRA-all-row-structure-results.md).

## Common Result Context

Let an actual positive integer odd-state cycle have least period $u$, positive
integer exponents $e_i$, total exponent $n$, surplus $z=n-u\ge0$ and
$D=2^n-3^u>0$. The type at a phase is its next $k$ exponents,
$1\le k<u$, with surplus $h_\tau$ and multiplicity $m_\tau$.
All occurrences are in this same physical least-period integer cycle.

## TRA-S140 — Exact complement-span multiplicity bound

**Status: Proved. Bound Result.** For a type $\tau$ of length $k$,

```math
m_\tau\le1+\left\lfloor
 \frac{(2^{z-h_\tau}-1)(3^{u-k-1}-2^{u-k-1})}{D}
 \right\rfloor.
\tag{TRA-S140.1}
```

Consequently the number of distinct cyclic length-$k$ types obeys

```math
p_e(k)\ge\left\lceil\frac{u}
 {1+\lfloor(2^z-1)(3^{u-k-1}-2^{u-k-1})/D\rfloor}\right\rceil.
\tag{TRA-S140.2}
```

Under $n<2u$ and the imported
[CC-R11](../../../../cycle-bounds/cycle-bounds-results.md), every proper integer
$k$ satisfying

```math
k>\log_3(3/2)u+13.3\log_3n+\log_3(1000/3)
\tag{TRA-S140.3}
```

has $m_\tau=1$ for every type and $p_e(k)=u$.
The horizon is proper on the admitted nontrivial target floor supplied by
[CB-R11](../../../../cycle-bounds/cycle-bounds-results.md).

**Proof.** Let the common type exponent sum be $E=k+h_\tau$. Its complementary
blocks have length $r=u-k$ and surplus $s=z-h_\tau$. Their numerators range
between
$C_{\min}=3^r-2^r$ and
$C_{\max}=3^{r-1}+2^s(2\,3^{r-1}-2^r)$.
Indeed the minimum puts all surplus in the final exponent, invisible to all
proper prefixes, while the maximum puts it in the first exponent.
Their exact span is $2(2^s-1)(3^{r-1}-2^{r-1})$.
For two occurrences of the same type,
$2^E\Delta Y=3^k\Delta X$; oddness makes
$\Delta X$ a nonzero multiple of $2^{E+1}$.
The complement relation gives $\Delta\bar C=(D/2^E)\Delta X$,
a nonzero multiple of $2D$. Distinctness uses least period. Packing points
at spacing $2D$ in that exact span proves TRA-S140.1.
Sum type multiplicities and use $h_\tau\ge0$ for TRA-S140.2.
Finally,

```math
\frac{(2^z-1)(3^{u-k-1}-2^{u-k-1})}{D}
 <\frac{1000}{3}n^{13.3}3^{\log_3(3/2)u-k},
\tag{TRA-S140.4}
```

so TRA-S140.3 makes the capacity one. At the retained target period floor
the linear gap to $u$ dominates the logarithmic term; with $n<2u$ it grows
thereafter. $\square$

## Open Boundary

This is a sufficient uniform singleton horizon, not a prohibition of earlier
actual uniqueness. Type-specific capacities may become one earlier. Factor
uniqueness does not force common numerator content, prime reuse or violation
of a gcd budget. Static residue models and rational cyclic profiles do not
supply the actual odd-integer spacing used in the proof.

## Source Map

FALC11/01 CCP1–3 is independently accepted in
[RAVN10/01 Entry 9](../../../coordination/rounds/cr11/2026-10-04-cr11-RAVN10-01-work.md#entry-9--independent-ccp-audit-universal-closure-uniqueness-horizon).
PUMA SCL4–5 is independently accepted in
[FALC11/02 M1](../../../coordination/rounds/cr11/2026-10-04-cr11-FALC11-02-work.md#m1--independent-audit-of-puma-scl4scl5)
and LYNX10/08. The exact lower endpoint/span strengthens the older positive
block envelope; coarser closure-capacity derivations remain provenance.
LGP's earlier type-dependent population claims and unselected neighboring
extensions are not promoted by this entry.
