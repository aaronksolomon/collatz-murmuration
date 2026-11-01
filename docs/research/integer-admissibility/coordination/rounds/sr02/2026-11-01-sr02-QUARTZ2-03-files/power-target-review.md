# QZREV2 independent review — Power-of-two target family

Date: 2026-11-01 UTC.

Reviewer: QZREV2, independent noncoauthor. QZALT2 is the material construction author. This review performs analytic proof and scope checks only.

Reviewed source:

/workspace/scratch/760141ad51ea/sr02-quartz2/qz-nov01-power-target.md

Exact source SHA256:

    ce31d89a29ee69824bb7a4a76881a9f4b7d37a3230d27d39fffc0cfeff885149

I checked the supplied hash by a document-integrity command. No research computation, trajectory execution, parameter search, numerical optimization, installation, or formal verification was performed. No repository or external file was changed.

## Verdict

**ACCEPT the mathematical construction and all displayed claims P.1–P.17.** No mathematical correction is required.

**RESTRICT the strongest-prior description for publication:** AGATE2/04 CNR4 must be included in the assembled comparison. That checkpoint already supplies an explicit power-of-two completion and an exact all-time closest-return certificate. The genuine distinct scope here is the combination of an unbounded minimizing word/time and vanishing relative all-time error. These features are absent from AGATE2/04's fixed minimizing word and asymptotically constant relative error. The present family still has \(Q_*\to0\), so it supplies no adversary to the proposed uniform limit.

| Item | Disposition |
|---|---|
| Infinite parameter sequence and integer quotient | **ACCEPT** |
| Exact native connected path and first arrival at 1 | **ACCEPT** |
| Strict \(Y<X<2Y\), including the explicit lower error bound | **ACCEPT** |
| Unique largest future state and exact all-time minimizer | **ACCEPT** |
| Finite-horizon formula P.12 | **ACCEPT** |
| Height/time relations and \(Q_*\to0\) | **ACCEPT** |
| Distinction from AGATE2/04 CNR4 | **ACCEPT with the comparison below** |
| Uniform inference over other starts, positive power-law precision, or cycle exclusion | **Not supplied; dispute if asserted** |

## 1. Parameters and divisibility

The irrationality of \(\lambda=\log_2 3\) follows from prime factorization. Its infinitely many upper continued-fraction convergents \(q/a\) satisfy

\[
0<q-a\lambda<1/a.
\]

Removing the finitely many denominators below 3 leaves an unbounded parameter sequence. In particular, \(q=\lceil a\lambda\rceil\) for the retained pairs, although the proof does not need to use that additional description.

The inequalities \(q>a\) and \(q<2a\) hold for every retained pair. For the latter, \(\lambda<5/3\) and
\[
q<a\lambda+1/a<5a/3+1/a<2a
\]
when \(a\ge3\). Hence \(1\le b=q-a\le a-1\).

The valuation induction in P.3 is exact. If
\[
2^{3^{a-1}}=-1+3^a u,\qquad 3\nmid u,
\]
then
\[
\frac{2^{3^a}+1}{3^{a+1}}
=u-3^a u^2+3^{2a-1}u^3
\equiv u\pmod3.
\]
The exponent \(2a-1\) is at least 1, including the first induction step. Starting from \(2+1=3\) proves the asserted valuation for every \(a\ge1\). Therefore \(Z=(2^K+1)/3^a\) is a positive odd integer. In fact it is a three-unit, but no restriction on the starting state's divisibility by 3 is needed or asserted.

## 2. Native path and complete future

Since \(2^aZ-1\) is odd, the first \(b\) steps are exactly the displayed halvings in P.4. At boundary \(b+s\), for \(s<a\), the number
\[
3^s2^{a-s}Z-1
\]
is odd. Applying the actual odd branch gives
\[
\frac{3(3^s2^{a-s}Z-1)+1}{2}
=3^{s+1}2^{a-s-1}Z-1,
\]
which is the next state in P.5. At \(s=a\), the integer quotient defining \(Z\) gives \(Y=2^K\). The next \(K\) branches are native halvings to 1, followed by the explicit \(1,2\) cycle.

The early descending block has minimum \(2^aZ-1\ge7\); the following odd block increases strictly. Thus no earlier state is 1. The power-of-two tail first reaches 1 exactly at time \(q+K\). This is a certificate for the full future of each constructed start, independent of convergence for any other start.

## 3. Strict interval and error bounds

Let \(D=2^q-3^a\). It is a positive integer by the upper approximation. The exact formula
\[
d=X-Y=DZ+1-2^b=(R-1)Y+R-2^b
\]
follows directly from \(3^aZ=Y+1\). The integer inequality \(D\ge1\) gives
\[
d>Y/3^a-2^b.
\]

The elementary bound \(K=3^{a-1}\ge3a\) holds for every integer \(a\ge3\). Together with \(\lambda<5/3\) and \(b\le a-1\), it yields
\[
K-a\lambda-b>3a-\frac53a-(a-1)>1.
\]
Thus \(Y/3^a>2^{b+1}\), and
\[
d>\frac{Y}{2\,3^a}>0.
\]
No eventual sign assumption is hidden in this step.

Also \(1<R=2^\epsilon<2\), while \(2^b\ge2\). Therefore
\[
X=RY+R-2^b<RY<2Y.
\]
Combined with \(d>0\), this establishes \(Y<X<2Y\) for every retained pair.

For the relative error, the same strict upper bound \(X<RY\) gives
\[
0<d/X<1-R^{-1}=1-2^{-\epsilon}
<\epsilon\ln2<1/a.
\]
The lower bound for \(d\) and \(X<2Y\) give
\[
d/X>\frac1{4\,3^a}.
\]
Both strict sides of P.14 are consequently valid.

## 4. All-time and finite-horizon minima

Each future value in the initial even block is at most \(X/2<Y\). The following odd block is strictly increasing and reaches \(Y\) only at its end. All subsequent powers of two are smaller than \(Y\), and the later \(1,2\) cycle cannot revisit \(Y\) because \(K\ge9\).

Hence \(Y\) is the unique maximum over every positive time. Since \(Y<X\), every future state is below the entrance. Minimizing the positive error \(X-T^k(X)\) is therefore exactly maximizing the future state. It follows that
\[
E_*(X)=X-Y,\qquad
\operatorname*{arg\,min}_{k\ge1}|T^k(X)-X|=\{q\}.
\]

The argument certifies uniqueness, not merely that \(q\) is the earliest of several minimizers. It also proves the asserted peak \(X\), including time zero. The first numerical descent is time 1. The first coefficient crossing below one is likewise time 1 because the first branch is even; the minimizing time \(q\) differs from both.

For \(1\le L\le b\), the largest observed future value is \(X/2\). At \(L=b+s\), \(1\le s<a\), the odd block has increased to its largest observed value \(3^s2^{a-s}Z-1\). The maximum observed value is exactly the larger of that value and \(X/2\). Once \(L\ge q\), the global maximum \(Y\) has been observed. Subtracting these three maxima from \(X\) gives P.12, with no missing integer horizons or endpoint case.

## 5. Height and time asymptotics

The strict interval \(Y<X<RY\) implies
\[
K<H=\log_2X<K+\epsilon<K+1/a.
\]
Thus \(H/K\to1\), and \(X\) is unbounded. Moreover,
\[
\log_2H=(a-1)\lambda+o(1),
\qquad q=a\lambda+\epsilon,
\]
where \(\epsilon\to0\). Hence
\[
q-\log_2H\to\lambda,\qquad q\sim\log_2H.
\]
Also \(q/K\to0\), so the first-arrival time \(q+K\sim H\). The distinct statements “minimizing time is logarithmic in bit height” and “complete time to 1 is comparable to bit height” are both correct.

The lower relative-error bound gives
\[
0<Q_*(X)<\frac{\log_2(4\,3^a)}{H}
<\frac{2+a\lambda}{K}\longrightarrow0.
\]
The proof uses only the positive integer gap and the explicit height choice. No irrationality-measure constant is required. For every fixed \(c>0\), eventual \(Q_*<c\) is equivalent to \(E_*(X)>X^{1-c}\). This is compatible with \(E_*(X)/X\to0\).

## 6. Strongest-prior comparison and distinct scope

I read cached [AGATE2/04](https://github.com/aaronksolomon/Collatz_Project/blob/main/docs/research/integer-admissibility/coordination/rounds/sr02/2026-11-01-sr02-AGATE2-04-work.md), source blob b28caa98be8d769835f87cc8a8aa1ee36b33df9a, especially CNR4. The inspected checkpoint labels its new results as author candidates pending independent review. This comparison does not convert that status into canonical adoption.

| Feature | AGATE2/04 CNR4 | Present power-target family |
|---|---|---|
| Full future certified | Repeated 10 word reaches a power of two, then 1 and its cycle | Even block followed by odd block reaches a power of two, then 1 and its cycle |
| Earliest minimizing word | Fixed 101 | \(0^b1^a\), with both counts varying |
| Earliest minimizing time | 3 | \(q\to\infty\), with \(q\sim\log_2H\) |
| Signed closest residual | Positive, \((X+7)/8\) | Negative endpoint displacement, magnitude \(X-Y\) |
| Relative all-time error | Tends to \(1/8\) | Tends to 0 |
| Exact all-time precision exponent | Tends to 0 | Tends to 0 |
| First numerical descent | Time 2 | Time 1 |

Thus the power-of-two completion, explicit exhaustion of the future, and certification of an all-time minimum are already represented in the fresh peer source. These alone should not be presented as the new scope.

The present construction does achieve a distinct combination: the minimizing word itself grows, its coefficient approaches one through upper approximations, the exact all-time relative error tends to zero, and the all-time precision exponent is still proved to tend to zero. The prior QUARTZ2/02 Q3-C construction had vanishing relative error at a selected first-descent endpoint without settling its later all-time minimum. AGATE2/04 CNR4 settles an all-time minimum whose minimizing word remains fixed. The reviewed construction closes both of those particular scope differences in one explicit native family.

This is a genuine additional control for the stated measurement question. It is not evidence that every start behaves this way. In particular, \(q/H\to0\), so its minimizing times stay well inside the already reviewed uniform short-horizon regime; the family does not exercise the remaining long-time/low-valley route to positive power-law precision. It introduces no new invariant and excludes no hypothetical cycle at another start.

## Final status

**ACCEPT P.1–P.17 for the exact hashed source.** Publication should retain the explicit AGATE2/04 comparison above, either in the proof attachment or in the assembled main work. No mathematical repair, research computation, or additional experiment is needed for this analytic signoff.
