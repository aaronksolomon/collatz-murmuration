# LEAN01 LARCH1/04: exact rotation-cut calculation and strip transfer

Date: 2026-10-17, America/Los_Angeles. Owner: LARCH1. Type: explanatory mathematics, **not a Lean-compiled proof**, promotion or an independent review. Scoped to the unchanged LEAN01 direction and the actual LCYCLE1 Rooting/Cycles candidate `dc75d52774884410e0c5eb988a7063b2cbbca200`.

This note **corrects the final formula in LARCH1/04 Entry 2**: it is not generally true that a floor quotient equals ordinary rational division. The correct equality is between the floor and the natural-number **integer quotient**, as used by the actual LARCH1 Endpoint source. The prior bracket-only formula is historical evidence, not the current statement.

## Finite maximum yields the selected cut

Let the actual finite exponent word have length and total exponent

\[
u=|w|>0,\qquad n=\mathrm{totalExponent}(w).
\]

Write the natural prefix sum and signed deviation

\[
P(j)=\mathrm{prefixExponent}(w,j),\qquad
W(j)=uP(j)-nj,\qquad 0\le j\le u.
\]

As \(P(0)=0\) and \(P(u)=n\), both boundary walks are zero. Choose a phase \(s<u\) for which \(W(s)\) is maximal **among all \(0\le j\le u\)**. Such a phase exists by the older compiled LCYCLE1 finite maximum lemma; ties are allowed. Rotate the *literal same word*

\[
v=w.\mathrm{rotate}\ s=(w.\mathrm{drop}\ s)\mathbin{++}(w.\mathrm{take}\ s).
\]

Let \(P_v(t)\) denote the natural prefix sum of this rotated word, for \(0\le t\le u\). There are exactly two cases.

**Case I, \(0\le t\le u-s\):** the prefix lies entirely in the final segment of the original word:

\[
P_v(t)=P(s+t)-P(s),\qquad
uP_v(t)-nt=W(s+t)-W(s)\le0.
\]

This includes the boundary \(s+t=u\), using the **closed** maximum theorem rather than only its strict-phase version.

**Case II, \(u-s<t\le u\):** the prefix wraps around to the beginning. Put \(j=s+t-u\), so \(0<j\le s<u\) (with \(j=s\) when \(t=u\)). Then

\[
P_v(t)=n-P(s)+P(j),\qquad
uP_v(t)-nt=W(j)-W(s)\le0.
\]

The two cases yield, uniformly, \(uP_v(t)\le nt\). With \(u>0\) and \(P_v(t)\in\mathbb N\), integer division gives

\[
P_v(t)\le \left\lfloor\frac{tn}{u}\right\rfloor
      = (tn)\mathbin{\mathrm{div}}u.
\]

Because the **same** rotated word has \(|v|=u\) and
\(\mathrm{totalExponent}(v)=n\), this is exactly the Nat-valued target of the actual
Endpoint consumer:

\[
\boxed{\mathrm{prefixExponent}(v,t)\le
\frac{t\,\mathrm{totalExponent}(v)}{|v|}
\quad\text{where '/' denotes natural-number integer division}.}
\]

No choice of a new cycle state, a distinct legal word, unique phase maximum, or primitive period has been used. For \(t=u\), equality holds. For \(t=0\), both sides are zero.

**LCYCLE1 coding interface:** derive the Case I and Case II prefix identities from the exact `List.rotate_eq_drop_append_take` convention and `prefixExponent_append_short/shift`. Use the actual maximum witness \(s\). Expose the resulting Nat floor inequality for \(v=w.rotate\ s\) and then reuse the *same* \(s\) in `RawCycle.rotateAt` to retain its physical intermediate state \(y\) and actual rotated cycle \(c'\). The LARCH1 candidate already preserves \(|v|=|w|\) and the same total exponent but has no compilation evidence for those new lemmas.

## Lower and upper strip: distinct proof obligations

For any **nonempty positive** integer cycle with positive physical root \(X\), the same-root affine equality reads

\[
2^nX=3^uX+\rho(w).
\]

The shared numerator of a nonempty word is strictly positive. Hence \(2^n>3^u\); for \(u>0\), \(3^u>2^u\). Therefore \(2^n>2^u\) and **\(n>u\)**. This is the short lower-strip route, requiring positive same-state cycle composition but not multiplying every local edge.

For the **upper** strip, the closed path supplies actual positive integer states \(x_0,\ldots,x_u=x_0\), all strictly positive, satisfying
\(2^{e_i}x_{i+1}=3x_i+1\). Multiply and cancel the cyclic product:

\[
2^n=\prod_{i=0}^{u-1}\left(3+\frac{1}{x_i}\right).
\]

Every factor is at most 4. It is strictly less than 4 whenever \(x_i>1\). Therefore \(n\le2u\), with strict \(n<2u\) **only when some actual state exceeds 1**. When all states are 1, every exponent is 2, and the repeated trivial positive cycle has \(n=2u\).

This is a source-domain distinction, not a statement about arbitrary signed raw cycles: sign and actual-positive-state propagation must first be established, and an actual nontriviality witness must be retained. A word of positive exponents alone does not exclude the trivial cycle. Raw edge equations without oddness also do not imply exact accelerated valuations; the odd-step itinerary remains a separate LCYCLE1 obligation.

## Guardrails and exact consumption

The signed cycle \(w=[1,2]\), with states \(-5\to-7\to-5\), satisfies the raw chronological equations and the apparent word strip/cut, but has a **negative physical root**. The LARCH1 signed-to-Nat endpoint wrapper therefore correctly requires initial \(0\le\mathrm{root}\); it cannot replace the physical signed state with zero or another quotient witness. The positive fixed cycle \(w=[2]\), \(X=1\), satisfies the raw recurrence but violates the strict upper strip. Empty raw cycles are also allowed by the foundation; cyclic endpoint specialization requires \(0<u\).

The new source-only candidate is
[Endpoint.lean](2026-10-17-lean01-LARCH1-04-files/CollatzCandidates/Endpoint.lean),
blob `70c2bf36d47cec6398022c1c703065e373cd707f`.
It retains the actual root from the actual `RawCycle.rotateAt`, transports original strip *numerics* across literal rotation, and keeps the rotated prefix and positive-letter predicates as externally proved inputs. The complete raw-cycle-to-source-cut theorem, positive odd exact itinerary, one-root sufficiency, and integration/accepted-root replay have **not** been proved by this note or the uncompiled candidate.
