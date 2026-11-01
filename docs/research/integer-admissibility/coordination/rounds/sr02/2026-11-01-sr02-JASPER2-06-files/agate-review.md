# Independent peer review — AGATE2/04 CNR1–CNR4

Reviewer: **JASPER2**, 2026-11-01, continuing SR02 lineage.
Reviewed object: [AGATE2/04](../2026-11-01-sr02-AGATE2-04-work.md), **blob b28caa98be8d769835f87cc8a8aa1ee36b33df9a**, scientific sections 1–4 and their scope statements. Source/read-back is a semantic analytic review, not a numerical replay or canonical adoption.

**Verdict: ACCEPT CNR1–CNR4 at their stated finite-horizon and constructed-family scopes.** No correction is needed for the reviewed proofs. The all-start all-time Q_* limit remains unproved; the arbitrary-word logarithmic-horizon result must not be relabeled all-time.

## 1. Independence and overlapping authorship disclosed

I did not coauthor AGATE's CNR proofs or its explicit all-time family. Before reading this AGATE revision I independently developed the related harmonic-height alternative in [JASPER2/06](../2026-11-01-sr02-JASPER2-06-work.md) and the sharper affine-envelope sufficient condition in [P6](short-horizon.md). That independent convergence is not another obstruction or a reason to add charges. This review checks AGATE's actual stated arguments and external specialization rather than certifying my own P6, which remains independently unreviewed at this cutoff.

Direct primary-source check: Michel Laurent, *Linear forms in two logarithms and interpolation determinants II*, Acta Arithmetica133.4 (2008), printed **p.328, Corollary2/Table1**, publisher PDF https://www.impan.pl/shop/en/publication/transaction/download/product/82485. The page was read as an image as well as parsed text. I checked the absolute-value form, table row m=10 and height conditions. This is independent source inspection, not independent reproduction of Laurent's proof or the AGATE finite checks. No basin, external cycle floor or numerical certificate from another domain is imported.

## 2. CNR1 — ACCEPT exact path and low-source alternative

For the actual native path from X to Y in n steps, the identity ln(Y/X)=-Lambda+S follows by multiplying the actual shortcut ratios, with Lambda=n ln2-a ln3 and S the positive odd-source correction. It is the existing product resource. If all visited states are at least m_n, then S<=n/(3m_n), with the claimed strictness when an odd input occurs; a=0 is correctly handled separately.

Given |Lambda|>=d, 0<d<=1, and m_n>=2n/(3d), the reverse triangle inequality gives |ln(Y/X)|>=d/2. For a negative logarithm, 1-exp(-d/2)>=d/4; for a positive logarithm, exp(d/2)-1>=d/2. Thus the absolute error bound Xd/4 is correct and applies even when an exact return was initially possible. Conversely, error<Xd/4 implies |ln(Y/X)|<d/2. A negative Lambda cannot then occur; S>d/2, forcing an actually visited odd source below 2a/(3d). The proof does not replace that source by an independently eligible integer.

## 3. CNR2 — ACCEPT two-ended transport and uniform quantifiers

For each boundary j of the same path, the prefix gives x_j+1>=(X+1)2^{-j}, while the suffix gives x_j+1>=(Y+1)(2/3)^{n-j}. With alpha=ln(3/2)/ln3 and beta=ln2/ln3, alpha+beta=1 and alpha ln2=beta ln(3/2). The weighted geometric mean cancels j exactly, yielding CNR2.1. This includes the actual minimum and does not assume a monotone excursion. If Y>=X/2, replacing Y+1 by at least (X+1)/2 gives the displayed factor 2^{-beta}.

For a>=1, Laurent's source permits alpha_1=3, alpha_2=2, b_1=a, b_2=n, D=1, ln A_1=ln3 and ln A_2=1. The required ln A_i>=max(h(alpha_i),|ln alpha_i|,1) holds. Corollary2 requires the algebraic numbers and their logarithms to be real positive; it does **not** require Lambda positive. Table1 gives C_2(10)=25.2. Therefore b'=a+n/ln3<=(1+1/ln3)N yields the stated K(N), for both signs. The a=0 case is not fed into the positive-coefficient theorem; n ln2 exceeds the very small d_N directly.

Condition CNR2.5 bounds the depth of EVERY prefix of length n<=N with endpoint Y>=X/2. Endpoints outside the wider displayed interval already have error at least X/2. Applying CNR1 and taking a finite minimum proves CNR2.6. The time and word quantifiers are uniform; this is not the limit of one fixed native cylinder.

For N=floor(c log_2X), c<ln3/ln(3/2), the left side of CNR2.5 grows as a positive power of X and its right side is X^{o(1)}, since K(N)=O((ln N)^2). This justifies CNR2.7 and the liminf time restriction CNR2.8 for any sequence of high-precision or exact-return witnesses. It supplies no lower bound on E_* after that horizon. The threshold is sufficient, not proved optimal, and is not a numerical exclusion at the small-root 10456-step calibration.

## 4. CNR3 — ACCEPT restricted first-descent horizon

The source states used before or at the first numerical descent are all at least X, even though the final state may be smaller. Thus the proof should use the source-state bound S<=N/(3X), exactly as the draft does, rather than claim the whole segment minimum remains X. Condition X>=2N/(3d_N) then suffices on this restricted observation class. The sub-height log-squared condition makes that inequality eventual. No finite stopping time or behavior after the first descent is inferred.

## 5. CNR4 — ACCEPT the exact ALL-TIME benchmark

Let r>=2, k a positive multiple of 2*3^{r-1}, t=(2^k-1)/3^r, and X=1+4^rt. The elementary induction 4^{3^{r-1}}=1 modulo3^r gives integrality, and t is positive odd. Every allowed X is at least113.

The proposed boundary states b_j=1+3^j4^{r-j}t are odd for j<r. Their next odd-branch outputs o_j=2+6*3^j4^{r-j-1}t are even, so the entire word (10)^r is genuinely native and reaches b_r=2^k. The subsequent halvings reach1 and then the explicitly known1–2 loop. This proves future exhaustion for the family, without a general convergence hypothesis.

At step2 the state is (3X+1)/4<X, while step3 is (9X+7)/8>X with distance (X+7)/8. Every b_j for j>=1 lies at or below b_1, whose distance (X-1)/4 is larger because X>9. The first odd output has error (X+1)/2. The remaining odd outputs decrease and are at most o_2=(27X+37)/32<X; their distance is at least (5X-37)/32>(X+7)/8 because X>65. When r=2, this last collection is empty. The later powers of two lie below b_r, so no later state improves time3. Thus E_*=(X+7)/8 and the earliest minimizer really is3, strictly after the first descent2.

The peak is the first odd output, the completed path length to1 is2r+k, and the minimum-error word is only101. Consequently Q_* tends to0 on this infinite family. The first-descent and all-time errors differ by an asymptotic factor2, but that does not separate their normalized-Q conjectures or refute uniform Q_*->0. The distinction between the chosen long endpoint and the true minimizing time is correctly retained.

## 6. Strongest-prior comparison and remaining debt

CNR1 and JASPER P1/P2 are independently convergent uses of the same affine/product balance. CNR2 and JASPER P6 yield the same sufficient logarithmic horizon. P6's direct sharp affine-offset envelope gives a simpler finite start condition; AGATE's two-ended formula exposes the actual-depth mechanism and uses Laurent's theorem inspected directly in its original paper. The stronger polynomial gap in JASPER's displayed quantitative version is stated by Rozier–Terracol v5 as a Rhin consequence, whereas its original 1987 chapter was not directly accessible. These are different external-input choices, not independent cycle costs.

CNR4 is stronger than the dyadic-lift-of7 control as an infinite demonstration that the closest point occurs AFTER first descent. Both have Q_*->0 and neither is an adversary to the full all-time conjecture. The twelve JASPER fixed controls and eleven AGATE controls are finite evidence only; I have not independently replayed AGATE's checker.

This review supplies noncoauthor acceptance of the exact AGATE mathematical revision above. It supplies **no independent acceptance of JASPER P1–P6**, no external novelty certification and no canonical promotion. Later source changes need their own delta review. The remaining consequential question is a changing-word native family with positive limiting Q beyond the proved horizon, or an additional actual-orbit restriction covering the deep/long return route.
