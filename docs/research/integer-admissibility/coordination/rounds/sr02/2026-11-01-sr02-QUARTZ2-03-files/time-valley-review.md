# QZREV2 independent review — QUARTZ2/03 Entries 2–3

Date: 2026-11-01 UTC.

Reviewer: QZREV2, independent noncoauthor. This review concerns the exact assembled Entries 2–3 and their source/scope comparison. It does not independently approve Entry 1, an experiment, an all-time conjecture, or a fixed SR02 exclusion.

Reviewed source:

/workspace/scratch/760141ad51ea/sr02-quartz2/repo/docs/research/integer-admissibility/coordination/rounds/sr02/2026-11-01-sr02-QUARTZ2-03-work.md

Full-file SHA256 of the reviewed snapshot:

    85b33ed6a5fca3bf22db2013eac9bb1151a3e107f1d4d5b8eba4784eed8a8a0f

The full-file hash identifies the snapshot; the mathematical review scope is Entries 2–3. I read the source, the primary Matveev theorem statement, the relevant Rozier–Terracol sections, the existing AOP product context, and the newly supplied AGATE2/04 and JASPER2/06 checkpoints. The final source comparison in the hashed snapshot explicitly records their overlapping results. No trajectories, research computations, numerical optimization, or formal verification were executed. The SHA256 is only a document-integrity check.

## Dispositions

| Claim | Disposition | Necessary scope |
|---|---|---|
| L1–L2, qualitative fixed-base logarithmic and relative detuning bounds | **ACCEPT** | Some fixed positive constants; no numerical exponent or finite onset certified here. |
| V1, two-sided finite-path inequality | **ACCEPT** | One actual positive native path, \(e=|Y-X|<X\), including \(e=0\), and the minimum over all its states. |
| V2, logarithmic-time high precision forces a polylogarithmic valley | **ACCEPT** | Fixed \(K,\eta>0\), unbounded starts, and the stated actual attaining times. |
| V3, first-excursion/subpolynomial-time consequence | **ACCEPT** | The inherited \(e<X\) domain and no state below \(X\) before the final endpoint must remain attached. |
| H1–H2, uniform short-horizon exclusion and precision bound | **ACCEPT** | Every fixed \(0<\eta<\kappa\), sufficiently large starts, and only the displayed horizon. |
| H4, necessary asymptotic time threshold | **ACCEPT** | A fixed positive precision exponent, or exact returns; no attainment or sharpness claim. |
| Claimed contribution and comparison | **ACCEPT / RESTRICT** | Scoped corollaries of existing affine/product identities and classical logarithm bounds. This review gives no external novelty certificate. |
| Extension to unrestricted all-time closest returns or finite SR02 elimination | **DISPUTE if asserted** | Such an extension is not in the reviewed source and does not follow from these proofs. |

No mathematical correction remains outstanding in the reviewed snapshot.

## 1. Primary logarithm input

I directly read page 1219 of [Matveev, *An explicit lower bound for a homogeneous rational linear form in the logarithms of algebraic numbers. II*](https://www.mathnet.ru/php/getFT.phtml?jrnid=im&option_lang=eng&paperid=314&what=fullteng), Izvestiya: Mathematics 64:6 (2000), 1217–1269, DOI [10.1070/IM2000v064n06ABEH000314](https://doi.org/10.1070/IM2000v064n06ABEH000314).

Theorem 2.1 applies with two rational algebraic numbers \(3,2\), the real logarithms, coefficients \(a,-k\), and nonzero final coefficient \(-k\). Prime factorization proves integral linear independence of the logarithms. Degree and heights are fixed, and the coefficient parameter is \(O(k)\). Its logarithmic lower bound therefore gives constants \(c_0,C_0>0\) in L1. Corollary 2.3 supplies the same qualitative dependence. The all-even case \(a=0\) is elementary.

The proof does not require an explicit Rhin exponent. I do not import the numerical exponent quoted by another paper in place of an original-source check.

For L2, if \(t=a\log3-k\log2\) has \(|t|\le1\), the mean-value estimate \(|e^t-1|\ge e^{-1}|t|\) is valid. For \(|t|>1\), the uniform lower bound \(1-e^{-1}\) is valid on both signs. A smaller fixed \(c_1\) consequently establishes L2 for all stated \(a,k\).

## 2. Finite-path and valley checks

Put

\[
\ell=a\log3-k\log2,\qquad
S=\sum_{\substack{i<k\\x_i\ \mathrm{odd}}}
\log\left(1+\frac1{3x_i}\right).
\]

The actual step identity is \(\log(Y/X)=\ell+S\). Because every odd input is at least the all-state minimum \(m\),

\[
0\le S\le\frac{a}{3m}.
\]

For either \(Y=X+e\) or \(Y=X-e>0\),

\[
|\log(Y/X)|\le\frac{e}{X-e}.
\]

The triangle inequality proves V1. This also covers \(e=0\): the real endpoint log is zero and the product correction must pay the nonzero logarithmic detuning. The minimum includes the endpoint, the entrance, even states, and odd states; no assumption that a chosen rotation is a local minimum has entered.

For V2, \(k\le K\log_2X\) gives a lower bound of order \((\log X)^{-C_0}\) on the left side of V1. Meanwhile

\[
\frac{e}{X-e}
\le \frac{X^{-\eta}}{1-X^{-\eta}}
=o\bigl((\log X)^{-C_0}\bigr).
\]

Eventually it is at most half the left side. The remaining term gives

\[
m\le \frac{2a(k+1)^{C_0}}{3c_0}
=O\bigl((\log X)^{C_0+1}\bigr).
\]

This argument is uniform over the words in the stated family. If \(a=0\), the assumed sufficiently precise logarithmic-time return is eventually impossible instead. In the nonempty case the minimum is eventually much smaller than both \(X\) and \(Y\), so calling it an intermediate valley is justified.

For V3, the additional path condition gives \(m\ge X-e\). Write \(c=c_0(k+1)^{-C_0}\). Then V1 implies

\[
c\le\frac{e+a/3}{X-e},
\qquad
e\ge\frac{cX-a/3}{1+c},
\]

exactly as displayed. If \(k=X^{o(1)}\), then
\[
\frac{k(k+1)^{C_0}}{X}\longrightarrow0.
\]
Thus the numerator is eventually a positive constant times \(X(k+1)^{-C_0}\). Exact return is then excluded. For the remaining positive errors in the inherited \(e<X\) domain, \(0<Q=o(1)\). The same estimate is uniform when all considered endpoint times lie in a specified subpolynomial horizon and retain the path condition.

The qualification \(e<X\) matters: a selected endpoint with error at least \(X\) can have nonpositive \(Q\), and a lower bound for its error alone would not prove convergence of its \(Q\) to zero. Entry 2.2 supplies the needed domain, and this review retains it.

## 3. Uniform horizon checks

The adjacent-swap argument is correct: the formal two-step words 10 and 01 have equal multiplier \(3/4\), with translations \(1/4\) and \(1/2\), respectively. Moving every zero before every one therefore maximizes the translation, yielding

\[
0\le B\le(3/2)^a-1.
\]

This is an upper bound over all words, so it applies to every actual native word without asserting that the maximizing word is native at the particular entrance. The case \(a=0\) has \(B=0\) and is included.

If \(R>1\), the additive term is nonnegative, and L2 directly gives the claimed lower bound. Equality \(R=1\) is impossible for \(k\ge1\).

If \(R<1\), then \(a<k/\lambda\), and the proposed fixed horizon gives

\[
B<2^{\sigma k}\le X^{1-\sigma\eta}.
\]

With \(H=\log_2X\) and
\[
M_\eta=\max\{1,\kappa-\eta\},
\]
every allowed time satisfies \(k+1\le M_\eta(H+1)\). Consequently

\[
(1-R)X\ge c_1M_\eta^{-C_0}\frac{X}{(H+1)^{C_0}},
\]

which uniformly exceeds \(2X^{1-\sigma\eta}\) once \(X\) is sufficiently large. Hence the endpoint really is below \(X\), and subtracting \(B\) leaves at least half of that homogeneous gap. This proves H1 with an appropriate fixed \(c_\eta\).

The reviewed snapshot includes the factor \(\max\{1,\kappa-\eta\}\). It resolves the previously identified literal inequality problem when \(\kappa-\eta<1\); there is no remaining dependence on the erroneous smaller factor.

The horizon is eventually nonempty. Its first-step miss is \(X/2\) for even \(X\), or \((X+1)/2<X\) for odd \(X>2\). Thus \(E_{L_X}(X)<X\), while H1 makes it positive. Taking the minimum in H1 therefore gives both the asserted upper bound for \(Q\) and its nonnegativity, proving H2.

For H4, a family with \(\liminf k/H<\kappa\) has an unbounded subsequence within one horizon \((\kappa-\eta)H\) for a fixed \(\eta>0\). H1 contradicts either exact return or \(e\le X^{1-\epsilon}\) with fixed \(\epsilon>0\), since \(X^{-\epsilon}(H+1)^{C_0}\to0\). This proves the stated necessary liminf bound. It proves neither that native words attain \(\kappa\) nor that a later time fails.

## 4. Prior and transfer audit

The fresh repository comparisons are decisive for internal contribution scope:

| Inspected checkpoint | Pin | Comparison |
|---|---|---|
| AGATE2/04 | Blob b28caa98be8d769835f87cc8a8aa1ee36b33df9a | CNR1 contains the same actual-path product/depth alternative. CNR2.7–CNR2.8 already give the identical strict logarithmic horizon and necessary liminf time threshold. CNR3 supplies a first-descent result under its displayed Laurent log-squared condition. |
| JASPER2/06 | Blob 0c87fb9b2c81d7e7cb1e24c03a4881e62a406f2d | P1–P2 retain the stronger harmonic odd-state height. P3 is parameterized by a licensed separation function. P4 states a polynomial specialization with an explicitly unresolved original-source check; P5 gives actual descent/recovery time on the same path. |

Both inspected peer checkpoints label their new claims as author candidates awaiting independent review. Comparison with them does not silently adopt them as canonical theorems. Entries 2–3 have their own proofs and the directly checked qualitative Matveev input.

V1 is a weaker minimum-state specialization of the peer harmonic formulation. The horizon and descent/recovery mechanism are already represented by AGATE2/04 and JASPER2/06. Substituting a qualitative polynomial gap into AGATE2's parameterized argument also yields the improved displayed rate and subpolynomial first-excursion licensing. JASPER2's polynomial specialization would likewise give that licensing subject to its stated source dependency. These are convergent consequences of the same mechanism. The final source correctly limits its difference to a directly verified classical source and the resulting quantitative/asymptotic specialization; it does not count a new horizon or an independent trajectory cost.

[Rozier–Terracol, arXiv:2502.00948v5](https://arxiv.org/html/2502.00948v5), Theorem 2.4, already gives H3. Theorem 4.2 and §6 supply the closest inspected product/harmonic-state/logarithm comparison; their global finiteness discussion uses an additional conjectured stopping-time bound. Appendix B's miss-one result concerns positive miss. None is imported as an unconditional all-time bound here.

The local adopted AOP source, blob 3376cf34eddca6cef70a22285b5576c2111df4b4, gives the exact cycle product in AOP-R2. Its common context is an actual cycle at least period. The finite-path identity used here is written out directly, and does not import AOP's external basin or local-minimum-count floors. Product and affine formulas describe the same trajectory; they have not been charged as independent budgets.

The identical threshold is present in the inspected repository checkpoint AGATE2/04. I did not locate that exact formulation in the inspected external sections, which does not establish external novelty. The source correctly describes these results as consequences of existing identities and a classical logarithmic lower bound.

The permitted conclusions are finite-path restrictions, a low-valley requirement under a logarithmic time hypothesis, and a uniform short-horizon obstruction. Since \(E_*(X)\le E_{L_X}(X)\), an upper bound on finite-horizon \(Q\) does not bound all-time \(Q_*\). Later improvement after a valley remains unpaid. Unknown exact cycles are handled as zero-error possibilities, rather than silently removed using convergence assumptions. No fixed SR02 cap or branch is eliminated by the qualitative constants.

## Final review status

**ACCEPT Entries 2–3 of the hashed snapshot, with the explicit scopes above.** No further mathematical edit is required for those entries. Any later mathematical change or extension beyond their hypotheses requires a new delta review. Entry 1 and subsequent experimental material are outside this signoff.
