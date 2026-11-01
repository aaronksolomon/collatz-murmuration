# QZREV2 independent review — Complete contracting blocks

Date: 2026-11-01 UTC. Reviewer: QZREV2, independent noncoauthor of QZALT2's argument.

Reviewed revision 2:

/workspace/scratch/760141ad51ea/sr02-quartz2/qz-nov01-contracting-block-boundary.md

Exact SHA256:

    8b2b4121e478f3c1c256b2734d353da137b169c00ce6c85fa11870e6d295b161

The original revision, SHA256 c07d4592b0543467c387405fefc838a14ae2e177300f53e1bec0533400ca6bdc, is preserved separately. This receipt approves the corrected revision only.

## Verdict

**ACCEPT CB.1–CB.3 and the restricted closest-return consequence.** The bound is uniform over all numbers and orderings of complete blocks from the fixed finite strictly contracting dictionary, with one terminal proper prefix. It applies to actual native realizations of that language.

**ACCEPT the conditional all-time consequence only when the actual entire future admits the stated complete-block parsing.** No unrestricted all-time bound or existence of such a parsing for a given dictionary is supplied.

**RESTRICT prior classification:** elementary contraction-semigroup reasoning; a narrower language than arbitrary phased fragments. Its removal of the block-count limit does not extend TOPAZ's all-contracting fragment theorem to unrestricted fragment count.

No mathematical correction remains in revision 2. No research computation or native trajectory execution was performed. Document hashes identify sources only.

## 1. Corrected early-set issue

Revision 1 allowed \(m_0=1\). For the dictionary \(\{0\}\), one then has \(A=1\), \(c=1/2\), \(R=B=0\); the early region \(m<m_0\) contains only the empty total word, which is excluded. Its displayed minimum defining \(\delta\) was consequently undefined.

Revision 2 explicitly chooses \(m_0\ge2\). Such a choice exists because \(0<c<1\) and \(A\) is fixed. The early region now includes \(m=1\) and the empty terminal prefix, hence every complete dictionary word. Its nonempty finite set and positive minimum are well-defined. This repairs the proof without changing the theorem's scope.

## 2. Uniform completed-block estimate

For every complete block,

\[
b_W\le(1-c_W)R.
\]

Positive slopes permit induction through compositions. If the accumulated coefficient is \(C\), the accumulated offset is nonnegative and at most \((1-C)R\). This proves CB.2, including \(m=0\), where \(C=1\) and the offset is zero.

This argument remains valid for an intermediate entrance below \(R\). It does not incorrectly replace a slope by a larger one in an expression whose \(x-R\) factor might be negative.

After the terminal prefix \(V\), the exact coefficient is \(\alpha_V C\), while its offset is at most

\[
\alpha_V(1-C)R+\beta_V\le \alpha_VR+\beta_V\le B.
\]

Since \(X>0\), \(\alpha_V\le A\), and \(C\le c^m\), the endpoint obeys

\[
Y\le A c^m X+B.
\]

The empty terminal prefix has \((\alpha_V,\beta_V)=(1,0)\), so complete-block endpoints are included. Every time inside a block is also included by taking that block's proper prefix. A full last block can always be counted among the complete \(W_i\), with empty terminal prefix.

For \(m\ge m_0\) and \(X\ge4B\), this gives \(Y\le3X/4\), and hence the stated gap \(X-Y\ge X/4\).

## 3. All early compositions, including expanding prefixes

There are finitely many choices with \(m<m_0\) and terminal prefix in the fixed finite prefix set. The total word is required to be nonempty. Its coefficient therefore has the form

\[
\alpha=3^a/2^n,\qquad n\ge1,
\]

and cannot equal 1 by prime factorization. This remains true when a terminal prefix expands and the complete blocks contract; exact equality of the total multiplier is still impossible.

The finite minimum \(\delta=\min|\alpha-1|\) is thus positive. Every offset in this part of the language lies in \([0,B]\), so

\[
|Y-X|=|(\alpha-1)X+\widetilde\beta|
\ge|\alpha-1|X-\widetilde\beta
\ge\delta X-B.
\]

This estimate handles both signs of \(\alpha-1\) without presuming the endpoint is below the start. The stated condition \(X\ge2B/\delta\) gives \(|Y-X|\ge\delta X/2\).

The source's \(\eta=\min(1/4,\delta/2)\) and \(X_0=\max(3,4B,2B/\delta)\) therefore cover every allowed composition. An integer ceiling can be used for \(X_0\), but is not required when the hypothesis is an integer \(X\) exceeding a real threshold.

Zero remainders cause no singularity. If \(B=0\), both size conditions involving \(B\) are automatic, \(R=0\) is allowed, and the corrected finite minimum remains positive. In particular the dictionary \(\{0\}\) is handled correctly.

## 4. Closest-return and all-time quantifiers

For a native observed word in the language, all of its positive-time prefixes remain in the language. Therefore the bound applies to every intermediate time, rather than only block endpoints.

When the restricted set of observation times is nonempty, its first-step time is also present. For \(X>2\), that first-step miss is strictly below \(X\). Combined with CB.1, the restricted minimum lies in \([\eta X,X)\). Its precision is consequently nonnegative and at most

\[
\frac{\log(1/\eta)}{\log X},
\]

so it tends to zero. Arbitrary selected endpoints have the same upper precision bound but can have negative precision; no convergence-to-zero claim for all such selected endpoints is needed.

If the entire actual future has the stipulated parsing, every positive time is covered, proving the all-time conclusion. Otherwise later times outside the language remain unrestricted. No convergence or absence of unknown cycles is assumed. Exact returns are possible inputs and are excluded only above the stated dictionary-dependent threshold within this language.

## 5. Nonvacuity

For every finite repetition \(W^m\), the standard finite parity-cylinder property gives arbitrarily large positive native representatives. Thus unrestricted finite block count is a genuine domain, not an empty assertion. This does not guarantee an infinite parsing for every dictionary.

The supplied whole-future example also checks. For \(D=\{0,10\}\) and \(X=(4^r-1)/3\), \(r\ge2\), the entrance is an odd integer and

\[
T(X)=2^{2r-1},\qquad T^2(X)=2^{2r-2}.
\]

Thus the first complete block is 10. Single zero blocks then reach 1, and repeated complete 10 blocks give the known \(1,2\) cycle. Both dictionary maps are strictly contracting. This is a nonvacuity example, not a universal parsing assertion or a high-precision family.

## 6. Fresh TOPAZ comparison and the precise boundary

I inspected TOPAZ2/03's signed-drift continuation at repository blob

    bf45d70cbb055596fa5304d4808713af13a51625

with local source SHA256

    e98f00c98ef1e7c43952abbed30f3d326c482b84bdfe4f553d11f32feae7b911

Its Entry 7.3 concerns arbitrary phased periodic fragments from an all-contracting fixed dictionary. T3.D4 gives near-return duration \(N=O(q)\); T3.D6 gives a constant relative gap for each fixed fragment count, and the subsequent text treats controlled growing counts. Those statements do not assert a single constant relative gap over unrestricted fragment count.

The reviewed complete-block theorem permits unrestricted block count by keeping each interior block whole. This is a substantive restriction of the language. Its common fixed-point ceiling directly bounds all complete-block compositions, so an independent logarithm estimate or count-dependent phase overhead is unnecessary.

The distinction is essential. For the single contracting period 10, arbitrary phased one-bit fragments include both 1 and 0 and can represent every finite binary word. In particular they represent the already reviewed power-target minimizing words, whose actual relative errors tend to zero. Thus a count-unrestricted constant relative-gap theorem for that broader phased-fragment class would be false.

A dictionary containing expanding complete blocks is likewise outside the proof. The argument does not classify every mixed dictionary or assert that affine coefficient balancing supplies native joins. A dictionary varying with the start also changes \(R,A,B,\delta,m_0\), so no uniform constant can be carried through that substitution.

The application to a fixed collection of contracting signed-unit witness words is therefore legitimate at precisely the complete-word language. It does not verify ONYX's finite enumeration, preserve the unit miss under concatenation, or establish complete-future parsing for those particular witness words.

## Final status

**ACCEPT corrected revision 2 at the pinned hash, with the complete-block, fixed-dictionary and whole-future qualifications above.** The original empty-set defect has been resolved. The result is an elementary scoped failure of that concatenation attempt, not a new conserved resource or an unrestricted Collatz theorem.
