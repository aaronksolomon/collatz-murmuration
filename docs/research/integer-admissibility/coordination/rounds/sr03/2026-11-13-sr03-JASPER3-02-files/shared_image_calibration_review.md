# Independent review — shared-image feedback and replacement profile

Date: 2026-11-14 UTC. Reviewer: scoped internal `prior_audit` helper under JASPER3, with no reserved SR03 identity. I did not author the reviewed feedback, equality conditions, profile, or scalar control. No code, optimization, population search, deeper connector, or remote write was executed for this review.

## 1. Object, dependency, and disposition

I read the actual [shared_image_challenge.md](shared_image_challenge.md), especially parent-authored §§5–7. The parent supplied whole-file SHA-256 `86e12a394979c6692b0328efd51e5c7727dd2b61e3d8aedd7b9028ecc108fe78`; this is a supplied checkpoint identifier, not an independently computed hash.

The new geometric lemma in §§1–4 was assigned to a separate noncoauthor reviewer. It was treated as an explicit conditional premise during the suffix checks below; the completed dependency review is recorded in §7 of this receipt:

\[
S=L_6+E_5<J(m):=\frac{6005m-8507}{18432\cdot729}+18
\qquad(m>319/13).
\]

This receipt does not independently accept the ten-cell geometry or its image multiplicities. The older terminal/prefix estimates, all-length identity, and SRBC rank resource are the previously reviewed inputs.

**Final disposition: ACCEPT the suffix calibration, equality conditions, and exact fixed-cap profile optimum, using the separately accepted shared-image lemma. ACCEPT the scalar control only for the explicitly listed predicates. No suffix mathematical claim is disputed at that scope.**

| Claim | Disposition |
|---|---|
| SI.7 margins and SI.8: \(h\ge1313\), \(m\le c\le891503\) | Accepted using separately reviewed SI.1; hand arithmetic and same-cycle feedback checked. |
| SI.9 and the \(h=1313\) structural conditions | Accepted under that same dependency. |
| SI.10 as a single cyclic profile | Accepted. |
| Old 35 rows plus the new joint row at \(M=891503\) | Accepted for the explicit profile. |
| Exact minimum 1313 of that strengthened fixed-cap projection, without the length cap | Accepted. |
| SI.11–SI.12 and the parameters \(m_0=890843,c_0=891047\) | Accepted for the displayed capacities, gap/congruence predicates, and cutoff-25 aggregate rank/root bound. |
| Native realization or full conditional canonical compatibility | Not established and expressly not claimed. |

## 2. Uniform capacity rounding and direct feedback

The small-minimum coverage is valid using only the already accepted separate terminal bounds. For \(1<m\le319/13\),

\[
T_6(m)=\frac{8m+1}{26244}+\frac{43}{3}<15,
\qquad
H_5(m)=\frac{8m+1}{26244}+\frac{37}{3}<13.
\]

Thus the integer counts satisfy \(S\le14+12=26\). This is below each large-cap upper bound used in §5. Together with monotonicity of \(J\) above its threshold, it makes every displayed \(S\) bound uniform over \(m\le M\). No extra small-minimum exclusion or verified basin is needed.

Writing \(D_*=13436928\), the exact rational values in the feedback table are:

| \(M\) | \(J(M)\) | \(H_4(M)\) | \(H_6(M)\) |
|---:|---:|---:|---:|
| 915263 | \(427+442256/D_*\) | \(847+2945/8748\) | \(107+26273/78732\) |
| 892019 | \(416+8668244/D_*\) | \(826+701/8748\) | \(104+76517/78732\) |
| 891503 | \(416+5569664/D_*\) | \(825+5321/8748\) | \(104+72389/78732\) |

I checked the integer products and remainders by hand. All remainders are positive and smaller than their denominators. The separate strict integer bounds therefore sum to 1381, 1346, and 1345. Since

\[
\mathcal G_3=S+E_4+E_6=6597-4h+3R+K_3,
\qquad R,K_3\ge0,
\]

the successive floors are 1304, 1313, and 1313.

The clean-rank argument is the previously licensed one with \(m\ge c-936\), common threshold \(c\ge890000\), and cross-product margin 15431233. It bounds clean high ranks by 33 on every retained orientation. Selecting \(H-33\) actual high slots of rank above 33 is valid; they are forced advanced and their ranks are distinct.

The two SI.7 margins agree with

\[
A_{33}(k)=\frac{k}{12}+\frac{7k(k+67)}{1603071}:
\]

\[
604A_{33}(1271)-68458=\frac{1423623}{1603071},
\quad
604A_{33}(1280)-68974=\frac{50286}{1603071}.
\]

They imply \(c<892026\) and \(c<891510\). The canonical residue classes \(7,11\pmod{12}\) then give exactly \(c\le892019\) and \(c\le891503\). The alternative \(c<890000\) already satisfies both caps.

Every capacity substitution uses an upper bound for the same actual minimum, and every rank estimate prices the same canonical numerator. The successive estimates replace one another; they are not additive charges. Consequently the stated direct chain from adopted SRBC to SI.8 is correct conditional on SI.1. Neither the /01 episode catalogue nor a finite optimization is required as a premise.

## 3. Equality at the new high-count floor

At \(h=1313\),

\[
6597-4h=1345,
\]

while the last row bounds \(\mathcal G_3\) by the same integer. Hence \(3R+K_3=0\). Nonnegativity gives \(R=K_3=0\), so every high block has length one or two, every low episode has length at least three, and every low episode following a double-high block has length at least six.

Moreover \(S\le416\), \(E_4\le825\), and \(E_6\le104\), with their upper bounds summing to 1345. Each individual integer bound must therefore be attained, proving SI.9. This is equality in three aggregate integer bounds. It does not assert saturation of each underlying real-image estimate or attainment by native word-cell addresses.

## 4. Verification of the nine-type cyclic profile

The explicit edge word starts and ends at flag zero. Its 00 loops are followed by one 01 edge, the 11 loops, and one 10 edge. Thus every adjacent incoming/outgoing flag matches, including the cyclic seam, and the word has exactly the nine table multiplicities.

The consolidated low-length counts are

\[
\begin{array}{c|rrrrrr}
\ell&3&4&5&6&7&8\\\hline
\#&88&542&179&237&1&66.
\end{array}
\]

They total \(q=1113\) and weighted low length 5284. There are 200 incoming-double-high flags and 200 outgoing-double-high flags: one transition edge in each direction and 199 type-11 loops. With high length \(1+b\), this gives \(B=200\), \(R=0\), \(h=1313\), and total odd count 6597. All incoming-double-high episodes have length at least six and all low episodes have length at least three; hence \(K_3=0\).

Direct counting gives the stated arrays:

\[
L_{1:7}=(4171,3058,1945,920,437,133,66),
\]

\[
W_{1:6}=(3971,2858,1745,720,238,66),
\qquad E_{1:6}=(913,913,913,825,283,104).
\]

The outgoing nonsingleton counts subtracted from \(L_j\) are 200 for \(j=1,2,3,4\), then 199, 67, and 66 for \(j=5,6,7\). In particular \(W_7=0\). Higher registered observables vanish, and \(L_6+E_5=133+283=416\).

At \(M=891503\), the tight nonzero capacities are indeed

\[
(L_6,L_7)\le(286,106),\quad
(E_4,E_5,E_6)\le(825,284,104),\quad
(W_5,W_6)\le(524,200).
\]

For additional arithmetic detail, \(H_5=284+2405/26244\),
\(C_5=524+58971/104976\), and \(C_6=200+58971/314928\).
The relations \(T_6=H_5+2\), \(T_7=H_6+2\) give the last two \(L\) capacities.

The earlier conservative capacity lower bounds remain valid for every parameter greater than 890000. This follows from monotonicity and their direct numerator comparisons at 890000. In particular, the potentially closest such check is

\[
(58\cdot890000-11)-1472\cdot34992=111765>0,
\]

which proves \(C_4(890000)>1500\). The other loose bounds have larger positive margins. The height-sensitive terminal estimate remains below the original SRBC and coarse terminal estimates for every nonzero \(L_j\) here, \(j\le7\); the same two difference tests used in the prior profile review are positive already at 890000. Zero counts satisfy all remaining positive capacities.

Thus the profile satisfies the old 35 model rows and the new joint row on one word. The total of 36 includes the nonempty-profile inequality \(q\ge1\); balance and total length are additional equalities checked above.

The all-length identity and the four relevant counts force \(h\ge1313\) in this strengthened fixed-cap projection. The explicit profile attains 1313 with maximum low length eight. Therefore the exact projection optimum is 1313 both with the old cap 12 and without a low-length cap. This is a projection optimum, not an assertion of native cycle compatibility.

## 5. The declared scalar control

The parameters \(m_0=890843\), \(c_0=891047\) are positive odd three-units, each congruent to 11 modulo 12. Their difference is \(204=4\cdot51\le936\). These facts verify exactly the stated gap and congruence predicates. They do not establish the early-proper orientation, its full coefficient/endpoint conditions, or any actual first hit.

All four SI.11 values check by hand:

\[
J(m_0)=416+\frac{1606364}{13436928},\qquad
H_4(m_0)=825+\frac{41}{8748},
\]

\[
H_5(m_0)=283+\frac{23369}{26244},\qquad
H_6(m_0)=104+\frac{67109}{78732}.
\]

Thus the actual profile counts \(S=416,E_4=825,E_5=283,E_6=104\) pass the strict capacities at this one declared minimum. Its other nonzero counts pass the earlier loose bounds, since \(m_0>890000\). More precisely, \(C_5(m_0)=524+20691/104976\) and \(C_6(m_0)=200+20691/314928\); the terminal counts again follow from \(T_6=H_5+2\) and \(T_7=H_6+2\). All old rows and the new row therefore hold also at \(m_0\).

At these two parameters, \(c_0+2203-m_0=2407\), and the displayed clean-rank cross product is exactly

\[
26\cdot56\cdot890843-6597\cdot81\cdot2407=10870109>0.
\]

The stated estimate therefore licenses cutoff 25. With \(h=1313\), selecting \(1288\) ranks above 25 gives the displayed aggregate charge. The root slack is exactly

\[
960484-604A_{25}(1288)-891047
=\frac{94672715}{1603071}>0.
\]

Hence the strict root inequality is satisfied by \(c_0\). The new point avoids the specific defect in the earlier withdrawn \(c=m=M\) assignment: its own minimum-dependent cutoff is checked explicitly rather than borrowed from a coarser range guard.

**Scope accepted as written.** This is survival of the displayed capacity, gap/congruence, and cutoff-25 aggregate rank/root inequalities only. It does not assign canonical ranks to the temporal profile, construct its numerator, enforce the total shortcut time, establish all conditional scalar constraints, or provide integer closure. The text expressly retains those limitations. I have not evaluated an unlisted stronger test or claimed that cutoff 25 is optimal under every possible refinement.

## 6. Prior and final review boundary

Conditional on SI.1, the revised count rejects the earlier total-only projection's minimizing profile. The new profile then attains the strengthened projection's bound. This is a precise separation between the stated projections, not a separation from AOP's full native/closure model or a limitation of all numerical-band methods.

The adopted canonical charge is reused once. The terminal native-cylinder and incoming-connector mechanisms are already established; the new geometric image estimate is the other reviewer's object. The suffix supplies its exact scalar consequences and a sharply limited surviving control. Sections 5–7 maintain that distinction.

No further extension, source search, or execution is included in this receipt. The geometric dependency was pending when these suffix checks began. Its separate acceptance has now discharged that pending dependency, as recorded next; the prefix and suffix reviews retain their distinct authorship and scope.

## 7. Completed dependency and final assembly status

I read the actual [shared_image_review.md](shared_image_review.md). Reviewer `/root/certificate_review` independently **accepts** the original finding and §§1–4, including SI.1's coefficient, strict error 18, domain \(m>319/13\), and the separate small-minimum coverage. That receipt identifies the original 10398-byte prefix at SHA-256 `8a3d47f958208e02120db90d7e76e56a8a6533b76243dd1cc464e95c0c220f75` and expressly excludes the appended §§5–7 from its scope.

I then reread the actual suffix after the parent's stated prose-spacing corrections. Its formulas, tables, inequality scopes, and scalar qualifications agree with the reviewed suffix. The parent supplied current whole-file SHA-256 `bb344eaecf130e97cc6cf80e740caea644e2f894a67a2caa2a62e3ec7fe7b806`. This whole-file identifier does not enlarge either review's scope.

**Final acceptance is complete at the stated dependencies:** the other receipt accepts the geometric prefix; this receipt accepts the parent-authored calibration, equality conditions, replacement profile, and limited scalar control in §§5–7. The result is \(h\ge1313\), \(m\le c\le891503\), with exact optimum 1313 for the specified strengthened fixed-cap projection. The scalar pair survives only its explicitly checked predicates. No native realization, full conditional canonical compatibility, canonical adoption, or external-priority verdict is implied.
