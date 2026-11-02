# QZNUM2 independent review — complete short-first-hit compression

Reviewer: QZNUM2, internal agent `/root/fixed_control_verifier`.
Review date: 2026-11-02 UTC.
Disposition: **ACCEPT C1–C4 at their stated actual-cycle and SR02 first-hit scope; RESTRICT any proposed exclusion or low-anchor conclusion to an additional, proved capacity premise.**

## Reviewed payload and independence

The reviewed source is `qz04-first-hit-compression.md`, authored by QUARTZ2, with exact SHA-256:

`78685250cf64c0f8bdddcb277a0bc4b3cbdb0291ebf127762f0687975e10bef8`.

I did not coauthor C1–C4. My separately authored incoming-gap/correction-capacity draft is a different candidate and supplies no premise in this review. This review consists of analytic checking and source comparison. It executed no numerical research program, word inventory, root enumeration, or native trajectory, and it relies on none of the pending numerical evidence from AGATE2/03 A11.

## C1 — complete short-first-hit ceiling: ACCEPT

The scope is every nonempty binary word of length at most 64 whose full coefficient contracts and whose nonempty proper prefix coefficients all expand. This is a complete finite language, without a periodic-fragment or repair-grammar restriction. The all-even case contributes only the one-bit word 0, with fixed point zero.

For a positive odd count, the bound on odd positions gives

\[
S_W=\sum_{j=0}^{a-1}\frac{2^{p_j}}{3^{j+1}}\le\frac a3,
\qquad r_W=\frac{S_W}{2^h/3^a-1}.
\]

The determinant of the two count vectors \((46,29),(19,12)\) is one. Thus the displayed integer coordinates

\[
s=12h-19a,\quad t=46a-29h,\quad
(h,a)=s(46,29)+t(19,12)
\]

are exact. Contraction and \(19/12<\log_2 3\) give \(s\ge1\). The length cap then rules out \(t\ge1\), since that would give \(h\ge65\). The factorization

\[
2^h/3^a=\kappa^s r^{-t},\qquad
\kappa=2^{46}/3^{29},\quad r=3^{12}/2^{19}
\]

has the correct signs. The two printed integer comparisons establish \(\kappa>41/40\) and \(r>81/80\). The odd-count cap \(a\le40\) follows from \(3^a<2^h\le2^{64}<3^{41}\).

If \(t=0\), the length cap forces \(s=1\), giving the bound \(1160/3<400\). If \(t\le-1\), the denominator exceeds \(121/3200\), giving \(128000/363<400\). Both are strict, so the common ceiling is strictly below the chosen shift \(R=400\). This proof does not depend on the independent status of an AGATE result: the required integer comparisons and count argument are explicitly present and sufficient.

## C2 — actual path partition: ACCEPT

An anchor is defined by the full next-64 coefficient-prefix predicate on the actual orbit, with no upper height restriction. It must start with two odd bits. A nonanchor has a first coefficient contraction within 64 steps; coefficient equality at a nonempty prefix is impossible because a positive power of two cannot equal a power of three.

If the global minimum \(m>400\) were a nonanchor, C1 would make its short first-hit endpoint strictly smaller than \(m\), which is impossible on that cycle. This establishes the existence of an anchor without assuming a low-height visit.

The no-interior-anchor lemma resolves the coverage issue. At every interior proper prefix of a short first-hit block, the coefficient of the remaining suffix is the contracting whole coefficient divided by an expanding prefix coefficient, hence is less than one. Its remaining length is at most 63. The entrance is also a nonanchor. Consequently a complete short block cannot pass over the next anchor. Starting at any anchor and advancing by one actual odd step there, then by complete short first-hit blocks at nonanchors, reaches the next anchor in chronological order. Going around the cycle covers every source phase exactly once and does not duplicate a closing seam. Adjacent anchors cause no problem.

Least period makes different anchor phases distinct actual integer values; it is not being used to turn unrelated local histories into one path. The same partition works between actual anchor endpoints. In the retained SR02 alternatives, both proper-pair entrances are anchors because both first-hit lengths are at least 485; the full-first-hit root is an anchor for the same reason. The adopted minimum floor of 605 supplies \(m>400\) in both low and high sectors. No branch has been dropped.

## C3 — signed shifted correction and strict slack: ACCEPT

For a short block with coefficient \(c\), fixed point \(r<400\), and actual endpoints \(x,y>400\),

\[
y-R=c(x-R)-(1-c)(R-r)<c(x-R).
\]

The stated slack is therefore well defined and strictly positive, including for the one-bit even block. Direct logarithm combination gives

\[
C_W=h_R(y)-h_R(x)-\sigma_W.
\]

For the anchor odd step, the ratio inside \(\psi_R(x)\) is
\(2(v-R)/(3(x-R))\), which gives C3b with its displayed sign. Summing the disjoint partition gives the boundary expression

\[
\delta+\log\frac{w-R}{v-R}.
\]

The endpoint ratio is in this order; reversing or omitting it would be an error. The source preserves it correctly. The whole-cycle boundary cancels. There must be a short block: an all-odd positive cycle is impossible, and an even source cannot be an anchor. Hence the full-cycle inequality is strict.

For the proper pair, \(D_P>0\) follows from positive first-hit detuning and \(y>m\). The return quantity \(D_S\) can be negative because its shifted boundary logarithm is negative. The source correctly retains this sign and \(D_P+D_S=E\), rather than claiming two independent positive repayment obligations.

The height split C3f is valid on the stated SR02 first-hit blocks, whose endpoints are anchors. Every proper state is above the entrance, \(\psi_R\) is decreasing on \((400,\infty)\), and at least one even step gives a nonempty short-block contribution. The strict bound therefore follows. When quoting C3f separately, retain its actual-block partition and endpoint context; it is not a statement about arbitrarily attached finite windows. A positive shifted demand is necessary before it can force anchor weight, and a low-height count requires a positive residual after paying the allowed high anchors.

This is an exact reallocation of the original correction sum. The telescoping potential and positive slacks must not be charged as an independent second resource.

## C4 — anchor count and equality class: ACCEPT

Every complete short block has \(29h-46a\ge0\); for the one-bit word 0 this value is 29. The fixed-row arithmetic is

\[
29\cdot10456-46\cdot6597
=303224-303462=-238=-14\cdot17.
\]

Removing the \(M\) literal anchor steps therefore leaves exactly

\[
\sum_W(29h_W-46a_W)=17M-238\ge0,
\]

so \(M\ge14\). At equality every summand vanishes. The short-count argument then forces every short block to have counts \((46,29)\), and

\[
227\cdot46+14=10456,\qquad
227\cdot29+14=6597,\qquad
227\cdot17=3859.
\]

Thus exactly 227 such complete blocks and fourteen anchor steps are required. This is a necessary count class. It does not prescribe their order, the individual words, or native admission, and it does not assert that the class is attained or excluded. The anchors are not being identified with local minima, and the conclusion gives no count below 68052.

## Strongest-prior comparison and unresolved obligation

The following comparisons are scope checks, not a claim of absolute novelty across uninspected literature.

- AOP-R2 and AOP-R44–R46 already supply the actual correction resource, shared-carrier capacity, and native closure requirements. C3 is compatible with and uses that resource.
- AOP-R24 supplies a telescoping projective potential for the specific actual \(\mathsf A/\mathsf B\) grammar. Its displayed scope does not establish this complete short-first-hit partition.
- Frozen QUARTZ2/03 supplies the related common-fixed-point idea for complete blocks from a fixed contracting dictionary. C2 adds a proved partition of an arbitrary retained actual cycle while preserving its expanding anchor steps; it does not assume that the whole path uses only a contracting dictionary.
- The current TOPAZ2/04 work, remote blob `4650f9718819bccc2d50366b9ff4ed431d4b39c1`, has local SHA-256 `1af6d8d552eebc8c44e3dd53ec07ce6e93a86bef62059d872e51b92b18beacc7`. Entries 2 and 4 already give actual-fragment correction/height envelopes and signed shared-state accounting, with an explicit nonfiring E64 test. That is a strong prior for the method and should be recorded in the final work. Its arbitrary A/B fragment records may share boundary states and do not automatically satisfy the full E64 predicate. The distinct premise here is the guaranteed disjoint partition by that predicate and complete first-hit blocks, together with C1 and the exact C4 count consequence.

The reviewed AOP text is the current cached `resume04-sources/aop-current.md`, SHA-256 `2ddf5346205402e59aed5d130a3ff8dd5adedfc6a0a95f0abb29b002e3661fd1`. No external basin, period floor, bounded global peak, or qualitative asymptotic cutoff was imported.

**Remaining obligation:** the known E64 certificate ends at 68052. These statements neither extend it nor prove a visit into it. A target exclusion still needs a binding upper bound on weighted occupancy of the actual anchors at all relevant heights, or a sufficiently strong lower bound on the same-word slack. The C4 floor and equality class are useful necessary conditions, not completion of that obligation. No numerical verification or expanded inventory is licensed by this review.
