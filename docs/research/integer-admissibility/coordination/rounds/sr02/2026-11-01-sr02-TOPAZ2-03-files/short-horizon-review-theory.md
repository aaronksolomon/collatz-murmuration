# Independent review of the complete logarithmic-horizon theorem

Date: 2026-11-01.
Reviewer: internal task /root/repair_theory, noncoauthor of the short-horizon theorem authored by /root/repair_certificate.
Method: analytic proof and actual-source inspection only. No numerical execution, parameter scan, trajectory replay, or remote edit.

## Disposition and reviewed snapshot

**ACCEPT SH1–SH2 and the stated whole-path control comparisons, with the explicit eventual-horizon and external-import scope in the source.** No proof correction is required.

Reviewed artifact: [short-horizon-proof.md](short-horizon-proof.md), §§1–7 and its orientation, SHA-256:

    6f21d685aae5b2ed570d39462570b735d827a464b7502edd40899e046baa0597

This is the successor with the AGATE2/04 convergence acknowledgment appended in §7. It retains the original proof in §§1–6.

For each fixed

\[
0<c<\frac{\log_2 3}{\log_2 3-1},\qquad
\sigma>0,\qquad \nu=4.1163051+\sigma,
\]

the accepted statement is eventual and simultaneous over every
\(1\le k\le L(X)=\lfloor c\log_2X\rfloor\):

\[
|T^k(X)-X|\ge\frac{X}{4L(X)^\nu}>0.
\]

This includes possible exact returns in the domain and rules them out within that horizon for sufficiently large starts. It does not exclude a later exact return, supply a numerical onset, or prove the critical horizon coefficient is optimal.

## 1. Descent and recovery occur on the same path

For \(S=x+1\), the exact native formulas are \(S_{\rm next}=(S+1)/2\) at an even source and \(S_{\rm next}=3S/2\) at an odd source. The source uses these correctly.

At a chosen minimum index \(j\), the pre-minimum even-step count \(e_-\) and post-minimum odd-step count \(o_+\) concern disjoint edges. Thus \(e_-+o_+\le k\). The bounds

\[
M+1\ge (X+1)2^{-e_-},\qquad
Y+1\le(3/2)^{o_+}(M+1)
\]

give precisely SH5. Solving it with
\(\lambda=\log_2 3\), \(\beta=\lambda-1\), and
\(\eta=\beta/\lambda\) yields

\[
M+1\ge 2^{-\eta k}(X+1)^\eta(Y+1)^{1/\lambda}.
\]

The exponents sum to one. The formula is valid when the minimum is either endpoint and requires no assumption that the start is a minimum. The alternative whole-count bound is also valid: the maximum of the two lower estimates is at least their common smaller endpoint numerator divided by the smaller denominator, and
\(\min(z,\beta u)\le\eta k\) when \(u+z=k\).

## 2. The absolute import and finite-time uniformity are licensed

I inspected the actual adopted IATI-R3 source at blob

    87500bf97264acf1a348e3a357d5d5ae5e637687

and the explicit statement of the original absolute theorem in EIGER01/14 at blob

    05f4c1c79c4ad56f929c9eeeb21d6201d7f9956b

The latter expressly records arbitrary signed integer coefficients in
\(|p+q_1\ln2+q_2\ln3|\), with \(H=\max(|q_1|,|q_2|)\). Thus the substitution
\(p=0,q_1=k,q_2=-u\), \(0\le u\le k\), has \(H=k\) and covers either sign of the row form. The application does not rely merely on the narrower positive-strip statement of the derived canonical row corollary.

The finite-\(k\) argument is essential and correct. All remaining forms are nonzero because \(2^k\ne3^u\) for \(k\ge1\). Their finite positive minimum can be compared with \(L^{-\nu}\) once \(L\) is sufficiently large. The result is uniform simultaneously over every \(k\le L\) and every possible odd count, without calculating a finite cutoff or minimum.

This review reuses the adopted external theorem and its source/audit chain. It does not claim an independent fresh publisher-paper audit or verification of a numerical effective onset. The parent's current primary-source inspection remains credited to the parent.

## 3. The uniform error estimate preserves closure

For a close endpoint \(E<X/2\), including \(E=0\), the depth estimate and \(k\le c\log_2X\) imply

\[
M+1\ge \tfrac12X^\theta,\qquad
\theta=1-\eta c>0.
\]

Hence \(M\ge X^\theta/4\) eventually, uniformly in the selected time. The correction sum obeys

\[
0\le C_k\le\frac{k}{3M}\le\frac{4L}{3X^\theta}
=o(L^{-\nu}).
\]

The proof fixes one sufficiently large start threshold so that this holds simultaneously for all close endpoints with \(k\le L\). It does not optimize the minimum separately for different count pairs and then combine unrelated witnesses.

The exact identity
\(\log(Y/X)=C_k-(k\log2-u\log3)\), the absolute form bound, and the reverse triangle inequality give
\(|\log(Y/X)|\ge L^{-\nu}/2\). Since \(Y/X\in(1/2,3/2)\),
\(|\log(Y/X)|\le2E/X\). The factor \(1/4\) in SH1 follows.

The far-endpoint case \(E\ge X/2\) satisfies SH1 directly. No minimum-height estimate is asserted for that case. Exact return contradicts the same positive bound rather than being omitted by definition.

Taking the minimum over the complete time interval proves the claim for \(E_L\). Time one has error below \(X\), and SH1 supplies positivity, so the asserted \(Q_L\to0\) has both its upper and lower signs justified. No analogous convergence assertion is made for arbitrary far selected endpoints.

## 4. The supplied control comparisons check

I read QUARTZ2/02 Entry 2 at blob

    514737650c76d625a2bf86266f62ea0635e9ee70

Its \(X_A\ge A2^N\) implies \(N\le\lfloor\log_2 X_A\rfloor\). Applying SH1 with \(c=1\) therefore bounds every time in the entire supplied \(N\)-step path, not only its selected endpoint. As \(A\) grows, \(X_A\) grows, so the eventual statement applies. This remains a finite-path conclusion.

I also read JASPER2/04 §5 at blob

    d3715bc43ab238a6a5fd8b64cd5f441dde1d3220

The odd run is increasing, the subsequent even run decreasing, and every proper state is above the start. Its smallest proper error must occur at the first odd output or the last pre-endpoint value \(2y\). The first odd-output error is \((X+1)/2\), exceeding \(X-y\) because \(y>X/2\). Therefore

\[
E_N=\min(X-y,2y-X).
\]

The source's stronger \(y/X>604/605>2/3\) makes \(X-y<2y-X\), so the endpoint is uniquely closest in that finite path. This is a metric comparison for an existing family, not a new construction or all-time claim.

## 5. Strongest contemporaneous comparison

I directly read AGATE2/04 CNR1 and CNR2 at blob

    b28caa98be8d769835f87cc8a8aa1ee36b33df9a

CNR2.1 is exactly SH6 after notation conversion:
its weights are \(\eta\) and \(1/\lambda\), and its exponential time coefficient is \(\eta\log2\). CNR2.7 gives the same complete logarithmic-horizon domain and the same strict threshold on \(c\), using its directly audited Laurent estimate.

The source's appended acknowledgment correctly treats this as independent convergence on the depth/horizon mechanism. The quantitative distinction here is the already adopted Wu–Wang polynomial detuning bound, giving
\(E_L\ge X/(4L^\nu)\) and \(Q_L=O(\log\log X/\log X)\), in place of the quoted Laurent rate with a squared logarithm. The product identity itself is inherited.

This comparison is not a review of AGATE2/04's separate benchmark construction or its entire work file.

## 6. Limits retained

The source correctly preserves \(E_L\ge E_*\); a lower bound for \(E_L\) does not lower-bound the all-time closest-return distance. It proves neither existence nor absence of a high-precision family at later times. Uniformity holds for fixed \(c\) strictly below the stated threshold; it does not extend to the critical value by taking a limit. No basin, external period floor, peak cap, convergence premise, numerical onset, or new fixed-SR02-row exclusion is introduced.

The result and its control comparisons are accepted at these scopes. No computation was needed for this review.
