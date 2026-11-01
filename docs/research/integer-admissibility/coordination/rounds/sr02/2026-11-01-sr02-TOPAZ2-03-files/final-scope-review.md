# Independent final scope review — whole-word substitution and all-time boundary

Date: 2026-11-01. Reviewer: internal `/root/repair_review`, assisting the existing TOPAZ2 identity. The reviewer did not coauthor Entry 8 or the dictionary-drift extension. No mathematical research code, trajectory replay, parameter search, or formal check was executed. Only document reading, extraction, and hashing were used. This review path was checked absent before creation; no main work file or frozen artifact was edited.

## 1. Exact scope and disposition

The exact **Entry 8** substring of [TOPAZ2/03](../2026-11-01-sr02-TOPAZ2-03-work.md), starting at its `## Entry 8` heading, has SHA-256

`a99fbc93ca944a2bcb27fa8336642a1edc50bef4ac1f8064e19335c5b03da6cc`.

The entire assembled main file read for scope consistency has SHA-256

`f02c627a887dd7497bf88ef59a4b0f8a962545d63d004e84c9153a4c25424f3a`.

**Disposition: ACCEPT Entry 8 and the assembled file's stated scope boundaries.** No mathematical correction or all-time overclaim was found in this scan. This is an independent check of the proposed whole-word substitution, its failure at the actual hypotheses, and the consistency of the restricted conclusions. It is not a replacement for the separately assigned mathematical review of Entry 7's signed-drift proof.

The accepted method boundary concerns these displayed estimates and these attempted substitutions. It is not a universal impossibility theorem for every future use of native divisibility, word structure, or product identities.

## 2. Contracting whole-word periods: the guard really fails

For a nonempty actual word, its affine map has `alpha>0`, nonnegative intercept `b`, and `alpha!=1`. In the contracting case, with `d=F_W(X)-X`, solving for the fixed root gives

\[
\xi=\frac{b}{1-\alpha}=X+\frac{d}{1-\alpha}.
\]

Under the specifically stated strong-cancellation hypothesis

\[
|d|<(1-\alpha)X/2,
\]

one has `xi>X/2>0`. A dictionary containing this whole word includes its displayed rotation and therefore has `B>=xi`. Consequently `X>2B` is impossible. For exact return, `d=0` gives `xi=X`, making the failure explicit.

This uses the definition of `B` as a conservative maximum over positive rational fixed roots, not an assertion that the fixed root is a native integer when the residual is nonzero. It correctly includes the hypothetical cycle case without assuming all nontrivial cycles absent. The cancellation hypothesis is sufficient for this failure; Entry 8 does not claim it is satisfied by every contracting near endpoint.

Thus encoding each hypothetical cycle as a newly chosen period cannot turn the fixed-dictionary theorem into an all-cycle theorem. The height guard changes with precisely the object one is trying to exclude.

## 3. Expanding whole-word periods: no cancellation and no uniform constant

For `alpha>1`,

\[
d=(\alpha-1)X+b\ge(\alpha-1)X>0.
\]

The additive intercept cannot cancel the homogeneous excess. A small error in this branch requires a correspondingly small expanding coefficient excess; the existing absolute logarithmic-form estimate constrains that detuning through the word length, without bounding all possible lengths.

If each new word of length `N` becomes its own one-period dictionary, then `ell_max=N` and the dictionary gate constant satisfies `C_0>=N-1`. Accordingly the one-fragment inequality `N<=H(X)+C_0` does not give a bound on `N` with a constant independent of the changing word. Keeping the symbol `q=1` while allowing `C_0`, the period, and the other dictionary constants to vary does not preserve the theorem's quantifiers.

The conclusion is therefore a genuine nonuniformity obstruction to this proposed transfer, not merely a relabeling objection. It does not assert the existence of expanding words realizing arbitrarily high native return precision.

## 4. A fixed bit-complete dictionary does not provide the missing small count

Bit completeness licenses one-bit fragments and hence a representation using at most `N` fragments for a word of length `N`. It supplies no upper bound of the much smaller orders required by the proved precision regimes. A representation bound `q<=N` therefore cannot be substituted for a fixed count or the controlled growing counts.

In the positive-drift case the displayed length envelope grows exponentially with `q`; taking `q=N` is insufficient to control arbitrary long words. In the all-contracting case the duration envelope is linear in `q`, and allowing a count proportional to the full duration likewise does not force the required small-count regime. The small-count conclusions remain valid restrictions on covered words, while words with larger minimal count remain in the problem.

The earlier convention `q_min=infinity` for unrepresentable words is also preserved. No proof of an all-time statement is obtained by allowing the dictionary itself to vary with the tested word.

## 5. Whole-main consistency checks

### Near-endpoint bounds and exact returns

Entries 2–3 explicitly retain `X>2B` and `E<X/2` for their intermediate length and minimum estimates. The final error inequalities handle the far-error branch separately. Entry 5 preserves the native far-endpoint counterexample to an unqualified duration claim. Entry 7 likewise states its guarded near-return domain and excludes dwelling in a small periodic orbit from its duration claim.

Exact return is retained in each exclusion-bearing argument, rather than deleted from the definitions. The zero-dividend periodic branch is treated explicitly. Entry 8 correctly explains why that branch cannot be globally eliminated by choosing a new dictionary containing an arbitrary hypothetical cycle.

### Fixed-count all-contracting consequence

The scope of the elementary bound `(T3.D6)` is consistent: the dictionary and `q` are fixed, the near-return duration bound then gives a finite `L_q`, and the nonzero integer coefficient of a word of length at most `L_q` yields a positive linear-in-`X` error bound above its displayed symbolic onset. Far endpoints satisfy that error bound directly. This consequence does not require a logarithmic-form estimate, but its constants and onset still belong to the chosen dictionary and count.

Allowing `q` to grow changes `L_q` and the threshold. The main file states the permitted sublogarithmic and small linear-in-logarithm regimes explicitly, and does not replace them by unrestricted count. In particular the elementary fixed-count consequence is not an all-time theorem for arbitrary parity words. The assigned Entry 7 reviewer remains responsible for the underlying signed-drift estimates and all construction details.

### Selected, restricted closest, and all-time precision

The assembled text consistently uses a selected-error lower bound as an upper bound on that endpoint's precision; selected precision may be negative and need not converge to zero. For restricted closest errors, nonempty time sets contain time one, giving the other side needed for an actual zero precision limit. The inequality `E_*<=E_restricted` is stated with its correct consequence: a lower bound for the restricted minimum does not lower-bound `E_*`.

The complete short-horizon result and the first-descent truncation retain their different time domains. The polynomial first-descent time condition explicitly requires precision bounded away from zero. The certified AGATE benchmark remains a family-specific all-time calculation and is not promoted to an all-starts theorem.

### Structure, cut accounting, and prior classification

The actual minimum-to-end tail uses at most `q` fragments. The successive interval-exchange count `2+4s` is an upper bound on a representation, including when later exchange supports overlap earlier supports. Rerooting adds at most one fragment. These statements supply necessary asymptotic costs; they do not supply sufficiency, existence, or a new finite calibration cutoff.

The short-horizon overlap for `q<=2`, the inherited fixed-run exact-cycle finiteness, the shared product resource, and the independently convergent AGATE/JASPER mechanisms remain acknowledged. The earlier 31-fragment/seven-exchange fixed-row result remains separate from all unevaluated asymptotic onsets. No external basin, global convergence premise, or exhaustive novelty claim is silently imported.

## 6. Final boundary

The current results uniformly constrain their named complete classes and observation domains. They do not show that an arbitrary all-time closest witness has the required fragment representation with a sufficiently small count or lies in a covered time range. The remaining connected-path problem is not solved by independently choosing a low state and a rising tail. Conversely, failure of the proposed whole-word substitution is not a proof that no stronger argument can be developed.

No correction remains from this scope check. Publication verification, the owner’s actual return record, the separate Entry 7 mathematical receipt, and canonical adoption remain distinct operations outside this review.

---

## 7. Late changed-source receipt — Entry 9

Appended 2026-11-01 before publication, at the parent's explicit request. The preceding 9,087 bytes are preserved unchanged; their SHA-256 is `5db0f98fc7a0a1c5b0b6a8fdb910173d23ecda8714ad254ef985d8c2347c1799`. This append does not silently expand the earlier whole-main snapshot.

The actual appended **Entry 9** was independently extracted and read at substring SHA-256

`158cdccad054456a6c111288c9e1a9947475b8b50e3137920490369752f3bca4`.

The full AGATE changing-word continuation was read at Git blob **`bbfe19146b6de2ebaeb0028ab90e7a9c6e481d0a`**. This was required late-source uptake, not a new search or a mathematical computation. The reviewer did not coauthor the continuation or Entry 9's polynomial-gap corollary.

**Disposition: ACCEPT** the CNR5 native/minimizer/height/valuation acceptance and the absorption scope in §9.1, and **ACCEPT** the new stated implication in §9.2. The complete ONYX one-rise theorem and its finite numerical evidence remain with the separately named late peer review; no replay or duplicate full proof is claimed here.

### 7.1 The changing-word all-time benchmark is actually joined

For `K=3^(r-1)`, the elementary ternary congruence makes `t=(2^K+1)/3^r` a positive odd integer. Therefore `X=2^r t-1` has exactly `r` initial odd sources, and the odd-iteration identity gives

\[
T^j(X)=3^j2^{r-j}t-1\quad(0\le j\le r),
\qquad T^r(X)=2^K.
\]

Every subsequent distinct state is a halving power of two, followed by the known 1–2 loop. The stated `r<a<2r` and `K>=4r` ensure that the proposed power `Y=2^(K+r-a)` and both neighboring powers occur in this future, with `Y` reached at time `a`.

The source's exact ratio formula is correct. Its approximation and remainder bounds imply `4/5<X/Y<5/4`. This lies strictly inside the midpoint interval `(3/4,3/2)` in units of `Y`, making `Y` uniquely nearest among the powers. The same ratio gives error less than `X/4`, while every positive-time odd-rise state is more than `X/2` above the start. Thus the entire future, not merely a chosen endpoint, is covered. The start is odd and `Y` is even, so the error is nonzero.

The relative error estimate `O(1/r)` and bit-height expansion `3^(r-1)-r log_2(3/2)+o(1)` follow from that same formula. The elementary affine-gap check correctly bounds the normalized precision by `(a+1)/log_2 X` eventually. In the broader declared terminal grammar, divisibility by `3^r` first forces `K` odd, and the identity `nu_3(2^K+1)=1+nu_3(K)` forces `K>=3^(r-1)`. These are restrictions of the one-odd-run/power-terminal class, not universal height bounds.

### 7.2 Absorption does not turn an arbitrary finite witness into an all-time minimum

The order of inference in §9.1 is sound. First the native construction and the complete future establish the actual minimizing endpoint. Only then is its short attaining time placed inside the universal short-horizon theorem. A horizon containing a certified all-time minimizer has the same minimum error, so this application does not reverse the inequality between finite-horizon and all-time errors.

The minimizing word has a nonempty odd run followed by a nonempty even run. It is therefore a two-fragment word in `{0,1}`. In `{10}`, its `N-1` minimal fragments follow because every equal adjacent pair requires a cut and only the single `10` transition can be retained inside a fragment. The cited `N=O(log log X)` height/time relation places this count in `o(log X)`. Thus the alternative dictionary absorption has the right domain as well. Finite exceptional starts in the complete terminal class do not change this asymptotic argument, and their exact treatment remains in the separate ONYX receipt.

The resulting zero precision limit is shared theory applied to a certified family. The exact all-time identification, the vanishing relative error, and the elementary explicit envelope remain additional family information. No finite search list is promoted to a complete asymptotic description, and no positive limiting normalized precision is claimed.

### 7.3 The polynomial-gap rebound implication has the stated quantifiers

Fix `epsilon>0` and one licensed exponent `nu` with its positive global constant `c_W`. On the family in `(T3.R1)`,

\[
d_j=c_W(N_j+1)^{-\nu}=X_j^{-o(1)},
\qquad
\frac{E_j/X_j}{d_j}\le c_W^{-1}(N_j+1)^\nu X_j^{-\epsilon}\longrightarrow0.
\]

Hence `E_j/X_j<d_j/4` eventually, even if the times remain bounded. The global form bound already includes all small times. Also `0<d_j<=1`, as required by the accepted CNR1 implication. The zero-error case satisfies this hypothesis and is retained.

That implication yields a genuinely visited odd source, not a separately eligible integer:

\[
1\le m_j<\frac{2N_j(N_j+1)^\nu}{3c_W}=X_j^{o(1)}.
\]

An all-even path cannot satisfy the sufficiently precise branch, so existence of an odd source is not an additional assumption. The selected occurrence is before the endpoint and belongs to the same actual path. It need not be declared the global minimum for the following argument.

The original endpoint satisfies `Y_j>=X_j-E_j>=X_j/2` eventually. For any fixed `A>0`, the estimate `log m_j=o(log X_j)` then gives

\[
\log\frac{Y_j}{m_j^A}
\ge\log X_j-\log2-A\log m_j\longrightarrow+\infty.
\]

This proves `(T3.R2)` with the printed quantifiers and constants. It covers bounded as well as growing `m_j`; no convergence or monotonicity of the chosen low states is assumed.

The conclusion is a necessary superpolynomial rise along an actual remaining tail. It does not assert that such rises are impossible. A uniform polynomial future-peak bound would contradict this conditional branch, but none is imported. The wider time range comes from the stronger adopted polynomial separation; the mechanism is the same credited product/harmonic-height resource. Attaining times beyond the subpolynomial regime and the unrestricted all-time question remain outside this implication.

No correction remains after this late-source check. No additional optional source read or research execution is required by this receipt.
