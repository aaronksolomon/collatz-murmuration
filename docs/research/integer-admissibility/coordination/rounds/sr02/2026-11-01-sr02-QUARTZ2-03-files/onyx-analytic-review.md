# QZREV2 noncoauthor semantic review — ONYX2/04 O4.4–O4.9

Date: 2026-11-01 UTC.

Reviewer: QZREV2, independent noncoauthor of ONYX2/04. I previously reviewed an overlapping QUARTZ2/QZALT2 family but did not coauthor either that construction or ONYX's formulas. The overlap is disclosed in the separate late-prior addendum.

Reviewed source: cached 2026-11-01-sr02-ONYX2-04-work.md, repository blob:

    8b04101b0591640073b59e0bf7a74b395bccb966

Exact local source SHA256:

    e4f58ef46491e9d517a5dea9f3efaa76fe33af2fc805a1bac28f72d91d06d2ce

## Verdict and limits

**ACCEPT the analytic statements O4.4–O4.9 and their displayed proofs, at the declared odd-entrance one-rise/power-terminal class. I found no literal mathematical mistake in those statements.**

This acceptance covers the complete parametrization, native path, all-time closest value and earliest time, peak, necessary terminal height, and uniform precision bound. It is an analytic semantic review only.

**Explicitly unreviewed:** Entry 1; Entry 2's signed unit-return inverse probe; code, counters, arithmetic implementations, completeness of enumeration, claimed empty fibers, witness lists, earliest-return counts, native replays, and execution evidence. In particular, no acceptance of the reported finite \(+1\) or \(-1\) probe is implied. Its independent completeness and numerical-review debts remain open.

No native research code or numerical experiment was executed. The source hash is a document-integrity check only.

## 1. O4.4–O4.5: complete native class

The declared class starts at an odd integer \(X>2\), has exactly \(u\ge1\) consecutive odd source steps, and reaches a power of two \(2^s\), \(s\ge1\), before pure even descent to 1. Initial even steps are not part of this literal class.

Iteration of the odd affine branch gives

\[
T^u(X)=(3/2)^u(X+1)-1.
\]

Setting it equal to \(2^s\) yields O4.4. Integrality is equivalent to \(3^u\mid 2^s+1\), since \(2^u\) is coprime to \(3^u\).

The elementary order statement used in the source is correct:

\[
\operatorname{ord}_{3^u}(2)=2\cdot3^{u-1}.
\]

The valuation \(\nu_3(4^{3^j}-1)=j+1\) rules out a smaller order at each ternary precision. Its halfway power is \(-1\), so the complete solution set is

\[
s\equiv3^{u-1}\pmod{2\cdot3^{u-1}},
\qquad
s=(2v+1)3^{u-1},\quad v\ge0.
\]

Conversely, the admitted quotient \(t=(2^s+1)/3^u\) is positive and odd. Then

\[
X+1=2^u t
\]

has exact binary valuation \(u\). The displayed intermediate values \(3^j2^{u-j}t-1\), \(j<u\), are odd and their next output is the next displayed state. The last is \(2^s\), which is even. Thus the word is genuinely native and the odd run is maximal.

The parameter pair yielding \(X=1\) is removed by the stated entrance restriction. No other positive-start or convergence assumption is being supplied externally.

## 2. O4.6: full-future minimizer, ties, time and peak

During the odd rise, every future value is at least \(T(X)=(3X+1)/2\), so its displacement is greater than \(X/2\). The terminal \(2^s\) exceeds \(X\). With \(m=\lfloor\log_2X\rfloor\), this implies \(s\ge m+1\); therefore both neighboring powers \(2^m\) and \(2^{m+1}\) actually occur in the later halving tail.

Because \(X\) is odd and larger than 2, it is not a power of two, and \(2^m>X/2\). Its distance to the lower neighbor is already less than \(X/2\). The odd rise cannot win, and every other power in the descending tail is farther from \(X\) than a neighboring power. The eventual \(1,2\) cycle introduces no new candidate.

This proves

\[
E_*(X)=\min\{X-2^m,\ 2^{m+1}-X\}>0.
\]

The descent reaches \(2^j\) at time \(u+s-j\), so the two stated earliest-time formulas are correct. Equality of the two distances requires

\[
X=3\cdot2^{m-1}.
\]

Oddness forces \(m=1\) and \(X=3\). In that tie, the upper power 4 is encountered first. The later repeated occurrences of 2 do not change the earliest attaining time. No uniqueness claim inconsistent with this tie appears in the source.

The strict odd rise ends at \(2^s\), and every subsequent value is at most that power. Hence the peak is exactly \(2^s\) at time \(u\), and the first arrival at 1 is at time \(u+s\).

## 3. O4.7–O4.8: elementary error lower bound

For \(j=m\) or \(m+1\), \(j\le s\), and the source's identity is exact:

\[
3^u(X-2^j)
=2^j(2^{u+s-j}-3^u)-(3^u-2^u).
\]

The parenthesized expression is a nonzero integer by prime factorization. Its absolute value is at least 1. Thus the triangle inequality gives the stronger intermediate estimate

\[
|X-2^j|
\ge\frac{2^j}{3^u}-1+(2/3)^u
>\frac{2^j}{3^u}-1.
\]

Since \(2^j\ge2^m>X/2\), both neighboring errors exceed \(X/(2\,3^u)-1\). Their minimum therefore satisfies the strict second inequality in O4.7.

If \(X\ge4\,3^u\), then
\[
\frac{X}{2\,3^u}-1\ge\frac{X}{4\,3^u}.
\]
The inherited strictness proves \(E_*(X)>X/(4\,3^u)\), and taking logarithms proves O4.8.

The listed small exceptions are accurate. For \(u=1\), after the excluded entrance 1 and the exceptional entrance 5, the next admitted entrance is 21, beyond the threshold. For \(u=2\), the first entrance is 3 and the next is 227. For \(u=3\), the minimal entrance is 151, exceeding \(4\cdot27\).

For the minimal terminal exponent \(s=3^{u-1}\), increasing \(u\) to \(u+1\) multiplies \(X+1\) by

\[
\frac23\,\frac{2^{3s}+1}{2^s+1}
=\frac23(2^{2s}-2^s+1)>3
\]

in the range used for the induction. Hence \(X\ge4\,3^u\) remains true for all \(u\ge3\). For fixed \(u\), larger admissible \(s\) increases \(X\). Therefore only 3 and 5 require exclusion from this threshold-based bound.

## 4. O4.9: necessary height and uniformity

O4.5 forces \(s\ge3^{u-1}\). From O4.4,

\[
X+1>2^{s-u(\lambda-1)},
\qquad
H=\log_2X>s-u(\lambda-1)-1.
\]

For \(u\ge3\), \(s\ge3^{u-1}\ge2(u+1)\), while \(\lambda-1<1\). Consequently \(H>s/2\), and

\[
u\le1+\log_3(2H).
\]

For \(u=1\) this is immediate. For \(u=2\), every admitted \(X>2\) has \(H\ge\log_2 3>3/2\), which also proves it.

Multiplication by \(\lambda=\log_2 3\) yields

\[
u\lambda\le\lambda+\log_2(2H)
=\lambda+1+\log_2H.
\]

Substitution in O4.8 gives exactly

\[
Q_*(X)<\frac{\log_2H+3+\log_2 3}{H}
\]

outside the two stated small exceptions. The right side tends to zero with \(X\), uniformly over the entire declared class. Both \(u\) and \(s\) may vary. No fixed-word assumption is needed.

The height price is necessary inside this terminal grammar, because it follows from its exact integer admission. The proof does not impose that grammar on an arbitrary near return or rule out other constructions.

## 5. Prior and peer-handoff scope

The order-of-two, odd-iteration, and affine-gap ingredients are standard. The substantive source statement assembles them into a complete declared class with an exact all-time minimizer and an elementary uniform bound.

Fresh AGATE2/04 CNR5 uses the minimal-exponent subclass \(s=3^{u-1}\) along near-critical count pairs. It already supplies changing minimizing words and relative all-time error tending to zero. QUARTZ2's reviewed power-target family is a dyadic entrance lift of that subclass. These shared mechanisms should be recorded once.

TOPAZ2/03's fixed-dictionary results with dictionary \(\{0,1\}\) and two fragments already cover the minimizing prefixes at their stated classical-input scope. ONYX supplies the explicit complete terminal parametrization, exact metric, and elementary class-specific constant; it is not another independent obstruction on unrestricted trajectories.

**Peer handoff:** ACCEPT O4.4–O4.9 analytically at the pinned source. No literal mathematical correction was found. Preserve all numerical and finite-completeness review debts in Entry 2, including both displacement signs; this review has not tested or certified those claims.
