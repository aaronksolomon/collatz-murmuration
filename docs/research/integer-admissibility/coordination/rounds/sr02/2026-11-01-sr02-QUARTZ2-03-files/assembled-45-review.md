# QZREV2 independent assembled readback — QUARTZ2/03 Entries 4–5

Date: 2026-11-01 UTC. Reviewer: QZREV2, independent noncoauthor.

Reviewed main file:

/workspace/scratch/760141ad51ea/sr02-quartz2/repo/docs/research/integer-admissibility/coordination/rounds/sr02/2026-11-01-sr02-QUARTZ2-03-work.md

Full-file SHA256 of this snapshot:

    aa18a225a392758d9774c713601bf9d5b2da1c7b20963b42167ead8d2a60de99

The hash identifies the snapshot. This receipt covers Entries 4–5 only, including the corrected phase-table heading and the nonzero-error qualification after N2.

**Disposition: ACCEPT the assembled mathematical and evidence interpretation at that scope.** No outstanding correction remains.

This was an analytic and saved-evidence readback. I did not run either research implementation, decode a trajectory, reproduce native updates, or perform a new search. The separate numerical acceptance remains QZNUM2's work.

## 1. Evidence and earlier acceptance used

The power-target source and prior independent review remain pinned at:

- Source SHA256 ce31d89a29ee69824bb7a4a76881a9f4b7d37a3230d27d39fffc0cfeff885149.
- Independent review SHA256 bc5713376df55bd0923dc8c9a752dbef0bc1fcdcf152e46ee9a2cbf90aabf24e.
- Late-prior addendum SHA256 a0e5330ff95084dfbe43c3327b9c29fc3f1359f185fd31a5d8b519ced6df6f80.

I read the complete saved QZNUM2 disposition, the independent run log, and the relevant exact records in the primary report. The main names QZNUM2's receipt with SHA256 a9112c50c3ab216140e61cae94e9de8b4ffafb2243f6f0f0e3199964862934b8. Its reported comparison covers both implementations' recorded branch strings, state-stream hashes and shared exact metrics; this review does not substitute another numerical reproduction.

## 2. Entry 4: exact phase relationship and minimum domain

The construction, strict \(Y<X<2Y\), unique future maximum \(Y\), and exact all-time minimizing time \(q\) agree with the independently accepted source. The whole-path completion supplies the all-time assertion; it is not inferred from an isolated endpoint.

For the odd entrance \(U\), let \(V=2^{K-b}\). The identities \(X=2^bU\) and \(Y=2^bV\) give

\[
E_*(X)=2^bE_*(U),\qquad
E_*(X)/X=E_*(U)/U.
\]

The source's exact precision \(P=\log_2(X/E)\) is therefore unchanged. Dividing by the larger entrance height at \(X\) makes normalized \(Q\) smaller. Both minimizing times are \(q\).

The closest-power assertion at the odd entrance is valid throughout the stated parameter range: \(1<U/V<2^{1/a}<3/2\) for \(a\ge3\). Thus \(V\) is the nearest descending power. All odd-rise states are farther, and every preceding halving value is at least \(2V>U\). Hence the odd entrance's first descent is exactly \(q\); the even entrance's is exactly 1.

The earlier table heading “minimum before the closest point” was inaccurate when its odd-entrance entry was \(V\), because \(V\) is reached at the closest point itself. The reviewed snapshot now says **“Minimum through the closest point, including its endpoint.”** Under that convention:

\[
\min_{0\le j\le q}T^j(U)=V,\qquad
\min_{0\le j\le q}T^j(X)=U.
\]

If the endpoint were excluded, the odd entrance's minimum would instead be \(U\). The corrected heading resolves that distinction. Entry 4's separate statement that the even entrance has minimum \(U\) before its closest point remains correct.

The peak ratio for the odd entrance is asymptotic to \((3/2)^a\); the even entrance's entire-orbit peak is exactly its start. The relative minimum \(U/X=2^{-b}\to0\) and logarithmic minimum ratio \(1-b/H\to1\) are consistent. The source correctly treats these as phase metrics of this explicit paired family, not as a universal invariance.

The late absorption into AGATE CNR5 and ONYX's complete terminal class is accurately stated. It supersedes the earlier CNR4-only comparison and does not claim a distinct changing-word closeness mechanism.

## 3. Entry 5: recorded evidence and censoring

The sixteen-row table agrees with the saved independent disposition and run log. Its fifteen repeated-state certificates and one censored case are distinguished. The recorded updates, earliest minimizing times, display scores, and minimum-status labels match that evidence.

The complete branch strings and state-stream hashes refer to the complete **recorded** histories, including the censored terminal state. The A=665 tall case has no certified unseen future. Entry 5 correctly retains only \(E_{10000}\), and states \(Q_*\ge Q_{10000}\) conditional on nonzero all-time error, with a potential future exact return treated separately.

The a=2 power-target observation is explicitly kept outside Entry 4's approximation hypothesis. The least cylinder representatives are supported by their recorded traces; the large-lift B1–B7 theorem is not silently applied to those representatives.

For A=665, the distinction between the proper state at 1054 and the prescribed endpoint at 1055 is consistent with the independent finite-excursion check. The base and least cases have completed future certificates; the tall case does not. The comparison of similar absolute precision at different starting heights is appropriately described as a matched finite observation.

## 4. N1: worse detuning can accompany a better actual return

The saved X=1403 records state:

- At time 8: five odd inputs, endpoint 1333, signed residual \(-70\), affine numerator 319 and denominator gap 13.
- At time 54: thirty-four odd inputs, endpoint 1367, signed residual \(-36\), preceding minimum 47 first reached at time 16.

The independent disposition certifies exhaustion of that future and the later all-time minimum. The assembled interpretation uses one native trajectory, rather than comparing unrelated endpoints.

Algebraically,

\[
1-\frac{3^{34}}{2^{54}}
>
1-\frac{3^5}{2^8}
\]

is equivalent to
\[
\frac{3^{29}}{2^{46}}<1,
\]
exactly the stated positive integer determinant comparison. Thus the later endpoint has the larger homogeneous coefficient gap while having the smaller actual error. The conclusion that coefficient-gap ranking alone fails on this path is valid.

This is a finite counterexample to that ranking rule. It is not an infinite high-precision family or an asymptotic population inference.

## 5. N2: affine factorization and logarithmic domain

For a nonempty prefix, \(R=3^a/2^k\ne1\). With \(D=2^k-3^a\) and \(\mu=\rho/D\),

\[
T^k(X)-X
=(R-1)X+\rho/2^k
=(R-1)(X-\mu).
\]

Taking absolute values and dividing by \(X>0\) proves N2 for either sign of the endpoint residual or of the rational root. It also remains an algebraic identity at an exact return.

The reviewed source now explicitly restricts the sum of the two negative logarithms to **nonzero error**. At exact return \(\mu=X\), the second factor vanishes and its logarithm is not finite; the case remains separately labeled EXACT RETURN. This resolves the earlier diagnostic-domain ambiguity.

The recorded split at time 8 and time 54 matches the report's displayed detuning and root-distance contributions. Their sum is the same affine precision identity, not two independently chargeable budgets. A contribution can be negative; the X=7 example correctly illustrates a root-distance factor above one. Rounded zero or small display noise in a large case is not promoted to an exact cancellation statement.

## 6. Remaining interpretation boundaries

The X=4614 valley at time 31 occurs before its closest state at time 73. The later complete-orbit minimum 1 is not substituted for that relevant earlier valley. The finite first-descent/all-time discrepancy is accurately separated from an asymptotic claim.

The named starts were registered controls. The text does not infer a typical distribution, an all-start theorem, an unbounded positive-\(Q\) family, or completeness of ONYX's different signed-unit probe. The original fixed SR02 exclusion question is unchanged.

## Final status

**ACCEPT Entries 4–5 of the hashed snapshot as assembled.** Both identified wording/domain issues are corrected. The numerical claims retain QZNUM2's existing independent receipt and its explicit censored case; this semantic review adds no native execution or broader numerical acceptance.
