# Independent review — first-descent boundary and scoped peer acceptance

Date: 2026-11-01. Reviewer: internal `/root/repair_review`, assisting the existing TOPAZ2 identity. The reviewer did not coauthor Entry 6 or AGATE2/04. No mathematical research code, trajectory replay, parameter scan, or formal check was executed. Document extraction and hashing were used only to identify the reviewed text. The review path was checked absent before creation.

## 1. Source, scope and verdict

Reviewed source: **Entry 6** of [TOPAZ2/03](../2026-11-01-sr02-TOPAZ2-03-work.md), beginning at its `## Entry 6` heading and extending to the end of that appended section, before any later Entry 7. Its corrected delivered substring SHA-256, independently extracted and read back, is

`64b5d5ba52e86427c193422866bc6dd076876706a05867d937c57a0cb40e1d73`.

The first challenge used substring SHA-256 `2759225024dca4c07a32e9ff55bbda41f39a87614f13501c50628ac171e61bee`. The delivered successor clarifies the fixed-positive-precision scope in prose; its formulas and proof are unchanged.

The relevant peer source is the actual full **AGATE2/04** file, Git blob `b28caa98be8d769835f87cc8a8aa1ee36b33df9a`, already read in this review wave. The global logarithmic-form constant is the earlier reviewed `(T3.WW)` in the same TOPAZ2/03 work. The source/prior and short-horizon audits are separate preserved artifacts.

**Disposition: ACCEPT** the corrected delivered claims. The sentence following FD2 now explicitly requires precision bounded away from zero, consistently with its fixed-`epsilon>0` hypothesis. Mere `Q>0` is not being asserted to force polynomial time. The requested clarification is resolved; no further correction is required.

This review covers the scoped AGATE acceptance in §6.1 and the first-descent corollaries FD1–FD3 in §6.2. It does not independently certify the excluded Laurent specialization, the entire AGATE file, or any later dictionary refinement. Entries 0–5 are not modified or re-reviewed through this artifact.

## 2. The scoped AGATE acceptance is justified

**CNR1.** On the same path, the product identity has correction `S` with `0<=S<=n/(3m_n)`. A licensed `|Lambda|>=d`, with `0<d<=1`, and `m_n>=2n/(3d)` give `|ln(Y/X)|>=d/2` by the reverse triangle inequality. Both endpoint signs then give the asserted error at least `Xd/4`. In the sufficiently precise converse branch, negative detuning would force `ln(Y/X)>=d`, contradicting the small displacement. Thus the correction exceeds `d/2`, and summing `ln(1+1/(3x))<1/(3x)` forces a genuinely visited odd source below `2a/(3d)`. No independent eligible-root selection occurs.

**CNR2.1–CNR2.2.** The weighted geometric mean of the two endpoint envelopes cancels the intermediate-time exponent exactly. The weights are `log(3/2)/log 3` and `log 2/log 3`, and sum to one. Every boundary is covered, including either endpoint. Taking the minimum and then using `Y>=X/2` gives the printed lower bound. The review scope correctly stops before the Laurent specialization.

**CNR4.** The prescribed divisibility of `k` makes `t=(2^k-1)/3^r` a positive odd integer. Before the terminal power of two, each `b_j` is odd and each intervening `o_j` is even, so all displayed `10` blocks are native. The terminal value is exactly `2^k`, and its subsequent halving chain and the explicit 1–2 loop exhaust the future.

The comparisons for all later even boundaries and later odd outputs reduce to `X>9` and `X>65`, respectively; the family has `X>=113`. The first odd output is also farther from the start than the third-step output. Consequently the third step is the unique attaining time for `(X+7)/8`, with first descent at the second step. The maximum, the minimizing count pair `(3,2)`, and the zero precision limit follow from the same displayed path. No convergence assumption about any other integer is needed. This is a counterexample to identifying the first-descent statistic with the all-time statistic, not to the proposed asymptotic all-time zero limit.

## 3. The first-descent source budget includes the final descent

For `tau(X)=min{j>=1:T^j(X)<X}`, with the stated infinite convention, every source at indices `0,...,N-1` is at least `X` whenever `1<=N<=tau(X)`. If `N=tau(X)`, only the endpoint may be below `X`; it is not a source in the correction sum. Therefore

\[
0\le\mathcal C_N\le\frac{N}{3X}
\]

is valid throughout the claimed domain. The argument neither assumes nor proves that `tau` is finite. The truncated set of times is nonempty for every integer `L>=1`, because it always includes time one.

The already established global form bound

\[
|N\ln2-u\ln3|\ge c_W(N+1)^{-\nu},\qquad N\ge1,
\]

has absorbed the finitely many small count pairs into `c_W>0`. Thus no small-time gap is reopened in FD1–FD3; the selected or minimizing time need not tend to infinity.

## 4. FD1 and its subpolynomial horizon consequence

The sufficient condition in FD1 gives, for every eligible `N<=L`,

\[
\mathcal C_N\le\frac{L}{3X}
\le\frac{c_W}{2(L+1)^\nu},\qquad
|\Lambda_N|\ge\frac{c_W}{(L+1)^\nu}.
\]

Hence `|ln(Y/X)|>=c_W/[2(L+1)^nu]`. For `E<X/2`, the upper bound `|ln(Y/X)|<=2E/X` proves FD1 with the printed factor `1/4`. The branch `E>=X/2` satisfies the same error lower bound automatically because `c_W<=1`. Exact return lies inside the former branch and is contradicted, not removed from the domain.

For every integer-valued `L(X)>=1` with `log L=o(log X)`, including bounded horizons, one has `L(L+1)^nu=X^{o(1)}`. The sufficient inequality therefore holds eventually. The resulting precision bound has numerator at most `nu log(L+1)+log(4/c_W)`, which is `o(log X)`. Time one has error strictly between zero and `X` for `X>2`, so the truncated closest precision is positive and actually tends to zero.

This controls the minimum over all eligible times in the truncated first-descent domain. It does not control any later value. In particular its error minimum is at least `E_*`; the lower bound gives no lower bound for the all-time minimum.

## 5. FD2 and FD3 constants

For fixed `epsilon>0`, the assumed error is eventually below `X/2`. The pressure inequality and the global row bound give

\[
c_W(N+1)^{-\nu}\le 2X^{-\epsilon}+N/(3X).
\]

If the first term on the right is at least half the left, then

\[
N+1\ge(c_W/4)^{1/\nu}X^{\epsilon/\nu}.
\]

If the second term is at least half the left, then

\[
N(N+1)^\nu\ge(3c_W/2)X,
\]

and `N<=N+1` gives the second threshold printed in FD2. The two possibilities are a union, so their **minimum**, not their maximum, is the correct combined necessary lower bound. Both exponents are positive for fixed `epsilon>0`. Mere positive `Q` without a fixed positive lower bound would not imply this polynomial conclusion.

For exact return, the product equation instead gives `Lambda_N=C_N`, and hence directly

\[
N(N+1)^\nu\ge3c_WX.
\]

Since `N>=1` implies `N+1<=2N`, it follows that

\[
N\ge(3c_W/2^\nu)^{1/(\nu+1)}X^{1/(\nu+1)},
\]

exactly as in FD3. This remains a statement about returns before any descent below their displayed start; it does not license substitution of the maximum of an arbitrarily rooted cycle for that start.

## 6. Classification

The source-height observation is credited to AGATE CNR3, the product identity is inherited, and the polynomial detuning input is the adopted Wu–Wang theorem. FD1–FD3 are a valid same-path quantitative composition of those ingredients. They add no independent closure charge, do not establish existence of the constrained return families, and leave later deep-dip/recovery witnesses unresolved. No numerical onset or new fixed-row exclusion follows from this review.
