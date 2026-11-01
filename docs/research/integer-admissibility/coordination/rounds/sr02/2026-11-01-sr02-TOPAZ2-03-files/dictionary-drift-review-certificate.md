# Independent review — signed native dictionary drift

Date: 2026-11-01. Reviewer: internal `/root/repair_certificate`, assisting the existing TOPAZ2 identity. I did not coauthor the signed-drift extension or the first-descent fragment-count composition reviewed here. I previously authored the separate short-horizon proof; this receipt does not independently review that authored work. No research computation, trajectory replay, parameter scan, or formal verification was executed. Source reads, extraction, and hashing identify the reviewed text. The output path was checked absent before creation.

## 1. Sources and disposition

**ACCEPT** all six sections of [dictionary-drift-proof.md](dictionary-drift-proof.md), at SHA-256

`c8f6d55cec6ae9c617553efb4dd654924259340eb72ecd81f471f2439c37b0f4`.

**ACCEPT** the matching condensed Entry 7, including its same-path first-descent composition, in [TOPAZ2/03](../2026-11-01-sr02-TOPAZ2-03-work.md). The section from its `## Entry 7` heading through its current end has independently checked SHA-256

`a28d14e0db705f42af2a2f534722ac20da51915a80ea3ea040f3f43cb8b7f4b0`.

The initially delivered drift source had SHA-256 `d3bb359ecdcd8e2b1ce9fc1a3405d0659afe314a3bc632b8d95c4e0ad5ca4732`. Two requested wording clarifications in §5 are resolved in the accepted successor: the entrance residue has its canonical representative, and local sharpness is explicitly distinguished from sharpness within the guarded near-return class. No mathematical correction to D1–D16 was needed.

Dependencies reused at their existing scope:

- The corrected finite-dictionary core, Git blob `493c45ede0891b65f81b23ca412e3d2fb184d01a`, SHA-256 `641fddea28df975d7ea6dfee0baa1cb6e5184e7131dd7a49b13defacafd42e1d`. Its complete class, zero-dividend guard, metric definitions, and polynomial precision transfer were separately reviewed in [finite-dictionary-precision-review.md](finite-dictionary-precision-review.md).
- Entry 6's corrected first-descent section, substring SHA-256 `64b5d5ba52e86427c193422866bc6dd076876706a05867d937c57a0cb40e1d73`. The separate noncoauthor [first-descent-review.md](first-descent-review.md), SHA-256 `e438372162d1188dbaf140d674a4f0d46a548440a7f462ba208191c8ca019548`, accepts FD1–FD3 and their first-descent scope. This receipt checks their additional composition with the dictionary bounds.

This is a mathematical acceptance of the pinned artifacts. It does not assign canonical status or certify external novelty.

## 2. The native signed estimate handles the vulnerable contracting branch

The dictionary is finite, nonempty, fixed independently of the path, and consists of nonempty binary periods, with their rotations. Each period has nonzero drift because `3^u=2^ell` is impossible for `ell>=1`. Thus the split into `g>0` and `g<0` is exhaustive; the latter means that every period contracts with a fixed positive gap.

For a period with `D=2^ell-3^u`, exact affine conjugacy gives

\[
2^{\ell r}\bigl(D F_P^r(x)-\rho\bigr)
=3^{ur}(Dx-\rho).
\]

If the displayed periods are native, the endpoint is an integer. Coprimality of 2 and 3 proves D4. If the dividend is nonzero, its absolute value is at least `2^(ell r)` and at most `A(x+1)`. Consequently D5 is valid, including its explicitly separate `r=0` case.

If the dividend vanishes and at least one full period is traversed, that actual native path has returned to the same integer entrance. Determinism then traps its entire future in that periodic orbit. Each phase is a fixed point for the corresponding rotated period. A positive fixed point requires contraction, and all these phase states are bounded by the defined `B`. The global endpoint satisfies `Y>X/2>B`, so this branch is impossible on the guarded path. This includes hypothetical nontrivial dictionary-period cycles; their nonexistence is never presumed. A zero dividend with no full period traversed needs no trap argument, because the short-fragment estimates already apply.

The shift `K` is correct. For an expanding period, writing its fixed point as `-rho/(3^u-2^ell)` shows that the shifted additive term in the iterated map is nonpositive. This gives D6. For a contracting period with fixed point `xi`, D5 gives

\[
\alpha^r(x+K)\ge 1/A,
\qquad
(1-\alpha^r)(\xi+K)
\le A(\xi+K)\alpha^r(x+K).
\]

Adding the homogeneous term proves D7 with the printed `J=1+A(xi+K)`. In particular the argument works for native entrances below `xi`; it does not assume the large minimum it later proves.

For a fragment `h=ell r+s`, the complete-period part is followed by at most `ell-1` bits. The shifted one-bit height increase is at most `beta=log_2(3/2)`. Hence the remainder contribution is exactly bounded by `s(beta-g_P)`, which is nonnegative because `u<=ell`. Maximizing this finite overhead proves D8–D9. The same nonzero gate yields D10; for `r=0`, the bound follows from `h<=ell-1`. All phases and short pieces are included.

## 3. Positive drift: uniform constants and the actual minimum

For `g>0`, the proposed `V=C_0+C_1/g` satisfies `gV=gC_0+C_1`. Therefore D9–D10 imply

\[
H_{\rm out}+V\le(1+g)(H_{\rm in}+V).
\]

Also `V>=C_0`, so each length is at most its incoming shifted height. Summing the geometric envelope proves D12, with base `R=1+g`. All constants depend only on the fixed dictionary and remain uniform as the allowed fragment count grows.

Cutting at the actual whole-path minimum leaves at most `q` pieces: truncate the containing fragment and discard earlier fragments. It does not create `q+1` pieces. The truncated first piece remains a permitted arbitrary-phase periodic fragment. The zero-dividend gate on this tail still uses the original final endpoint `Y>B`; it does not require the minimum itself to exceed `2B` or the minimum-to-end segment to be a near return to its own start.

Applying the height envelope to this tail and using `H(Y)>H(X)-1` gives the displayed intermediate bound with `theta=R^(-q)`. The estimate `M+K<=(1+K)M`, valid for positive integer `M`, then gives D13 with the printed conservative constant. A minimum at either endpoint causes no gap; an empty tail is covered by the identity map and the same upper envelope.

The frozen core's precision transfer consequently applies with this smaller dictionary-specific base. In the growing-count regime, `R^q<=(log X)^(1-delta)` gives the stated length and minimum scales, and hence the stated selected precision upper bound. An arbitrary selected precision can be negative; only a positive near-return precision or the defined restricted closest statistic is asserted to converge to zero. Exact returns remain in the error domain and are eventually excluded in the stated regimes.

For A/B, the maximum average drift comes from the length-four, weight-three period, giving `R=3 log_2(3)/4`. This agrees with the already reviewed optional A/B refinement. It is not an additional improvement to that appendix's constants.

## 4. All-contracting dictionaries: the linear-time and elementary bounds

With `g=-chi<0`, summing D9 over the same path gives

\[
H(Y)-H(X)\le-\chi N+C_1q.
\]

The near-return guard makes the left side greater than `-1`, proving the strict bound D14. Every contracting period has `J>1`, so the stated `C_1>0` is justified. On the actual minimum-to-end tail, dropping the nonpositive length term gives D15. Neither argument assumes that all visited states lie above rational fixed points.

For any binary word of positive length `n`, appending a bit gives the numerator recurrence

\[
\rho_{j+1}=3^{b_j}\rho_j+b_j2^j.
\]

At each step, choosing the bit one maximizes this expression and preserves monotonicity in the preceding numerator. The all-one word has numerator `3^n-2^n`; hence `0<=rho<3^n` for every word. Also `3^u-2^n` is a nonzero integer. For `n<=L_q` and `X>=2*3^(L_q)`, the reverse triangle inequality therefore gives

\[
\frac{|(3^u-2^n)X+\rho|}{2^n}
\ge\frac{X-\rho}{2^n}
\ge 2^{-(L_q+1)}X.
\]

D14 licenses the length bound only in the near branch. The far branch has `E>=X/2` directly, which is enough for D16. Thus D16 covers the full selected-path class under its explicit symbolic threshold, without a logarithmic-form import. It handles exact return by contradiction rather than deleting it.

For fixed `q`, D16 gives the claimed restricted closest rate `O(1/log X)`. For `q=o(log X)`, one has `L_q=o(log X)`, so the threshold `X>2*3^(L_q)` eventually holds and the elementary selected precision upper bound is `o(1)`. The draft correctly acknowledges that, after D14, the same domain is already covered by the universal short-horizon result. The new ingredient is the signed native drift and its linear-time consequence, not an independent additional obstruction.

The small linear regime `q<=a log_2 X`, with fixed `a<1/C_1`, also checks: D14 gives `N=O(log X)` and D15 gives a positive-power minimum. The existing polynomial detuning estimate dominates the correction budget on that same path. Consequently represented fixed-positive-precision families, including exact returns, require `q=Omega(log X)` here. This is a necessary condition, not a construction or an optimality claim.

## 5. The two controls in §5 have their claimed limited force

For the local cylinder lift, the canonical choice `0<=a_r<2^n` gives `2^n<=X_r<2^(n+1)`. The native entrance residue exists uniquely because the affine slope numerator is odd modulo `2^n`. Final integrality forces the prescribed first parity bit, and induction then forces every subsequent bit; this is an actual positive integer path.

Writing the iterated affine map shows that its output is bounded above and below by fixed positive multiples of `3^(ur)` when `u>0`. The additive correction is uniformly bounded in the contracting case and has size `O(alpha^r)` in the expanding case. Thus the two printed height asymptotics hold. If `u=0`, the repeated period is all zero, its canonical residue is zero, and the displayed lift reaches 1, so the bounded-height case is also valid. Any contracting fixed-root coincidence is excluded for all sufficiently large `r`, since the entrance tends to infinity while the fixed root is constant.

It follows that the unrestricted nonzero-gate fragment class attains `g_P n+O(1)` and, for a maximizing expanding period, the one-fragment height ratio tends to `1+g`. The corrected prose expressly limits the sharpness to that local class. These generally far endpoints establish neither optimal near-return precision nor a sharp near-return multi-fragment bound.

For the `{10}` nonvacuity control, take positive integer `u`, put `N=ceil(u log_2 3)`, and let `v=N-u>=1`. Irrationality of `log_2 3` gives `1/2<3^u/2^N<1`. Native entrance lifts exist in one residue class modulo `2^N` and are unbounded. At sufficiently large lifts the fixed positive affine intercept is smaller than `(1-3^u/2^N)X`, proving `X/2<Y<X`.

The word `1^u0^v` has only one adjacent unequal pair, its unique `10` boundary. A periodic `{10}` fragment is alternating. Therefore no fragment can have length at least three, and at most one fragment can have length two. Every decomposition needs at least `N-1` fragments; using that boundary as one two-bit piece and every other bit as a singleton attains the bound. This proves the exact minimum `N-1`, including `u=v=1`. It demonstrates nonvacuity at unbounded lengths, without supplying a high-precision family.

## 6. Entry 7's first-descent composition is valid

Fix `epsilon>0` and let

\[
a_\epsilon=\min\{\epsilon/\nu,1/(\nu+1)\}>0.
\]

For a family with `N<=tau(X)` and `E<=X^(1-epsilon)`, the reviewed FD2 gives `N>=c X^(a_epsilon)` eventually. The conversion from `N+1` to `N` changes only the eventual positive constant. These errors are eventually below `X/2`, so the dictionary near-return bounds are applicable on precisely the same path.

In the expanding-dictionary case, D12 implies `N<=C R^q log X`, with `C` depending only on the fixed dictionary. Thus every representation satisfies

\[
q\ge a_\epsilon\log_R X-\log_R\log X+O(1).
\]

This is the first line of the condensed table. In the all-contracting case, D14 gives

\[
q>\frac{\chi}{C_1}N-\frac1{C_1}
\ge c'X^{a_\epsilon}
\]

eventually after reducing the positive constant. Taking the minimal representation count preserves both conclusions. For unrepresentable words the convention `q_min=+infinity` makes the inequalities harmless.

For an exact return whose proper states are all at least the displayed start, FD3 supplies the exponent `1/(nu+1)` directly, so the stated exact-return specialization follows. The source-height condition concerns only indices before the endpoint: it includes a final first descent but does not cover a later return after an earlier descent. An arbitrarily rooted cycle is not silently rerooted into this domain.

These are valid compositions of reviewed resources. They neither construct high-precision paths nor add an independent logarithmic-demand charge.

## 7. Final scope boundary

All intermediate length and minimum bounds retain `X>2B` and `E<X/2`. Only final error inequalities extend to far endpoints by the trivial branch. The dictionary remains fixed. The source retains the hypothetical periodic zero branch, the actual whole-path minimum, nonempty admitted-time sets, the distinction between selected and closest precision, and the direction `E_*<=E_dictionary,q`.

The result therefore does not lower-bound the unrestricted all-time closest error, prove a Collatz basin statement, supply an unrestricted high-precision counterfamily, or establish a new fixed-SR02-row exclusion. No numerical onset, peak cap, global period floor, or external novelty is certified here. The finite-dictionary drift theorem and its first-descent composition are accepted exactly within their pinned domains.
