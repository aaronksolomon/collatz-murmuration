# Independent review — same-cycle native fragment correction

Date: 2026-11-01. Reviewer: internal task capacity_audit. Material author: internal task capacity_theory; root supplied the selected 32-bit calibration and the strengthening that counts only positive-correction short fragments. The reviewer did not author the proof.

## Exact reviewed text and verdict

Reviewed [fragment-correction-theory.md](fragment-correction-theory.md), SHA-256:

    f16e1205ba99d0dcf12de709b5503b752a21f2b207086c886987dc632fa6db40

**ACCEPT FC2–FC12, at the exact stated hypotheses and necessity-only scope.** In particular, accept the joint length/minimum envelope FC9 and FC11's count of short fragments that contain an odd source, for every circular A/B representation of an actual target cycle.

FC1 is the inherited cycle product, not a new theorem. The phase-potential identity FC4 and seam sum FC6 re-express that same product. Their algebra is correct, but they cannot be charged as additional costs. The genuine scoped conjunction in FC9 is that native admission bounds the same endpoint that limits the fragment's correction. No full-row exclusion, uniform upper bound on available short pieces, or low-state visit count follows.

No numerical execution was used in this analytic review. The separately preregistered calibration and its independent arithmetic execution are recorded in [short-carrier-independent-receipt.md](short-carrier-independent-receipt.md).

## 1. Phase identities and endpoint positivity

For an outgoing bit \(b\), FC3 is equivalent to
\[
2c_{\rm next}=3^b c_{\rm now}-b.
\]
The A shifts \(19,23,29,38\), divided by 11, satisfy the three odd transitions and the final even transition. B's shifts \(-1,-2\) satisfy its odd and even transitions.

Their product through any contiguous fragment gives
\[
y+s_{\rm out}=(3^v/2^h)(x+s_{\rm in}).
\]
The actual unshifted product through the same fragment gives correction
\(\log(y/x)-v\log3+h\log2\). Substitution proves FC4 for arbitrary phase and arbitrary incomplete length; no leftover-bit correction is missing.

For A, the terminal potential is strictly positive. Dropping it gives FC5A with a strict inequality even when the fragment contains no odd source. For B, \(x,y\ge m>2\) makes both shifted arguments positive. The entrance potential is strictly negative, so dropping it gives FC5B, again strictly. The actual correction is nonnegative because it is the sum of the odd-source contributions.

FC6 cancels the unshifted factors at each circular boundary. It retains the incoming shift for the new fragment and the outgoing shift for the preceding fragment at the SAME physical state. Unequal shifts therefore leave a signed seam contribution; the draft does not silently cancel them.

## 2. Native gates use the correct physical endpoint

For A, the first \(4r\) bits are complete rotated periods. The phase is unchanged at their endpoints, so
\[
16^r(11z+\rho)=27^r(11x+\rho).
\]
Coprimality gives \(16^r\mid11x+\rho\). The dividend is positive, hence at least \(16^r\). For \(r\ge2\),
\[
\frac{\rho}{11x}
\le\frac{\rho}{16^r-\rho}
\le\frac{38}{16^r-38}.
\]
This proves FC8A. Assigning \(G_A=+\infty\) at \(r=0,1\) correctly avoids a nonpositive denominator in the uniform simplification and retains the valid minimum bound.

For B, the draft correctly decomposes FROM THE RIGHT. Its final \(2r\) bits have the same phase \(d=d_{\rm out}\) at both endpoints. Thus
\[
4^r(y-d)=3^r(z-d).
\]
Since the endpoints are integers and \(y-d>0\), \(3^r\mid y-d\) gives \(y-d\ge3^r\). Therefore
\[
-\log(1-d/y)
=\log(1+d/(y-d))
\le\log(1+2/3^r).
\]
This is FC8B. The optional one-bit prefix is outside that suffix and does not change the terminal phase or gate. The \(r=0\) case is valid because \(y-d\) is a positive integer.

Both types' gates and correction ceilings apply simultaneously to the actual endpoints of the SAME fragment. Taking their minimum and summing proves FC9. The proof never bounds every visited state by the canonical cut ceiling.

## 3. The 32-bit specialization and strictness

For \(m>19/4\), cross multiplication gives
\[
\frac m{m-2}<1+\frac{38}{11m};
\]
the surplus after clearing denominators is \(16m-76>0\). Thus both short-fragment capacities are bounded by \(\gamma_m=H_A(m)\).

For an A piece of length at least 32, \(r\ge8\). The comparison to B's long-fragment capacity is
\[
38\,3^{16}\le2(2^{32}-38).
\]
The two integer sides are \(1635775398\) and \(8589934516\), respectively, so the asserted comparison is strict. A B piece of length at least 32 has \(r\ge16\). Both therefore have correction below
\(\gamma_{32}=\log(1+2/3^{16})\).

In the revised FC11, \(s\) counts only fragments of length less than 32 containing an odd source. Let \(\ell\) count all long pieces. Omitted short pieces have zero correction and consume further source slots. Consequently
\[
32\ell+s\le10456
\]
remains a valid relaxation. There is at least one counted positive short piece or a positive-correction long piece because \(u=6597>0\), equivalently \(E>0\). Summing the strict upper bound on that piece gives
\[
E<s\gamma_m+\ell\gamma_{32}
\le s\gamma_m+
 \left\lfloor\frac{10456-s}{32}\right\rfloor\gamma_{32}.
\]
This establishes strictness even when one category is empty. Equality with the final capacity excludes the proposed count; it does not pass the necessary inequality.

## 4. Coverage and the remaining freedom

Every binary word has a phased A/B representation by one-bit pieces. Thus the theorem is a necessary condition for every target, not an assertion that all targets fall into a small-fragment language. It applies to every selected circular representation, not just one rooted at the actual minimum. Only the shared lower bound on its actual boundary states is needed.

The argument uses no first-hit assumption, so all proper/full and low/high minimum branches remain. No basin, external period/minimum-count floor, generic neutral source, or finite-dictionary asymptotic theorem is imported.

A B terminal anchor can equal the following A entrance. The count \(s\) therefore does not count distinct low odd boundary states, and the draft properly refuses that inference. The pieces' source positions are disjoint, but their endpoint anchors may coincide.

The resulting constraint can be satisfied at the scalar-capacity level by sufficiently many short pieces. The first unexcluded count from its numerical calibration is not an attained cyclic word or a complete feasible length allocation. Exact signed seams and joins remain unpaid by the relaxed sum. These qualifications are necessary and are present.

## 5. Strongest-prior comparison

The source audit [source-capacity-audit.md](source-capacity-audit.md) pins the adopted AOP source at Git blob
\(3376cf34eddca6cef70a22285b5576c2111df4b4\).

AOP-R2/R20 already supply cycle and segment correction identities. AOP-R5/R9/R15 already use native run admission and minimum-dependent correction envelopes. AOP-R44–R46 already distinguish same-state product, moments, forced packets and actual closure. In particular, AOP-R45 prices a mandatory packet only after its actual phase inclusion and height ceilings are supplied.

Accordingly, classify FC4/FC6 as exact specializations of inherited product/affine accounting. Classify FC9 and FC11 as a scoped native periodic-fragment correction envelope and its effective consequence. Their source-supported delta is the joint forward-A/backward-B native endpoint length ceiling on the very correction being supplied. This is not a new conserved quantity, a second return demand, or a claim of external mathematical novelty.

The earlier TOPAZ2/02 at-least-31 circular-fragment and seven-exchange result remains intact. FC11 does not replace its global length mechanism merely because it yields a larger short-piece count on some minimum branches. Nor does the new result acquire an upper bound on the target's available piece count.

## 6. Separate code inspection

I read the primary verifier before writing the independent verifier. Its exact cross product correctly compares
\[
(1+38/(11m))^s(1+2/3^{16})^{\lfloor(10456-s)/32\rfloor}
\quad\text{with}\quad 2^{10456}/3^{6597}.
\]
The guard \(38\,3^{16}>22m\) ensures strict increase in the relaxed capacity with \(s\), including at a lost long slot. Binary search therefore returns the first unexcluded count. Its atanh interval is used only for demand display and does not decide the count.

The independent implementation uses a different exact method: fixed outward binary rounding of the atanh argument, rational lower/upper logarithm sums, and a direct finite scan. This is independent implementation and arithmetic reproduction, not a blind review; the primary source was inspected first. The independent program reads no primary result.

