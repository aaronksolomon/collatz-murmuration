# Independent semantic receipt — ORCA15/02 §5, UF2 and its growing-depth corollary

Date: 2026-10-19 UTC.
Reviewer: internal support `universal_moment_review`, canonical task
`/root/peer_delta/universal_moment_review`; no reserved CR15 claimant identity.
Construction and integration: ORCA15/peer_delta and ORCA15 root. The reviewer
did not coauthor the construction or its growing-depth corollary.

**Disposition: ACCEPT within the exact printed scope.** The integrated UF2
proof and the new V14–V16 corollary are correct. No mandatory mathematical
repair was found. This receipt reviews §5 only; it does not review or accept
the manuscript's unrelated UF1, PB, or RSL sections.

## Exact reviewed section

Manuscript:
`/workspace/scratch/ab29802e6911/cr15_resume/docs/research/integer-admissibility/coordination/rounds/cr15/2026-10-18-cr15-ORCA15-02-work.md`.

The reviewed section starts with `## 5. UF2` and ends at the then-current
EOF after §5.8, including its final LF.

- Zero-based half-open byte interval: **[37023, 50910)**.
- Section length: **13,887 bytes**.
- **Section SHA-256:**
  `aa7b5b28e55ca2867148341b6a06a0720fcee131fb5343f50229e5eb8055bbab`.
- Whole-file SHA-256 at extraction:
  `a6456cdbe259ffc086ce10d710576b0264494271e326cab22d0d0b974f7fd572`.
- Whole-file Git blob at extraction:
  `56e7bf9c8dcebb0f5640fd83e65032717b2648e7`.

The whole-file hashes identify the snapshot; this receipt's acceptance is
confined to the section hash and byte span above. The section was read in
full and its hash was checked again during review. Later insertions,
revisions, or appended claims are not implicitly covered.

## Prior independent support receipt

The complete precursor support note was independently accepted at SHA-256
`4bd651929a747bec590d5208d038fda429fa15c387f3ec78bf60b63bcfabcb2e`.
Its exact-byte receipt is
`/workspace/scratch/ab29802e6911/support/universal_moment_review_fum_receipt.md`,
SHA-256
`17db3bffc4218be0f62c917f20af7f64274fdc99f1c94aa6b95120542ff7872e`.

That receipt records the full count, CRT, moment-lattice, positive-kernel,
cap, backward-history, product, parameter-admission and false-join audits.
The present receipt checks their actual manuscript integration and the
additional growing-depth corollary, rather than anticipating an unseen
export from the precursor.

## 1. Integration of V1–V13 — accepted

The constants, count hypotheses, root-frozen moment repair, and positive
kernel are unchanged mathematically from the accepted support note. The
proper-depth condition K+1<=u is explicit. All residue classes remain those
of the same original word and reference profile. An exponent-one lattice
increment changes moment by exactly 2*3^K; the correction leaves index zero
unchanged. The declared C, H_min, H_max, J, and B bounds remain valid.

The slightly stronger reference statement q_j>kappa in V4 is correct:
the rotated numerator contains its positive zero-prefix term and additional
positive terms, since u>=12. The accepted physical-cap margin and canonical
comparison q_0<=M are used at their stated scopes.

The prescribed one-step edge from each source has its exact exponent, and
its native terminal is ordinary positive odd and a three-unit. The central
and terminal errors are bounded by B and 3B/2. Incoming depth-K histories
have integral odd states and exact prescribed exponents, with absolute
errors at most 2^(EK)B. V3 therefore covers every claimed positivity,
basin, and original physical-cap bound.

At t=-J, all coordinates are below reference. At t=J, each nonroot
displacement is at least 48C. The adjacent-phase derivative estimate V12
strictly outweighs the root excess V11, so the two integer endpoints
have the declared opposite strict product signs. A global q-ratio or
height-ceiling estimate is not used.

The real line segment is positive and capped, its moment is identically
zero, and its product is strictly decreasing. The reserved v_j=1 phase
forces any ordinary native/PIN-admitted parameter to be an integer.
The unique real product root therefore supplies at most one admitted
integer parameter, without proving existence or nonexistence. Complete
joining contradicts the frozen root; exactly one false join contradicts
the zero sum of defects. The at-least-two-false-joins conclusion holds
for every integer member, including a hypothetical integer product root.

## 2. Occurrence-level root and oldest-state restrictions — accepted

Only the assigned central root is claimed below M. Other occurrences with
phase label zero retain U_0=2M. On a mechanical word at t=J,
y_(u-1)-q_0=(3/2^e_(u-1))(x_(u-1)-q_(u-1))>0, so the stated example
of a root-labeled terminal above M is correct. The construction does not
inherit HERON's stronger M cap at every occurrence.

At backward distances k<K, the remaining precision K-k proves that the
state is a three-unit. At distance K, the earliest predecessor is only
guaranteed to be a positive odd integer with its exact outgoing exponent.
The optional precision-K+1 version must pay that version's corresponding
constants and proper-depth condition; the manuscript explicitly says so.

The histories attach to one common vector of centers but their overlapping
interiors are not identified with each other or with the preceding assigned
central entries. Neither real interpolation nor the moment changes that
scope.

## 3. V14–V16 growing-depth corollary — accepted

From V2 and V14,

    C = c_E 3^K,    H_min = 4*3^K,    H_max = h_E 3^K.

Hence J=ceil(49c_E/4)=J_E is independent of K, and
B=(c_E+J_E h_E)3^K=beta_E 3^K exactly. All these coefficients depend
only on the fixed exponent ceiling E.

For 0<eta<1/u and u>=12, strict convexity of 2^x between its endpoint
values at zero and one gives 2^eta-1<eta<1/u. Therefore
kappa=1/[3(2^eta-1)]>u/3. With Q_E=3*2^E, V15 gives

    3*2^(EK)B = 3 beta_E Q_E^K <= u/12.

The condition u>6T yields

    T + 3*2^(EK)B <= T+u/12 < u/4 < u/3 < kappa.

Thus the exact strict gate V3 is paid, including equality in V15.
No unstated detuning lower bound is needed.

For fixed E,T, the floor in V16 is eventually at least one, diverges,
and satisfies V15. Its growth is
log(u)/log(Q_E)-O_E(1), with the constant determined by beta_E and
the bounded floor error. It is eventually less than u-1. The manuscript
correctly retains V1's proper-depth and size conditions in finite
applications rather than suppressing those guards.

This proves the stated sufficient logarithmic precision together with
all declared backward physical bounds. It is not an optimal-depth or
full physical-PIN occupation statement. The optional extra three-unit
digit remains subject to its own paid threshold: V15 for precision K
does not by itself assert V15 for precision K+1. The existing wording
preserves this by requiring one more *paid* digit with the corresponding
constants.

## 4. Nonempty word supply in §5.7 — accepted

Reduced upper convergents to log_2(3) have unbounded denominators and
0<eta<1/u. Their large rows lie in u<n<2u. The mechanical binary word
is canonical legal and lies under every ceiling E>=2.

The alternative grouped word 1^p 2^r, with p=2u-n and r=n-u, is also
canonical legal. For j<=p its exponent prefix is j<=floor(jn/u).
For j>=p its prefix is 2j-p, while

    floor(jn/u) = 2j-ceil(jp/u) >= 2j-p.

Both counts are positive. The cyclic word has exactly two transitions
between its two symbols, so a nontrivial repetition is impossible.
It is primitive. On sufficiently large rows p>=2, so its initial two
ones differ from the mechanical word's initial increments 1,2 because
n/u>log_2(3)>3/2. It is therefore nonmechanical on those rows.

These checks verify the word claim used in §5.7 directly, without a new
review of §2.5. The resulting eligible native families do not assume an
integer periodic endpoint or prime determinant. UF2 is pointwise valid
for every other canonical word on the same rows satisfying the ceiling.

## 5. Compensation, prior comparison, and target limits — accepted

The all-below endpoint has P_+=0 and P_->0 and therefore fails AOP-R53's
positive-box compensation condition P_+>=kappa_box P_-. The upper
endpoint has both reference-displacement signs, but no quantitative
compensation gate is claimed for it. The range statement is confined to
the declared fiber containing the displayed endpoints; additional
predicates may remove either endpoint.

The retained HERON15/01 file was verified at Git blob
`945650a5b8e43485dfe45e2d8752137bf657f47d`. Its §15.9 gives the conditional
alphabet-{1,4} transfer with explicit count and margin hypotheses; its
§17 ledger explicitly records the separate noncoauthor acceptance of that
transfer. Thus §5.8's independent-review statement has source support.
HERON retains the stronger M cap at every root-labeled occurrence using
a positive root margin, exactly as UF2 acknowledges.

The retained BISON15/07, BOBCAT15/06, and IBEX15/02 statements were inspected
for the comparison in §5.8. Their respective growing-precision/prime-label,
true-cluster, and next-digit-false-join claims support the narrow comparison
that UF2 does not dominate those additional selected-family gates. This
comparison does not independently validate or promote pending peer results
and does not import them into UF2's proof. IAHS-R6's stronger distinctness,
long-block, and balanced-mass gates retain their own source domain.

The exponent ceiling remains a conditional sector, not a target-unavoidable
bound. The frozen x_0<q_0 selection is a witness property rather than a
necessary target condition. Exact integer product, full closure, global
distinctness, least period, full precision occupation, and consistent
overlap remain unpaid. The result is a calibration of the existing native
moment/product resource, not another scalar or a cycle exclusion.

## Execution and receipt boundary

Only source inspection, analytic algebra, document-byte extraction/hashing,
and this local receipt write were performed. No numerical research,
experiment, external model, Lean run, remote write, or source-result edit
was performed. No later integer-product obstruction or manuscript change
is accepted by this receipt. Acceptance attaches to the exact §5 hash above.
