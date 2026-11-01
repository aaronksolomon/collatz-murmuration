# QZREV2 — Independent review of the connected compensation construction

**Reviewer:** QZREV2, independent noncoauthor reviewer for QUARTZ2.  
**Date:** 2026-11-01 UTC.  
**Exact reviewed file:** `/workspace/scratch/760141ad51ea/sr02-quartz2/resume-alternative.md`.  
**SHA256 of reviewed bytes:** `57ad296ce046c121ad1d25d571cf6e4a2b574d2ef3aa51f57446ab3c56f2dac5`.  
**Method:** direct analytic review of the full file and applicable source statements. No numerical search, trajectory run, installation, or formal check. The SHA256 operation is a document-integrity check only.

## 1. Disposition

**ACCEPT the universal construction and every displayed estimate in §§1–3**, for every integer \(A\ge2\) with \(N=\lceil A\log_2 3\rceil\), using the ordinary canonical residue representative in §2. It gives one fully connected native positive integer segment, with all states prime to three, all noninitial proper states strictly above its entrance, no repeated states, the asserted relative peak, and the asserted terminal relative drop.

**RESTRICT two prose claims in §4 before standalone promotion.**

1. Define the “endpoint error” whose lift increment is \(-D_A\) as the **signed unnormalized error** \(E(x)=T_{W_A}(x)-x\). The positive drop \(x-T_{W_A}(x)\) instead increases by \(D_A\) per lift. The relative error has neither of these constant increments.
2. The counterfamily rules out a **detuning-independent positive lower bound** on relative endpoint error over a class that contains this family, or a universal descent below the entrance at some proper time \(j<N\). It does not refute detuning-dependent bounds, stronger relative-peak restrictions excluding these examples, bounds involving absolute height, or exact cyclic-return requirements. In fact the construction itself proves a positive lower bound \(2\delta_A/3\) depending on detuning.

There is **no dispute with the core mathematics**. These restrictions make the summary's quantifiers and sign unambiguous. “First numerical descent” here means first passage below the original entrance, not the absence of decreasing individual steps before time \(N\).

## 2. Universal mechanical word and prefix envelope — ACCEPT

Let \(\lambda=\log_2 3\). Its irrationality gives

\[
0<N-A\lambda<1,\qquad \frac12<R_A=3^A/2^N<1.
\]

The prescribed positions \(p_t=\lfloor t\lambda\rfloor\), \(0\le t<A\), are strictly increasing because \(\lambda>1\), start with \(p_0=0,p_1=1\), and lie below \(N\). Thus they define a word of exactly the asserted length and weight.

For any \(1\le j<N\), write \(a=a_j\). If another odd input remains, then \(j\le p_a=\lfloor a\lambda\rfloor<a\lambda\). If all \(A\) odd inputs have occurred, then \(j\le N-1=\lfloor A\lambda\rfloor<A\lambda\). In either case

\[
C_j=3^{a_j}/2^j>1.
\]

Immediately after odd input \(t\), the coefficient is

\[
\frac{3^{t+1}}{2^{p_t+1}}
=\frac32\,2^{\{t\lambda\}}<3.
\]

Even steps between odd inputs reduce that coefficient, so \(C_j<3\) throughout. At the terminal boundary \(C_N=R_A<1\). This proves the first-coefficient-hit statement without an asymptotic or exceptional small-\(A\) case.

Expanding the affine composition gives exactly

\[
x_j=C_j(x+s_j),\qquad
s_j=\sum_{0\le t<a_j}\frac{2^{p_t}}{3^{t+1}}.
\]

Each summand is \(\tfrac13 2^{-\{t\lambda\}}\le1/3\), so

\[
0\le s_j\le a_j/3\le A/3.
\]

For \(x>0\), the proper-prefix bounds therefore give

\[
x<x_j<3x+A\qquad(0<j<N).
\]

These are affine facts; they do not by themselves assert a native realization. The file correctly postpones that assertion until the full-word cylinder is imposed.

## 3. One fully native three-unit realization — ACCEPT

Use the representative \(r_A\in\{0,\ldots,2^N-1\}\) of

\[
r_A\equiv-3^{-A}\rho(W_A)\pmod{2^N}.
\]

The inverse exists because \(3\) is a dyadic unit. This is the unique full length-\(N\) forward parity cylinder. In particular, satisfying the terminal divisibility gives the entire prescribed native itinerary: after any first wrong parity choice, an uncancellable dyadic denominator persists under both shortcut affine branches, contradicting an integer endpoint.

The two candidate entrances

\[
r_A+2^N A,\qquad r_A+2^N(A+1)
\]

differ by a unit modulo three, so at most one is divisible by three. Select an admissible \(z_A\in\{A,A+1\}\). Both candidates are positive and in the same full-word cylinder, and

\[
A2^N\le x_A=r_A+2^Nz_A<(A+2)2^N.
\]

Because the first two prescribed inputs are odd, \(x_A\equiv3\pmod4\). Every state remains positive under either branch. An even native step preserves three-unit status on division by two; an odd native step produces \((3x+1)/2\equiv2\pmod3\). Thus the selected entrance and every subsequent state, including the endpoint, are three-units. No assertion that every intermediate state is odd is needed or made.

This is one genuine connected physical trajectory. There are no independently selected internal seam endpoints to join later.

## 4. Relative drop, peak and distinctness — ACCEPT

The numerator is positive and satisfies

\[
0<\rho(W_A)=3^A\sum_{t<A}\frac{2^{p_t}}{3^{t+1}}
\le A3^{A-1}.
\]

Set \(D_A=2^N-3^A\in\mathbb Z_{>0}\) and \(\delta_A=D_A/2^N\). The entrance bound implies

\[
0<\frac{\rho(W_A)}{2^Nx_A}
\le\frac{R_A}{3\,2^N}
<\frac{D_A}{3\,2^N}=\frac{\delta_A}{3},
\]

where the strict step uses \(R_A<1\le D_A\). Thus the asserted endpoint satisfies

\[
\frac{x_A-y_A}{x_A}
=\delta_A-\frac{\rho(W_A)}{2^Nx_A}
\in\left(\frac23\delta_A,\delta_A\right).
\]

In particular \(R_Ax_A<y_A<x_A\). The proper-prefix result already puts every \(x_j\), \(0<j<N\), above \(x_A\), so time \(N\) is the first passage below the original entrance as well as the first coefficient contraction.

For every proper time,

\[
x_j<3x_A+A\le(3+2^{-N})x_A.
\]

The initial state and the smaller terminal state satisfy the same strict peak bound. Hence the full finite segment has the claimed peak.

To prove distinctness, a repeated pair before the endpoint would put the deterministic native continuation into a periodic loop whose values are among earlier states, all at least \(x_A\). The eventual value \(y_A<x_A\) is impossible on that loop. The endpoint cannot repeat any earlier state either, by the same strict inequality. Thus all \(N+1\) displayed states are distinct.

## 5. Nearcritical conclusion and exact scope — ACCEPT / RESTRICT

Along any sequence \(A\to\infty\) with \(N-A\lambda\to0^+\), one has \(\delta_A\to0\), \(N\to\infty\), terminal relative drop tending to zero, relative peak less than \(3+o(1)\), and no earlier passage below the entrance. Upper convergents provide such count pairs; alternatively the result is valid conditionally on any specified sequence with that property. No numerical onset is asserted.

For arbitrary \(A\), the construction is universal; the adjective “nearcritical” applies after restricting to such count pairs or to a specified nearcritical row. The universal theorem does not assert that every integer \(A\) has detuning tending to zero.

The allowance \(x_A\asymp A2^N\) is a **sufficient launch height chosen by the construction**. No argument here proves that this scale is necessary, minimal, or forced for another connected native family. A claimed forced-height theorem would need a separate proof.

There is a useful exact limitation already implied by the accepted inequalities:

\[
x_A-y_A>
\frac23\delta_Ax_A
\ge\frac23 A D_A
\ge\frac23 A.
\]

Thus the absolute terminal error diverges along \(A\to\infty\), even while the relative error tends to zero. This is a review observation about scope, not an additional coauthored candidate result. The construction neither attains a bounded absolute error nor approximates a cyclic return in absolute distance.

Symbolic instantiation at the SRNP first-hit count pairs is legitimate because they have the required ceiling relation. Their constructed entrance is far outside the target's absolute cap, and the final gap has the opposite sign from the actual minimum-to-intermediate proper-hit gap. The family is therefore **not** a surviving high-minimum SR02 proper-hit connector, a bounded-root cycle candidate, or a proof about the actual complementary return block. No target inclusion or row exclusion follows.

## 6. Strongest-prior and novelty disposition

The construction is an **assembled corollary** of the exact finite cylinder, the mechanical first-hit numerator envelope, and affine iteration. It does not need IA-R3.43/IA-R4.18 positivity, and it does not supply a new full-\(D\) criterion.

The direct comparisons are:

| Prior | Relation to the reviewed construction |
|---|---|
| AOP-R21 mechanical first-hit numerator | The word uses precisely the maximal deadline positions \(p_t=\lfloor t\lambda\rfloor\), so its mechanical numerator defect is zero. The displayed affine sums are the same first-hit framework. |
| IATI-R8.B finite cylinders | Its forward case supplies the full-word cylinder. Taking a sufficiently large admissible lift realizes all edges simultaneously. No new local-to-global gluing principle is needed. |
| AOP-R19 independent progression assignments | Those controls do not pay one connected recurrence. The present family does, but pays a large absolute entrance and ends below it. |
| AOP-R41 finite ballot cylinders | Already gives native finite paths with coefficient-ballot root order in its declared face. The reviewed family is another explicitly chosen full-word cylinder with a quantitative endpoint and peak estimate. |
| AOP-R42 coefficient completion | Its language completion alone is not native recurrence. Here the large full-word cylinder entrance is what makes the entire completion native. |
| AOP-R20/R28 exact endpoint accounting | The signed return residual is the original affine identity. R28's positive-gap proper-completed branch is not contradicted by this negative-gap finite path. |
| RP03 packed pieces and forests | The present finite segment has no unpaid internal seams, unlike those disconnected controls. It does not upgrade their separate pieces to a connected target cycle or import their supplied-row conclusions into SR02. |

The relative compensation conclusion is a valid **scope counterexample** to a claim whose hypotheses actually include this family and whose conclusion imposes a fixed positive relative-error floor as detuning vanishes, an unbounded necessary relative peak, or passage below the entrance at a proper time. It is not an external novelty certification, a universal limit on analytic methods, or a counterexample to a statement retaining absolute-height or cyclic-return hypotheses.

The sign statement in §4 becomes exact upon writing

\[
E(z)=T_{W_A}(r_A+2^Nz)-(r_A+2^Nz),
\qquad E(z+1)-E(z)=-D_A.
\]

No additional repayment cost follows from this arithmetic progression. The potentially useful next question remains a bound sensitive to **absolute** launch height, or a compatibility obstruction at the same bounded integer root with the actual required positive gap and completion.

**Final verdict:** ACCEPT the connected universal finite-path construction at the stated hypothesis set; RESTRICT the prose no-go conclusion and define the signed endpoint error as above. No core mathematical dispute. This disposition applies to the exact SHA256 identified at the top; any edited source requires its own recorded delta or read-back.
