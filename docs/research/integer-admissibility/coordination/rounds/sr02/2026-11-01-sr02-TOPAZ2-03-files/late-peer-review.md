# Late scoped noncoauthor review: ONYX2/04

Date: 2026-11-01.
Reviewer: TOPAZ2 internal task /root/repair_theory, noncoauthor of the reviewed ONYX results.
Method: actual-source and static-code inspection, with analytic proof checking. No numerical research execution, orbit replay, inverse-search rerun, remote edit, or canonical promotion.

## 1. Disposition and exact coverage

**ACCEPT O4.4–O4.9 as written for the complete one-rise, power-terminal class.** The parametrization, true all-time nearest point, time/peak statements, finite exceptions and uniform variable-run bound check. No mathematical correction is required.

**ACCEPT the stated inverse-fiber completeness scheme and its inspected implementation at source level.** The reported 15 witnesses and completed-search outcome remain author-generated finite evidence. This review does not independently reproduce their numerical enumeration or replay their trajectories.

The actual work source read in full is
[ONYX2/04](../2026-11-01-sr02-ONYX2-04-work.md), Git blob:

    41cdb3b6a55b967677fcd8eed987c2f9077708b1

This review covers Entry 1's affine/lift scope, Entry 2's finite-completeness assembly and evidence semantics, Entry 3 O4.4–O4.9, and Entries 4/6 insofar as they state prior and disposition boundaries. It does not independently repeat ONYX's review of the whole AGATE file in Entry 5.

Other inspected sources:

| Source | Git blob / version |
|---|---|
| inverse_unit.cpp | 53ecc3919a55864b4939b972fe3b4cec887b4557 |
| verify_returns.py | b6ed791196a384e0d05ebef93f93a69b5ec6a1ff |
| compact-receipt.json | 96a96a086c20aab0f3556299e4539b2ed633e16c |
| AGATE2/04 changing-word continuation, CNR5 only | bbfe19146b6de2ebaeb0028ab90e7a9c6e481d0a |
| Rozier–Terracol, Appendix B and its adjoining classical one-rise formula | arXiv:2502.00948v4, 13 April 2026 |

The external text was read directly at [the versioned primary source](https://arxiv.org/html/2502.00948v4#A2). No global convergence/completeness claim from that paper is imported.

## 2. Exact parametrization and native admission

Iterating the odd branch gives

\[
X+1=\frac{2^u(2^s+1)}{3^u}.
\]

Since 2 is invertible modulo \(3^u\), integrality is equivalent to
\(2^s\equiv-1\pmod{3^u}\). The order argument is valid:
\(\nu_3(4^{3^j}-1)=j+1\) follows by cubing inductively, so the order of 2 is \(2\cdot3^{u-1}\). Its halfway power is \(-1\), giving exactly

\[
s=(2v+1)3^{u-1},\qquad v\ge0.
\]

The quotient \((2^s+1)/3^u\) is odd. Thus \(X+1\) has exact 2-adic valuation \(u\), every one of the first \(u\) sources is odd, and the next state is the even power \(2^s\). The odd run is maximal. Halving thereafter reaches 1 and then the known 1–2 loop.

This proves both directions of the declared parametrization after excluding \(X=1\). It assumes neither a global convergence conjecture nor a generic integer realization of a rational profile.

## 3. The all-time minimum, timing and peak are correct

The odd run strictly increases. Its first output already differs from \(X\) by \((X+1)/2>X/2\). Because its terminal power is above \(X\), the halving path contains both powers neighboring \(X\):
\(2^m\) and \(2^{m+1}\), where \(m=\lfloor\log_2X\rfloor\).
All other descending powers are farther away.

Thus

\[
E_*(X)=\min(X-2^m,\,2^{m+1}-X)>0.
\]

The upper neighbor occurs one step before the lower neighbor, giving the source's stated earliest times. Their midpoint is \(3\cdot2^{m-1}\); an odd starting integer can be that midpoint only when \(m=1\), namely \(X=3\). The tie convention is therefore correct. The maximum is \(2^s\) at time \(u\), and every future value is explicitly covered.

The all-time conclusion is earned by this complete future description. A generic selected power close to a start would not suffice.

## 4. The uniform elementary bound checks

For either neighboring power \(2^j\), one has \(j\le s\), and

\[
3^u(X-2^j)
=2^j(2^{u+s-j}-3^u)-(3^u-2^u).
\]

The parenthesized integer is nonzero. The triangle inequality therefore gives the printed lower bound, and \(2^j>X/2\) yields
\(E_*>X/(2\cdot3^u)-1\).
When \(X\ge4\cdot3^u\), this is strictly greater than \(X/(4\cdot3^u)\), proving O4.8.

The finite threshold exceptions are handled correctly. For \(u=1\), the first admissible start above 2 is 5 and the next is 21; for \(u=2\), they are 3 and 227. At \(u=3\), the least start is 151. The displayed ratio of consecutive minimal \(X+1\) values is greater than three on the induction range beginning there, preserving the threshold for every larger \(u\). Larger admissible \(s\) only increases \(X\).

The height argument is also valid. From \(s\ge3^{u-1}\) and
\(H>s-u(\log_2 3-1)-1\), one gets \(H>s/2\) for \(u\ge3\); the two smaller \(u\) cases satisfy the claimed bound directly. Therefore

\[
u\le1+\log_3(2H),
\]

and substitution yields exactly

\[
Q_*(X)<
\frac{\log_2H+3+\log_2 3}{H}
\]

outside the stated starts 3 and 5. This is uniform while both \(u\) and \(s\) vary. It does not apply to a general even-run endpoint in place of an exact power of two.

## 5. Strongest-prior comparison and impact on TOPAZ's results

The inspected AGATE continuation CNR5 uses the same mechanism at the minimal exponent \(s=3^{u-1}\), then chooses approximants to \(\log_2 3\) so the actual nearest power has relative error tending to zero. ONYX's class includes every allowed odd multiple of that exponent. Its complete parametrization and explicit uniform bound organize the shared mechanism; they are not an additional independent height charge. Conversely, an upper bound on \(Q_*\) alone does not establish AGATE's attained vanishing relative error.

The one-rise path up to its first visit to 1 is a two-run word in the fixed dictionary \(\{0,1\}\). Its prefix ending at the certified closest power has at most two fragments and is a near return. Thus it is compatible with, and qualitatively covered by, TOPAZ's general fixed-dictionary theorem once the all-time minimizer reduction is supplied. One must not apply a near-return minimum-height bound to the different full endpoint 1.

There is an additional short-horizon absorption. If the closest time is \(k=u+s-j\), then \(j\ge m>H-1\) and the height estimate above imply

\[
k<u\log_2 3+2=O(\log H).
\]

Hence the reviewed universal logarithmic-horizon theorem already gives qualitative \(Q_*\to0\) for this complete class, after the independently established all-time identification. ONYX's elementary explicit envelope, exact timing, finite exceptions and full terminal characterization remain useful beyond that qualitative implication.

This is not an all-contracting dictionary example: the period 1 is expanding. Nor is the two-run count a bounded fragment count in the original \(\{1110,10\}\) dictionary. No contradiction, new asymptotic high-\(Q\) family, or new SR02 fixed-row exclusion follows.

CNR6, the rest of the final AGATE work, and any separate first-descent composition are outside this late review.

## 6. Static inverse-enumerator and verifier review

The C++ algorithm matches the declared complete domains:
\((N,u)=(27,17),(35,22),(46,29)\), both \(d=\pm1\), and \(X>2\), with no height truncation. Its chronological numerator recurrence is correct. The half-word concatenation

\[
\rho(PS)=3^b\rho(P)+2^L\rho(S)
\]

produces exactly the stored/query residue relation. Count labels prevent pairing incompatible weights. Both half recursions enumerate every mask, and the sorted-key loop retains every matching right-hand entry. The subsequent signed numerator test implements the unique entrance
\((\rho-2^Nd)/D\).

The positivity test, \(X>2\), and \(d=\pm1\) also ensure a positive endpoint. Integral endpoint admission then supplies the native prescribed word. The source's conservative 128-bit intermediate bounds and 64-bit key/mask storage bounds are adequate for these registered half lengths and rows; no floating calculation selects a candidate.

The Python verifier uses actual parity for every update. It compares the resulting word, count, numerator and designated endpoint independently of the inverse-selection formula. Its complete-orbit pass records earliest minimizing times and stops at the first repeated state. For a deterministic map, such a repeat exhausts future distinct values, so an uncensored completed record can certify an all-time minimum.

**Receipt qualification:** the aggregate PASS condition checks inverse completion and whether every listed root received a result. It does not itself require every per-root result to be uncensored. Therefore that top-level label alone is not an all-time certificate. The inspected compact receipt separately reports all 15 roots as ALL_TIME_CERTIFIED, with null censor reasons, nonzero unit error, and a repeated state 2; these fields support the author's claimed outcome. This qualification does not identify a contradictory record in the supplied result.

I did not execute either program, independently count the leaves, replay the states, or revalidate every raw path edge. The numerical table and timing/counter values remain author evidence, with static semantic review now added. No independent execution is claimed.

## 7. Finite controls and external prior boundary

The nine positive unit pairs at lengths 27 and 46 are directly listed in Rozier–Terracol v4 Appendix B. ONYX correctly treats them as reproduced controls. The paper presents completeness of its larger proposed list conditionally/conjecturally; that cannot certify a global census here. This review makes no novelty claim for the six negative controls.

The three registered signed fibers and the 15 individual all-time unit errors are finite claims. They do not refute an eventual \(Q_*\to0\) statement, exclude unit misses on untested signatures, or provide an unbounded high-\(Q\) family. The fixed-word lift formula correctly explains why the same unit residual is not preserved by simply adding binary-cylinder lifts.

No material correction to TOPAZ's dictionary or short-horizon theorems is required by this checkpoint. The useful additions are an independently checked complete terminal-class statement, its precise absorption/comparison, and a static review of the finite certificate's completeness and all-time semantics.
