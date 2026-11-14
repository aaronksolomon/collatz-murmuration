# Independent review — connector capacity and two episode boundaries

Date: 2026-11-14 UTC. Reviewer: the scoped internal `prior_audit` helper under JASPER3, with no reserved SR03 identity. Material authorship of the reviewed connector capacities and boundary identity belongs to the parent; this reviewer supplied the earlier prior comparison, not these derivations.

## Reviewed object and disposition

I read the actual local JASPER3/02 §§5–6 and, following the parent's explicit extension of scope, the replacement §7 headed **A joint identity retaining both episode boundaries**. The parent supplied whole-work SHA-256 `fd2f43ef72afc2a41144d3059f77f9f55bef77b2d7bf70df11a6f58b0095ac17` for that checkpoint; this receipt identifies the reviewed section text and formulas rather than asserting an independently computed file hash. The earlier unresolved §7 was not used.

**Disposition: ACCEPTED at the stated necessary-condition scope.** I find no mathematical defect in J32.10–J32.20. The native residues, finite interval capacities, separate incoming/outgoing accounting, hand arithmetic, and canonical transfer agree. No computation of source populations, trajectories, words, or certificates was performed. During this review, only this owned receipt was edited.

| Claim | Disposition | Essential qualification |
|---|---|---|
| J32.10: \(W_b=L_b-B_b\) | Accepted | The exception belongs to the outgoing high block and removes exactly one terminal window per sufficiently long exceptional low episode. |
| J32.11: \(W_b<C_b(m)\) | Accepted | An exact-arithmetic upper bound with a conservative remainder, not an exact candidate cardinality or an optimal capacity. |
| J32.12 and the intermediate \(h\ge1010\) | Accepted | One actual cycle and its actual minimum; no isolated-high assumption is imposed globally. |
| J32.14: \(E_r<H_r(m)\) | Accepted | \(E_r\) selects incoming singleton-high blocks. Its native entrance is the previous low state, not an independently selected low-word source. |
| J32.16–J32.18 | Accepted | Both flags remain distinct; only their cyclic totals are equated. |
| J32.19: \(h\ge1240\), \(m\le c\le895675\) | Accepted | All fixed-row hypotheses and the adopted SRBC canonical resource remain required. |
| J32.20 and its before/after conditions | Accepted | Necessary restrictions conditional on \(h=1240\), not an attained cyclic arrangement. |
| Novelty and exclusion scope | Restricted as already stated by the author | This sharpens displayed projections of prior native/closure constraints. It is not a new conserved resource, full-prior separation, or whole-row exclusion. |

The target already has \(0<h<u\): the adopted high-count lower bound gives the first inequality, while its actual minimum is a low state. Thus maximal cyclic low and high episodes are well defined. The proof uses \(b\ge1\), \(r\ge1\), and \(p\ge2\) in their stated roles.

## 1. The outgoing connector capacity

Put \(a=(4m-1)/3\) and \(d=(16m-5)/9\). I independently checked the three regions of the endpoint table.

Below \(a\), a permitted next odd state has valuation one and is low. At or above \(a\), valuation two gives a direct low successor and is exactly the class \(y\equiv1\pmod8\). The other permitted case has first exponent one, hence high state \(z=(3y+1)/2\). Returning immediately to a low state then gives precisely the two connector formulas from /01:

\[
f(z)=(9y+5)/8\quad(a\le y<d),\qquad
f(z)=(9y+5)/16\quad(d\le y<2m).
\]

The exact valuations of \(9y+5\) are respectively three and four. They give the classes \(11\pmod{16}\) and \(19\pmod{32}\), each of which also forces the first exponent to be one. The corresponding connector exponent pairs are \((1,2)\) and \((1,3)\). Larger second valuations would fall below the minimum; the wrong smaller valuation does not return to the low band in the given region.

The threshold conventions are correct. The direct exponent-two branch at \(a\) may return exactly to \(m\). At \(d\), the division by eight would give \(2m\), which is high and excluded; division by sixteen gives \(m\), which is low and allowed. Assigning equality to the right interval is therefore necessary.

For a fixed all-low word, the odd-terminal modulus is \(2^{E+1}\), and its endpoint step is \(Q=2\cdot3^b\). One endpoint class modulo \(2^j\) fixes one index class modulo \(2^{j-1}\). Removing the one source class divisible by three leaves two CRT classes modulo \(3\cdot2^{j-1}\). Therefore the index densities are exactly those displayed:

\[
\frac13,\qquad
\frac16+\frac1{12}=\frac14,\qquad
\frac16+\frac1{24}=\frac5{24}.
\]

The alternatives in each upper region are disjoint. On a half-open real index interval each individual CRT progression has count strictly below its length density plus one. This gives errors below two, four, and four for the respective pieces. The at most \(b+1\) disjoint image intervals acquire at most two extra pieces after the cuts at \(a,d\); gaps or threshold coincidences only reduce the count. Thus the common error below \(4(b+3)\) is valid, including all endpoint cases.

The weighted interval lengths give

\[
\frac{m-1}{9}+\frac{4m-2}{36}+\frac{5(2m+5)}{216}
=\frac{58m-11}{216}.
\]

Dividing by \(Q\) proves the stated \(C_b\). This counts actual window starts by inclusion in eligible native progressions; it does not require every eligible progression point to extend to a full cycle.

For a low episode of length \(\ell_i\), the number of all-low \(b\)-transition windows is \((\ell_i-b)_+\). If the following high block has length at least two, exactly its last such window fails the connector property, provided \(\ell_i\ge b+1\). This verifies J32.10. The identity

\[
L_b=u-(b+1)h+bA+D_b^{ep}
\]

and \(B_b\le B\le A\) then give J32.12 with the stated sign. At \(b=5\), the displayed \(C_5(915263)=537+72363/104976<538\) is correct, and dropping the nonnegative terms gives \(h\ge1010\).

## 2. The incoming singleton-high prefix capacity

The two images of \(\Psi_m\) are the stated half-open intervals

\[
[(6m+1)/4,2m),\qquad [m,(18m+5)/16).
\]

Their gap has length \((6m-1)/16>0\), so \(\Psi_m\) is injective. The partition for \(r-1\) further low transitions has at most \(r-1\) internal cuts. Restricting it to these two intervals gives at most \(r+1\) nonempty cells. Each cell has one fixed whole-path exponent word; both connector branches and every low branch are increasing on that cell. Their final images remain half-open intervals and disjoint, because the common iterate of \(F_m\) is injective.

The whole path has **\(r+1\) odd transitions**, namely two connector transitions and \(r-1\) low transitions. Its final oddness gives modulus \(2^{E+1}\), so increasing the native entrance by that modulus increases its terminal odd state by **\(2\cdot3^{r+1}\)**. This includes the high intermediate state correctly. Its presence does not affect the affine progression identity.

I also checked the shared-phase discrepancy on which this application relies. After one CRT translation the upper and lower terminal patterns are respectively

\[
\{1,2,5,7,10,11\}\pmod{12},\qquad
\{1,5,7,11\}\pmod{12}.
\]

Their centered counting functions have the stated ranges, and their difference is at most \(2/3\), including the values and right-hand jumps at the integers. Hence a crossing cell has error strictly below \(7/3\), and \(C\) disjoint final cells have error below \(2C+1/3\). At most one final image can cross \(a\). This argument depends on the common endpoint step and disjoint images, not on every earlier state being low.

Using \(C\le r+1\) therefore gives the stated remainder \(2r+7/3\), with leading term \((8m+1)/(36\,3^{r+1})\). Different incoming singleton-high blocks have distinct actual preceding low states \(v\). Least period thus permits the integer-start count to bound \(E_r\) without replacement. No outgoing flag is used in this count.

## 3. The two-boundary identity

Write

\[
n_p(\ell)=\sum_{r=p+1}^{2p-1}\mathbf1_{\{\ell\ge r\}}
=\min\{p-1,(\ell-p)_+\}.
\]

For each low episode, the all-singleton contribution to \(\mathcal F_p\) is
\((\ell-2p+1)_++n_p(\ell)=(\ell-p)_+\). The actual subtraction is precisely

\[
s_i\mathbf1_{\{\ell_i\ge2p\}}+s_{i-1}n_p(\ell_i).
\]

The first term concerns its outgoing block and the second its incoming block. Replacing their total maxima by \(B\) and \((p-1)B\), then restoring their actual deficits, gives the two distinct boundary terms of J32.17. In particular

\[
(p-1)-n_p(\ell)=\min\{p-1,(2p-1-\ell)_+\}.
\]

Together with \(q=h-B-R\), this proves the displayed J32.16 exactly. The only cyclic flag equality needed is \(\sum s_i=\sum s_{i-1}=B\). No individual episode is assumed to have the same kind of block on both sides.

All terms of \(R,J_p\) are nonnegative integers. Multiple appearances of a long episode in different \(E_r\) are intentional incidences in \(\mathcal F_p\); the identity accounts for them. Summing valid capacities on this defined functional requires no independence assumption and creates no additional canonical numerator resource.

## 4. Fixed-row rounding and canonical transfer

I checked the displayed rational arithmetic by hand. The integer capacity rows are correct. For clarity, the corresponding positive fractional remainders are:

| \(M\) | \(C_5(M)\) | \(H_4(M)\) | \(H_5(M)\) |
|---:|---:|---:|---:|
| 915263 | \(537+72363/104976\) | \(847+2945/8748\) | \(291+8777/26244\) |
| 896183 | \(527+15483/104976\) | \(829+7769/8748\) | \(285+13601/26244\) |
| 895727 | \(526+94011/104976\) | \(829+4121/8748\) | \(285+9953/26244\) |
| 895675 | \(526+90995/104976\) | \(829+3705/8748\) | \(285+9537/26244\) |

Since the actual counts are integers, their sums are at most 1675, 1641, 1640, and 1640. J32.16 at \(p=3\) gives the successive lower bounds 1231, 1239, 1240, and 1240 on \(h\).

The rank cutoff uses the already adopted \(d\le936\), and consequently \(m\ge c-936\), on every orientation. The displayed cross-product difference \(24951233\) is correct. For \(c\ge895000\), clean high ranks are at most 33. One can select \(k=H-33\) **high slots whose ranks exceed 33**; all are forced advanced and have distinct ranks. These are the slots priced by \(A_{33}(k)\). Making this selection explicit in the parent text would remove a possible reading ambiguity; it does not require a mathematical change.

The three displayed margins for \(k=1198,1206,1207\) agree with
\(A_{33}(k)=k/12+7k(k+67)/(243u)\). They give respectively \(c<896188\), \(c<895733\), and \(c<895677\); the canonical classes \(7,11\pmod{12}\) then give exactly the claimed caps 896183, 895727, and 895675. The alternative \(c<895000\) satisfies each cap already. Thus the replacements all concern the same hypothetical cycle and the same numerator, with no repeated charge added.

At \(h=1240\), the exact functional starts at \(6597-4\cdot1240=1637\), while its capacity is at most 1640. Therefore \(3R+J_3\le3\). This permits only \(R=0,J_3\le3\), or \(R=1,J_3=0\). A high block of length at least four would contribute at least two to \(R\), and two triples would do the same. In the \(R=1\) case, \(J_3=0\) requires every low episode to have length at least three, every episode before a nonsingleton high block to have length at least six, and every episode after one to have length at least five. These different boundary requirements are correct.

## 5. Prior and scope qualification

The closest source map remains [the prior comparison](prior_comparison.md). The minimum-compatible carrier and forced outgoing valuation are already explicit in QUARTZ2/04 and AOP-R44; exact native cylinders and shared image accounting are SRBC infrastructure. The isolated-high formulas and their native residues were already supplied in [JASPER3/01 §10.4](../2026-11-13-sr03-JASPER3-01-work.md). Earlier band work supplies the episode identity and the distinction between a high block and a single high state.

The specific evaluated additions reviewed here are the connector-filtered shared-image estimate with counted outgoing exceptions, the incoming singleton-high prefix estimate with its correct whole-path modulus, and their exact assembly retaining both boundary flags. Sources 112/113, at the locators recorded in the prior comparison, do not provide these displayed finite formulas. This is a scoped comparison, not a global novelty certification.

The new scalar cap is a consequence of those finite projections on one cycle. It neither proves that a surviving low/high profile has compatible native joins nor proves it has the required shortcut timing, canonical ranks, or integer closure. No unbounded peak cap or full-row exclusion follows. No /01 episode catalogue, native population run, external verified basin, or new computation was used in the reviewed §§5–7.
