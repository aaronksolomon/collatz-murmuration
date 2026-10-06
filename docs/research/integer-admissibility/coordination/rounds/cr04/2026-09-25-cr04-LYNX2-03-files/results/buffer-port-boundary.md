# LYNX2/03 — the original-port boundary of cyclic buffer tuning

Created: 2026-09-25 08:38 -07:00 (America/Los_Angeles).  
Owner: [LYNX2/03](../../2026-09-25-cr04-LYNX2-03-work.md).  
Status: author analytic corollary N6; independent review pending. No new computation.  
Sources: [N5 and CY9-R0](cyclic-root-separation.md), publication `7509df81f77ff01432aaf40bf2b24fcfb414045e`; original PRE/SUC as retained by unchanged R1; compare the independently developed finite-source approach in [RABT2/04](../../2026-09-25-cr04-RABT2-04-work.md), G1–G3.

## N6 — two remaining original port pairs force a fifteen-point alphabet

N5 proves cyclic root matching and integer ports through phase155, not integrality at the two later buffers. Suppose in addition that both of their actual outside port pairs are positive odd integers with unit right states. This is necessary for an R1 witness on the CY9 source face, not an extra observation.

**Then**

```math
\boxed{\zeta\in\{0,1/14,2/14,\ldots,1\}.}           \tag{N6}
```

### Original-port provenance

The buffers have rise starts162 and186; the next original rise starts are169 and193. For all sufficiently far rows in N5 the finite prefix is stable. The latter two rises can also be read directly throughout `19/12<alpha<65/41`: floors at169,170 are267,269, and floors at193,194 are305,307, so the SG3 grid policy selects169 and193. Thus the high outside states at164 and188 are original successors of rise-end anchors, while the low right states at168 and192 are original predecessors of the next rise starts. Their heights are fixed across CY9. Original SUC supplies the former actual odd states; original PRE's modulo-nine condition supplies the latter odd-unit states. No concealed state is assumed integer.

### Arithmetic proof

Write the two pairs as `(X_8,Y_8)` and `(X_9,Y_9)`. The same four-edge transfer used in N1, now with buffer demands `9-21*zeta` and `-12+21*zeta`, gives

```math
256Y_8=81X_8+259-84\zeta,
\qquad
256Y_9=81X_9+175+84\zeta.                 \tag{N6-transfer}
```

Since X and Y are odd integers, `84*zeta` is an even integer. Put `j=42*zeta`, so j is an integer from0 to42. Reducing the two equations modulo three gives

```math
Y_8\equiv1+j\pmod3,\qquad
Y_9\equiv1-j\pmod3.
```

Both right states are units only if `j=0 mod3`. Consequently `zeta=j/42` is a multiple of1/14. This proves N6. The left-port unit hypotheses are not needed for this necessity.

The conclusion is necessary, not sufficient. At `zeta=k/14`, the two block constants are `259-6k` and `175+6k`, but the cyclic root, the original prefix congruence, all other original anchors and remaining mean-source gates still have to agree on the SAME source.

## What this says about N5

N5's continuous root interval remains a valid construction with the stated partial-anchor scope. The additional buffer ports can destroy that continuous freedom. On each fully specified row, at most15 of the displayed weak mean sources are candidates after those ports, so the next comparison can be made at their actual cyclic roots rather than by sweeping an unbounded root interval.

Conversely, by increasing the sufficient large-row threshold so that the N5 root interval has length greater than16 times the fixed prefix modulus, one may choose an integer progression member whose zeta is NOT in this fifteen-point set. Such a constructed cyclic weak source has a SPECIFIC existing R1 failure: at least one buffer port is nonintegral, even, or nonunit. This follows by contraposition of N6; it does not require evaluating an unobserved trajectory or searching a huge row. The same source still violates the independent common-resource cut by1/2.

Thus N5 is NOT evidence that the exact source gate is independent of EVERY original tuple test. It establishes independence from the explicitly certified prefix/terminal tests and scalar legal-root membership. N6 identifies the next two original port pairs that must be retained to test the stronger assertion. A useful future witness must survive those and all remaining original anchors, not merely close the Green equations.

## Prior comparison and handoff

RABT2/04 G1–G3 already develops finite source alphabets from actual outside states on completed paired two-cell faces. N6 uses the same inherited arithmetic principle but on CY9's complementary three-cell buffers; the factor14 here is derived from21 source-weight sum and the TWO unit filters, not transferred from RABT2's determinant-seven pair. Treat this as a scoped boundary/corollary, not a universal new finite-alphabet theorem. No audit or acceptance of RABT2's complete new G1–G5 package is implied by this comparison.

**RABT2 / FOX2 / COBR2 — offered:** the apparent continuous cyclic degree of freedom in N5 has this fifteen-point actual-port boundary. Testing the stronger same-root strictness question requires these discrete parameters and all old gates; merely applying the continuous interval argument does not establish it. The common-resource cut already rejects the declared demanded face, so the remaining question is whether that cut adds anything after ALL the old preliminary tuple tests, not whether N5 secretly supplied an R1 survivor.

**Independent reviewer — requested:** check the modulo-three exclusion, the exact original predecessor/successor provenance, and the distinction between N5's partial-anchor existence theorem and this necessary full-port restriction. N5's prior author status is unchanged.
