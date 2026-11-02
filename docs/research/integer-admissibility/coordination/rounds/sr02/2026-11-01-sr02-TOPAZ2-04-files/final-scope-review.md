# Final scope check: assembled Entries 4–6 and late peer reviews

Reviewer: TOPAZ2 internal task `capacity_theory`, 2026-11-01.
No research execution, numerical reproduction, trajectory replay, or
formal check was performed. Document hashes identify the read sources.

## 1. Authorship and exact cutoff

This reviewer materially authored the fragment-correction theory and
earlier supplied the anchor-height inequality to the root. Accordingly
this receipt does **not** independently approve FC1–FC12 or AH1–AH5.
Their noncoauthor receipts remain the applicable mathematical reviews.
The check of Entry 4 below is assembly and scope consistency only.

The reviewer did not author the connected compensation construction,
JASPER2/07, ONYX2/05, or the root's late JASPER/ONYX reviews. The separate
connected-compensation review remains the pinned noncoauthor acceptance
of that construction; this receipt checks its assembled summary rather
than claiming a new review of the reviewer's own receipt.

The assembled work was read through Entry 6 at SHA-256

`e5652edb9f2d01db272c804a03396dc43d92737f9dca9cfec919efb2b09e58b7`.

Any later evidence/actual-return entry is outside this read cutoff.
Appending such an entry does not retroactively extend this review's scope.

| Read source | Exact pin |
|---|---|
| anchor-height-continuation.md | SHA-256 `2564011462fda15cbc0ddc84eed8b66b323d0f31fea25d36f681c399c95e8ad2` |
| anchor-height-review.md | SHA-256 `a40514496d7b274e2630bda90f9d1ec941bfd21caa7f9890520532553b3cab59` |
| connected-compensation-analysis.md | SHA-256 `cc3007f575b4f9ae2dcbaa5522c609d06a89eb41af5a607c6f7ff921c436155f` |
| connected-compensation-review.md | SHA-256 `52dc4d5cc288b569d0ea52227a13c5b6ad80c76739b5f3095a8c89ce0252741f` |
| late-agate-review.md | SHA-256 `a1f0da3d5dbfb3fbc541169c3520f541b0eecdfde722ca43ae3038b29dcbbdef` |
| late-jasper-review.md | SHA-256 `0e2ca36cc119f13560bf19031f15dff4000632d4477927e0c12747aa49630a3d` |
| JASPER2/07, fetched and read directly | Git blob `f34c72040c67b438150f0d57154e5e40de7a44c7` |
| late-onyx-review.md | SHA-256 `98209cf3fb2ecf7e9f2bfd471e15396725a353b25846c35680f45690ae8c52ab` |
| ONYX2/05, fetched and read directly | Git blob `bb8ef74c5c009385547d7d93fd7085e656cc3fbf` |

**Disposition:** no material mathematical or scope correction is required
in the reviewed assembly. The specific independent checks of the new
JASPER/ONYX review claims are recorded below. This is not blanket
independent acceptance of every result authored within TOPAZ2/04.

## 2. Entries 4–5 preserve their reviewed boundaries

Entry 4 correctly distinguishes anchor records from distinct physical
states, retains the factor-two overlap at B-to-A seams, and does not call
the selected boundary states odd without an additional guard. It preserves
strictness at a zero numerator in the height-demand inequality.

The always-available one-bit specialization is explicitly described as
nonfiring at the E64 interface. The text does not infer that all possible
parsing constraints are jointly feasible merely because this one parsing
is permissive. It preserves the possibility of another guaranteed parsing
and the additional same-minimum and residue/history conditions required
before applying E64 capacity. These statements match the actual
noncoauthor anchor-height review.

Entry 5 matches the earlier independent connected-control receipt. Its
bounded high-sector rational profile supplies exact affine closure and
correction, while its native integer lifts supply a finite path at much
larger roots and incur a nonzero deficit. The two witnesses are never
combined. The stated native minimum and peak belong to the displayed
finite path; no all-time minimizer or high-precision family is inferred.

## 3. Entry 6.1: AGATE uptake is a scoped report

The assembly accurately reports `capacity_audit`'s actual A9/A10 receipt.
It keeps m>=4255 as a reviewed candidate under the identified E64/SRNP
and A7 dependencies, without calling it canonically adopted. The earlier
registered eight-height table is not represented as including a new
4255 calculation.

The A10 analytic guards are separated from its complete finite scan,
source list, maxima, uniqueness claim, and 38/39 consequence. The stated
absence of TOPAZ trajectory replay is consistent with the receipt's
finite affine proof-arithmetic scope. This check does not independently
reproduce the AGATE certificate or extend that review to later evidence.

## 4. Independent JASPER clarification and guard check

The actual JASPER2/07 revision confirms the root's scope. Its first-odd
numerator extrema, one common future iterate, same numerical output
floor, cycle injectivity and conservative finite-path terminal loss give
the stated C1/C2 necessary bounds. Different odd-count groups can have
overlapping enclosing output intervals; summing their upper capacities
is safe. A minimum across declared clocks continues to concern one cycle.

The layer integral C3 is the same correction resource. C4 follows from

\[
d_0<E<\frac r{3m}+\frac{u-r}{3(H+1)},\qquad
d_0=\frac D{2^n},\quad H>m.
\]

The root's activation clarification is exact. Put
\(a_0=u/(3d_0)=u2^n/(3D)\). The strict lower bound on r permits
r=0 precisely when its right side is negative. It therefore forces a
positive integer r when \(H+1\ge a_0\), including equality. The
smallest integer threshold compatible with both that condition and H>m is

\[
H_{\mathrm{first}}=
\max\{m+1,\lceil a_0\rceil-1\}.
\]

The source's \(\lceil a_0\rceil\) remains a sufficient conservative
choice on the SR02 minimum range. This is a wording/minimality refinement,
not a failure of C1–C4.

The proposed odd-anchor guard is also correct with its strict endpoint:
if an actual even state x satisfies x<H<=2m, its successor x/2 is below
m, contradicting global minimality. Thus every actual boundary state
STRICTLY below such H is odd. For integer H, the matching inclusive
interval for JASPER C1 is [m,H-1], not [m,H]; the even state 2m is not
excluded when equality is included. Anchor multiplicity and the same
cycle's numerical floor must still be retained. No binding combined
capacity/demand comparison is established by this guard alone.

The review does not use the external interval-compression paper as a
premise, certify its deep theorem, or settle earlier JASPER review debts.

## 5. Independent ONYX scope and algebra check

The uniform affine maximum and the correction normalization in the actual
ONYX source are correct:

\[
\rho(W)\le2^{n-u}(3^u-2^u),\qquad
S_W(X)\le
\log\left(1+\frac{2^{n-u}}X(1-(2/3)^u)\right).
\]

At X>=2^n this proves both S<2^{-u} and
\(\exp S<1+2^{-u}\). The latter comes directly from the bound on
the expression inside the logarithm; it is not inferred by the false
general rule S<t implies exp(S)<1+t. With the inherited row demand,
the endpoint deficit and least-cylinder-representative distinction in
the root's review follow. They do not bound closer returns at other times.

The descent–rise–descent parameters supply all joins natively. For
\(q=(t2^c+1)/3^b\), q is odd, and
\(R_j+1=3^j2^{b-j}q\) gives exactly b odd branches followed by the
specified even terminal descent. The converse recovers the same q, so
the stated class is complete at its declared three-run shape.

Under X>2M, the provided whole terminal future lies strictly below X/2.
A core incumbent of error at most X/2 exists; therefore the entire later
future cannot improve it. Clipped bracketing on the increasing rise and
decreasing dyadic list, plus the first halving when present, gives the
at-most-five-candidate rule. Excluding time zero and resolving ties by
earliest time preserve the all-time statement. The all-future guard is
indispensable and is retained in both review and assembly.

Every winner has value at least X/2. Applying that fact to either the
rise or the descent gives

\[
k_*<(\log_2 3)b+2
\le(\log_2 3)\log_2(X+1)+2.
\]

Only after locating the actual all-time minimizer in the eventual short
horizon is the imported short-horizon precision theorem applied. O5.9
therefore remains conditional on its explicitly licensed theorem and
does not acquire an effective finite-row onset through this review.

Finally, the exact odd-run correction and the fixed-row failure of this
single-rise class are correct. The terminal future cannot lend correction
while the original core's counts and endpoint remain unchanged. Entry 6.3
correctly treats the all-word cylinder shortage as broader than TOPAZ's
selected native lifts, while preserving the latter's explicit rational
comparison and exact same-word deficit as a scoped receipt.

## 6. Final boundary

The assembly retains unresolved native compatibility, target-valid parsing,
and many-rise recovery questions. It does not turn candidate minima into
canonical adoption, numerical scalar feasibility into a native cycle,
one permissive parsing into an all-parsing feasibility theorem, or a
finite-path return into an all-time precision statement.

No further proof correction was requested. Later source revisions,
numerical evidence, publication readbacks, and the forthcoming actual-
return entry retain their separate verification obligations.
