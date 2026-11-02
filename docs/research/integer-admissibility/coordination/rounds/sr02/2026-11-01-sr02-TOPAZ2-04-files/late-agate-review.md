# Scoped independent review — AGATE2/05 A9 and A10

Date: 2026-11-01. Reviewer: TOPAZ2 internal capacity_audit, a noncoauthor of AGATE2/05. This is analytic review with direct inspection of saved source records and displayed proof arithmetic. No new research code, trajectory replay, 70-head scan, placement comparison, installation or formal checking was executed.

## 1. Exact source cutoff and verdict

| Actual inspected source | Git blob | Reviewed scope |
|---|---|---|
| [AGATE2/05 work](../2026-11-01-sr02-AGATE2-05-work.md) | 49d014685bb486b7b90792ffb9cd2c91a9994700 | Entries1–2, A9/A10 statements, guards and claimed finite consequences |
| [valuation-budget.md](../2026-11-01-sr02-AGATE2-05-files/valuation-budget.md) | 18bbabf9a89e29f6f7b61622ae07f6bb23194401 | Complete A9 proof and one-root certificate |
| [A9 preregistration](../2026-11-01-sr02-AGATE2-05-files/run.md) | b668783cadb6e3de5662ed4426a38fc92009e1c9 | Declared fixed-record and scale comparisons; no execution here |
| [A10 preregistration](../2026-11-01-sr02-AGATE2-05-files/placement-run.md) | c74ad0e247e79bdb66ae4654f37eb7d96e385430 | Distinct source/anchor filters and fixed window interpretation |
| [Saved head summary](../2026-10-31-sr02-AGATE2-03-files/head-summary.csv) | 2e6fa6dcaa0c720aaa8062e1c0f1515f0006ea98 | Actual saved 2111 record and selected supporting rows |
| [AGATE2/01 A1/A2](../2026-10-30-sr02-AGATE2-01-work.md) | 07a8b657874612427028294c6da93d925e78db18 | Source, interval, residue and shallow-time transfer |
| [SRNP](../../../../direct-exclusion/actual-orbit-packing/results/SR01-native-placement-results.md) | 94c51247dee8be2cc1463d585cac57c8612497fb | R2–R4 and R6: scalar bound, E64, low/full sector, proper determinant ceiling |
| [Adopted E64 receipt](../../sr01/2026-10-24-sr01-AGATE1-06-files/peer-gap-receipt.json) | 9472ec3c754365fe9c0eee1031b03d1dbf0d1868 | First five listed roots and adopted finite-cover provenance |
| [TOPAZ2/02 Entry8](../2026-10-31-sr02-TOPAZ2-02-work.md) | a7b5e43f4b8027b44cd950b8b861cb1de642f6a9 | Reused earlier A7 analytic review and separate three-root replay; not repeated |

**ACCEPT A9.1–A9.3 as analytic statements at the stated scope, including the candidate all-sector minimum floor \(m\ge4255\) under the unchanged adopted E64/SRNP and reviewed A7 imports.** The new 2111 certificate was checked below by finite affine proof arithmetic; no native trajectory was executed.

**ACCEPT A10.1–A10.2's analytic guards and its source-dependent filtering interface.** Accept the stated logical consequences of its proposed finite maxima conditionally on those maxima and the uniqueness claim being verified.

**NOT independently certified here:** the complete 70-head scan, exact full-count ceiling 2281, 66 passing A9 records, coincidence of the two 18-source rejection sets, the 48-source list, capacities \((2,2,2,2,3)\), the 38/39 numerical strengthening, or the unique depth-four maximizing window. These are author-reported finite outputs at this cutoff.

The active author's work says its complete static code and receipts are being preserved. Fetches of the source-declared AGATE2/05-files paths for verify_budget.py, verify_placement.py, receipt.json and placement-receipt.json returned not found at this review cutoff. Their pending availability is an evidence boundary, not a defect in the analytic theorem. No claim about their implementation is made.

## 2. A9: the forced even block and return at one state

For one actual head \(U\) of length \(h\), odd count \(a\), numerator \(\rho(U)\), and endpoint \(y\), put \(v=u-a>0\), \(s=\nu_2(y)\). Native execution from the positive integer \(y\) begins with exactly \(s\) even divisions. If the remaining counts fit, the remainder is \(0^sV\) with weight \(v\) and length \(n-h-s\).

The odd source positions in \(V\) are at least \(0,1,\ldots,v-1\), so
\[
\rho(V)\ge\sum_{j=0}^{v-1}3^{v-1-j}2^j=3^v-2^v.
\]
The fixed-head concatenation identity gives
\[
\rho(U0^sV)
=3^v\rho(U)+2^{h+s}\rho(V).
\]
Closing at the same integer \(x\) therefore implies
\[
Dx\ge3^v\rho(U)+2^{h+s}(3^v-2^v).
\]
If \(s+v>n-h\), no completion with those counts is possible. The proof correctly treats that branch separately.

The factor \(2^s\) is required: the odd sources in the remaining word are delayed by the forced initial even block. The all-ones-first symbolic minimizer need not be native at \(y/2^s\); the argument only uses its universal lower envelope. Relative to A7, this is a stronger bound on the same closing numerator, not another budget.

None of this needs \(x\) to be the global minimum. Rotating an actual cycle to an actual anchor \(x\) preserves its length, odd count, native 64-bit head, numerical return and the applicable A9 inequality. It does not preserve a minimum-rooted first-hit assumption, and A9 does not require one.

## 3. The 2111 certificate: checked proof arithmetic

The saved CSV gives \(x=2111\), \(a=43\), endpoint \(37624\), and the quoted head numerator. The displayed word divides into the following eight-bit blocks:

| Block | Odd count | Local affine numerator |
|---|---:|---:|
| 11111100 | 6 | 665 |
| 01111110 | 6 | 1330 |
| 11010111 | 6 | 1229 |
| 00100011 | 3 | 356 |
| 11011111 | 7 | 2903 |
| 01110111 | 6 | 1634 |
| 00101001 | 3 | 212 |
| 11011110 | 6 | 925 |

Each local numerator follows directly from
\(\rho_{j+1}=3^{b_j}\rho_j+b_j2^j\).
Concatenating the eight blocks with
\[
R_{i+1}=3^{a_{i+1}}R_i+2^{8i}\rho_{i+1}
\]
gives total odd count 43 and
\[
\rho(U)=1089840859380399129787.
\]
The endpoint identity is
\[
3^{43}\cdot2111+\rho(U)
=694040299029248170000384
=2^{64}\cdot37624.
\]
Thus the supplied branch word has an ordinary integer endpoint. A first wrong branch from an integer would create an odd numerator over a power of two; every subsequent prescribed branch leaves the numerator odd and increases that denominator. It could not end at an integer. Hence the checked affine certificate is also a proof of native admission, without executing the trajectory.

Now \(37624=8\cdot4703\), so \(s=3\) and \(v=6554\). The counts fit. The adopted scalar ceiling 605 implies \(\eta=D/3^u<1/604\). Since \(v\ge2\), \(1-(2/3)^v>1/2\), giving the contradictory requirement
\[
\frac{2111}{604}>
\frac{\rho(U)+2^{66}}{3^{43}}.
\]
The directly checked difference is
\[
604(\rho(U)+2^{66})-2111\cdot3^{43}
=9880754577975580225007>0.
\]
This is the source's exact one-root certificate. It does not depend on the author's separate full-count ceiling calculation or on a 70-record scan.

The adopted E64 receipt begins \(703,1055,1583,2111,4255\). The first three exclusions have the unchanged TOPAZ2/02 A7 review and separate prior replay. The present certificate removes 2111. In the low sector, SRNP-R4 gives full first hit and E64 membership; in the higher sector \(m>68052\), the new floor is automatic. Thus \(m\ge4255\) retains all first-hit and minimum alternatives. It does not improve the proper-hit floor 68059.

## 4. A10: every attached endpoint is a proper phase

For every positive integer \(z\),
\[
T(z)+1\le(3/2)(z+1).
\]
For \(x\le68052\), \(x+1<2^{17}\). Also
\[
3^{64}=(3^5)^{12}3^4<2^{96}2^7=2^{103},
\]
using \(3^5<2^8\) and \(3^4<2^7\). Therefore
\[
T^{64}(x)+1\le(3/2)^{64}(x+1)<2^{56}.
\]
For the positive integer endpoint \(y\), this implies \(\nu_2(y)\le55\). Its attached odd core is reached after \(64+s\le119\) native steps.

AGATE2/01 A2 lists the five complete proper-time progressions for determinant levels \(0,-1,-2,-3,-4\). Their latest time is
\[
j_{\max}=653+9\cdot1054=10139,
\qquad10456-j_{\max}=317.
\]
Hence every licensed shallow anchor's attached endpoint occurs before return because \(119<317\). At the source, \(119<10456\) gives the same properness directly. No arbitrary phase with less remaining time is imported into this argument.

At a proper phase, least period excludes equality to the global minimum. Global minimality therefore gives the strict odd-core condition \(b(x)>m\). The argument needs both least period and the proper-time guard; the source supplies them.

## 5. Determinant ceiling and source/anchor distinction

SRNP-R6 proves that in the minimum-rooted full-first-hit branch,
\[
\delta_j=665j-1054a_j\le0
\qquad(0<j<10456).
\]
It derives this from the returning suffix and complete determinant-one count list, not from an assumption about all arbitrary tails being first hit.

The saved head and its attached even block add odd count \(a(x)\), length \(64+s(x)\), and determinant
\[
d(x)=665(64+s(x))-1054a(x).
\]

For an actual source minimum, the new proper endpoint has determinant \(d(m)\), so \(d(m)\le0\). The source conditions are therefore
\[
\text{A9 at }m,\qquad b(m)>m,\qquad d(m)\le0.
\]

For an actual shallow anchor at level \(\delta_j=-t\), its proper attached endpoint has determinant \(-t+d(x)\le0\). Thus
\[
\text{A9 at }x,\qquad b(x)>m,\qquad d(x)\le t\le c.
\]
Replacing \(d(x)\le t\) by the weaker \(d(x)\le c\) is valid for an upper-capacity cover of the entire depth-\(c\) strip.

It would be invalid to delete every rejected SOURCE value from arbitrary anchor carriers. In particular, an anchor needs \(b(x)>m\), not \(b(x)>x\), and \(d(x)\le c\), not necessarily \(d(x)\le0\). The authored statements and preregistration preserve this distinction. The unavailable implementation is not certified by this semantic inspection.

## 6. Old E64 transfer and conditional capacity consequences

AGATE2/01 A1/A2 supply the guards needed to identify actual shallow anchors with members of the same E64 set:

- In the low sector, the actual minimum lies in E64 and is therefore at most 67583.
- \(G_{64}=24\) exceeds \(c+2\) for \(0\le c\le4\), so an actual shallow anchor has 64 expanding native prefixes and more than 64 steps before return.
- The actual same-cycle returning suffix gives \(m<x<2^{(c+2)/665}m\).
- The reviewed top guard \(2^{6/665}67583<68052\) places those anchors inside E64's ambient interval.
- The first two native bits are 11, and the actual positive cycle is three-free, giving the required residue conditions.

A10 does not replace any of these source, top or residue guards. Its new attached endpoint need not stay in the E64 interval; only its properness, minimum comparison and determinant ceiling are used.

For every retained source \(m\), the source itself belongs to its filtered window because it passes the stronger source tests. Actual proper anchors are distinct from it and from one another by least period. Therefore a verified maximum source-containing window size \(C_c\) implies at most \(C_c-1\) proper strip visits.

Conditional on the claimed \(C_3=2\), A2's same 39 distinct deadline indices imply at least 38 strict advances. Conditional on the claimed unique three-element depth-four source window at \(m=45055\), a cycle with two proper depth-four visits must use that source and its two other listed anchor values. Neither implication proves a visit exists. Nested deadline bounds constrain the same actual word and are nonadditive.

The listed maxima and uniqueness need their own saved arithmetic evidence and independent verification. This review certifies the logical use of such results, not the currently pending finite outputs.

## 7. Effect on TOPAZ2/04 and final boundary

The candidate floor 4255 strengthens the earlier 2111 floor. TOPAZ2/04's already executed eight-height table remains valid as a conditional table; none of its records or registrations is altered. No new 4255 calibration was performed here.

A9 is accepted as a fixed-row strengthening of the inherited same-root lower envelope using a forced even run. A10's analytic transfer and source-specific predicates are accepted. The complete fixed-record and maximizing-window claims remain separately unreviewed at this source cutoff. There is no canonical adoption, new trajectory enumeration, high-sector E64 transfer or full-row exclusion in this review.

