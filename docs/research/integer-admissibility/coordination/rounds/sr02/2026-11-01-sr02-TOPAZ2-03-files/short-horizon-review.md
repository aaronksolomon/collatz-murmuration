# Independent review — complete native logarithmic horizon

Date: 2026-11-01. Reviewer: internal `/root/repair_review`, assisting the existing TOPAZ2 identity. The reviewer did **not** coauthor the theorem or its proof. No mathematical research code, parameter scan, trajectory execution, or formal check was performed. Source reads and a file checksum were the only execution used in this review.

## 1. Exact source and disposition

Reviewed source: [short-horizon-proof.md](short-horizon-proof.md), authored by `/root/repair_certificate` for TOPAZ2/03. The exact delivered snapshot, including the prepublication acknowledgment in §7, has SHA-256

`6f21d685aae5b2ed570d39462570b735d827a464b7502edd40899e046baa0597`.

The mathematical text in §§1–6 was first reviewed at SHA-256 `981068583311bde11b32ad0fcfba4c37172921f8fd577f8472171ed05bcb8da5`; the subsequent source read verified the acknowledged successor. This review covers the delivered successor as a whole.

**Disposition: ACCEPT**, within its stated asymptotic finite-horizon scope and with the cited proved Wu–Wang input. No mathematical correction is required. In particular, the proof is uniform over all positive integer starts large enough for the stated threshold and all their native parity words at all times in the horizon. It does not assume a bounded fragment count, first descent, a positive detuning sign, or a minimum-rooted start.

The accepted statement is as follows. Put

\[
\lambda=\log_2 3,\qquad \beta=\lambda-1,\qquad
\eta=\frac{\beta}{\lambda},\qquad
\nu=4.1163051+\sigma.
\]

For fixed `sigma>0` and fixed `0<c<1/eta`, let `L=floor(c log_2 X)`. Then, for all sufficiently large positive integer `X`, simultaneously for `1<=k<=L`,

\[
|T^k(X)-X|\ge\frac{X}{4L^\nu}>0.
\]

Consequently the actual finite-horizon minimum is positive and its normalized precision tends to zero. The proof supplies no evaluated starting threshold, no assertion at `c=1/eta`, and no optimality claim for that constant.

## 2. Same-path minimum: both resource budgets are valid

The shifted coordinate `S=x+1` has the exact branches

\[
S_{\rm next}=(S+1)/2\quad(x\text{ even}),\qquad
S_{\rm next}=3S/2\quad(x\text{ odd}).
\]

Every state is positive. Thus an even step loses at most one binary logarithmic unit, while an odd step gains exactly `beta` units. Before an occurrence of the actual minimum `M`, retaining only the possible losses gives

\[
e_-\ge\log_2\frac{X+1}{M+1}.
\]

After that occurrence, retaining only possible gains gives

\[
o_+\ge\frac1\beta\log_2\frac{Y+1}{M+1}.
\]

The two counted sets are disjoint portions of the same `k`-step segment, so `e_-+o_+<=k` is valid. The proof does not spend either step twice. The right-hand logarithms are nonnegative because `M` is the actual minimum including both endpoints. Endpoint minima and an empty side of the split cause no exception.

Adding and solving for `M+1` gives exactly

\[
M+1\ge 2^{-\eta k}(X+1)^\eta(Y+1)^{1/\lambda}.
\]

The weights sum to one, and the coefficient of `k` is `eta=beta/(beta+1)`. The alternative whole-path count argument is also correct: the two independent bounds using total even count `z` and total odd count `u` imply the displayed weaker minimum-endpoint bound because `min(z,beta u)<=eta(u+z)`. The weighted form neither assumes nor needs a particular odd density.

For `|Y-X|<X/2` and `k<=c log_2 X`, the source's convenient consequence

\[
M+1\ge\tfrac12X^{1-\eta c}
\]

is valid. With `theta=1-eta c>0`, eventual conversion to `M>=X^theta/4` is safe. This is precisely where the strict inequality `c<1/eta` is needed. There is no hidden peak-height or convergence assumption.

## 3. Diophantine separation is uniform over small and large times

The primary Wu–Wang Theorem 1 concerns the absolute three-integer form `p+q1 ln2+q2 ln3`. Both the parent and this reviewer inspected the actual theorem text in the publisher search retrieval; the canonical source and exact primary citation are recorded in [source-prior-memo.md](source-prior-memo.md). Its application with `p=0`, `q1=k`, `q2=-u` has coefficient height `k` for all `0<=u<=k`.

The proof properly distinguishes two ranges. Above an eventual threshold it has `|k ln2-u ln3|>=k^(-nu)>=L^(-nu)`. Below that threshold there are only finitely many pairs, and none has zero form, since `2^k=3^u` is impossible for `k>=1`. Their positive minimum `d0` eventually exceeds `L^(-nu)` as `L` grows. This establishes the same lower bound uniformly for every time in the horizon, including a bounded minimizing time.

No inference of the form “large start implies large selected time” is used. The degenerate counts `u=0` and `u=k` are included, and the absolute-value theorem avoids silently imposing a contracting row. The source correctly leaves both the effective theorem threshold and `d0` unevaluated.

## 4. Pressure comparison and exact return

The product identity is exact on this same actual native path:

\[
\ln(Y/X)=C_k-(k\ln2-u\ln3),\qquad
C_k=\sum_{x_i\text{ odd}}\ln\left(1+\frac1{3x_i}\right).
\]

Its elementary bound `0<=C_k<=k/(3M)` gives, in the close-endpoint case,

\[
C_k\le\frac{4L}{3X^\theta}=o(L^{-\nu}).
\]

The little-oh assertion is uniform over all `k<=L`, since `theta>0` is fixed and `L=O(log X)`. Enlarging the start threshold therefore makes `C_k<=L^(-nu)/2` simultaneously for all those paths. The reverse triangle inequality gives `|ln(Y/X)|>=L^(-nu)/2` regardless of the detuning sign. On `Y/X` between `1/2` and `3/2`, the logarithmic mean-value estimate is `|ln(Y/X)|<=2|Y-X|/X`. The constant in SH1 follows.

If `|Y-X|>=X/2`, the same SH1 bound is immediate once `L>=1`. Thus the cases exhaust the whole domain. In particular `Y=X` remains inside the close-endpoint case and leads to a contradiction; exact return was not excluded by definition or by an unproved assumption.

The minimum over all times in the horizon inherits the bound. Its precision is actually positive, not just bounded above, because time one qualifies and for `X>2` has error strictly between zero and `X`. Hence the displayed upper bound tending to zero establishes the genuine limit for `Q(X;E_L)`.

## 5. Supplied control families and measurement claims

The QUARTZ2/02 Q3-C application is licensed by its printed inequality `X_A>=A 2^N`. Therefore `N<=floor(log_2 X_A)`, and SH1 with `c=1` controls every positive time in the entire observed `N`-step path. This is a whole-path finite-horizon conclusion, not merely a computation at its first-descent endpoint. It gives no statement about later times. The source's use of Q3-C is consistent with the pinned original blob `514737650c76d625a2bf86266f62ea0635e9ee70`.

The JASPER2/04 two-run comparison is also correct on its stated family. In `1^u0^z`, proper odd-run states increase and proper even-run states decrease; the two potentially closest proper states are the first odd output and the last pre-endpoint state `2y`. Since `y/X>604/605`, the first odd output is farther from `X` than the endpoint. Thus the finite-path minimum is `min(X-y,2y-X)`, and `y/X>2/3` makes the endpoint uniquely closest. This uses the native and monotonicity premises of the source, not a generic first-descent principle.

The all-time restriction is essential: `E_L>=E_*`, so the accepted lower bound for `E_L` does not lower-bound `E_*`. A hypothetical family attaining a fixed positive normalized precision must use times beyond each admissible logarithmic horizon eventually, but the theorem neither constructs nor excludes such later witnesses.

## 6. Strongest prior and independence boundary

The exact delivered §7 was read against the full **AGATE2/04** source, blob `b28caa98be8d769835f87cc8a8aa1ee36b33df9a`. Its CNR2.1 has the same weighted two-endpoint depth estimate, CNR1 the same pressure-versus-depth transfer, and CNR2.7 the same complete logarithmic-horizon domain and threshold. The delivered acknowledgment is therefore necessary and accurate: this is an independent convergent derivation of that mechanism. The quantitative distinction is the adopted Wu–Wang polynomial separation, yielding the stronger rate `Q_L=O(log log X/log X)` in the displayed bound. The reviewer makes no external novelty claim and does not certify AGATE2/04's separate benchmark through this review.

The classical fixed-run exact-cycle prior and the canonical IATI mechanism comparisons are preserved in the separate source memo. The product identity and logarithmic-form import are inherited ingredients, not newly discovered obstructions or additive independent charges. This review is independent of authorship of SH1–SH2 and of the finite-dictionary theorem; it is not a canonical adoption action or a review of unprovided later text.
