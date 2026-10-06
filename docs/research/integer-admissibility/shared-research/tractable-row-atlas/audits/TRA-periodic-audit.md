# Periodic Carry Return Audit

Date: 2026-09-09

Status: mathematical integration verified as `TRA-S57`–`TRA-S62`, including
`TRA-S57a`, `TRA-S60a` and `TRA-S61a`. The subsequently supplied preceding
response is now verified and compared in the
[ladder reconciliation audit](TRA-ladder-audit.md).

## Source And Integration Boundary

The received second follow-up, “An arithmetic obstruction to every finite
periodic-carry repertoire,” is preserved verbatim in
[the source snapshot](snapshots/2026-09-09-periodic-return.txt).
SHA-256: `ad0e5bebeec3b1943b3c1785cb09413e6b782941e842c0b18cc485e30ed926d1`.
The snapshot includes the two unresolved pasted-filename references.
They are not treated as additional supplied documents or theorem imports.

The [new results](tra-sync-results.md#arithmetic-defect-context) give
complete local derivations. The rational parity-prefix argument is proved
directly; no external parity-correspondence theorem, literature novelty
claim, signed-orbit classification or convergence conjecture is imported.
The periodic-carry conclusion is conditional only on the actual eventual
periodicity of the specified finite collection of signed integer orbits.

## Claim Disposition

| Received claim | Integrated disposition |
|---|---|
| Defect identity as rational first arrival | `TRA-S57`, proved; parity is defined on rationals with odd denominator and all-length uniqueness follows from deterministic first arrival. |
| Lemma 1: non-return sign interval | `TRA-S57a`, proved for the actual parity map; endpoints are excluded. |
| Theorem 2: successful-tail isolation | `TRA-S58`, proved in both exponent directions. The length-two case and inverse powers of three are explicit. |
| Numerator-ladder alternative proof | Compatible with the rational proof; retained in the source. Its “first e steps” refers to the first e one-contributions, not e parity bits. No separate result needed. |
| Corollary 3: carry-55 all-slack progression | `TRA-S59`, proved from the displayed eight-bit identity and the already proved period in `TRA-S56`. No new computation is required. |
| Claimed success at m=146 and “late successful re-entry” | Initially withheld because this return supplied no witness. The preceding response subsequently supplied the verified `TRA-S64` witness; see the ladder audit. It is not a premise of `TRA-S57`–`TRA-S62`. |
| Theorem 4: every progression has a failure progression | `TRA-S60`, proved as existence, without an effective procedure for detecting an empty success intersection or a density conclusion. |
| Corollary 4.1: finite affine-ray intersection | `TRA-S60a`, proved; the pullback is an integer progression because the refined image step is divisible by the original affine-image step. |
| Equation (17): all-slack equivalence | `TRA-S61.3`, proved for isolated suffix codes once the signed prefix has a positive even count. It is not equivalent to ordered-head or physical admission. |
| Theorem 5: finite periodic repertoire | `TRA-S61`, proved under the stated hypothesis; captured carries are removed by `TRA-S55`, and every other negative period contains an even step. |
| Adaptivity cannot repair that repertoire | Retained within `TRA-S61`: every selectable carry fails on the same progression. No computational-resource restriction is used. |
| Finite-state scanner consequence | `TRA-S61a`, proved with an explicit deterministic finite-state, time-homogeneous, eventually periodic-input model. Bounded data alone do not imply periodic input. |
| Corollary 6: complete-cone escape limit | `TRA-S62`, proved with `TRA-S47`, `TRA-S55`, `TRA-S49` and `TRA-S41`; the carry restriction and surplus zero/one domain are explicit. |
| Actual critical-window transfer and proposed next obligations | Open; recorded in Work Entry 44 as the received proposal. No actual surviving carrier, no-target proof or generic row exclusion is inferred. |

## Proof And Dependency Checks

The rational endpoint identity forces every intermediate prescribed state
to have odd denominator: cut the word at an arbitrary prefix and use
invertibility of the remaining power of three modulo that prefix's power
of two. Exactly the parity-matching branch preserves the odd-denominator
domain. Ending in one then rules out earlier arrival at the fixed point
zero and proves uniqueness even across different candidate lengths.

For two exponents with the stated congruence, their rational seeds agree
modulo the whole successful prefix length's power of two. Each actual
shared step lowers the dyadic valuation of their difference by one. The
endpoint difference is exactly the expression in `TRA-S58.2`: it is
strictly between minus one-third and zero for a larger exponent, and
strictly positive for a smaller exponent. Neither region can reach zero.
This also handles the possibility of a shorter competing tail, because
the shared successful prefix ends in one. Repeated squaring supplies the
declared arithmetic step; no order-of-three table is assumed.

The carry-55 specialization uses the exact word `00110101`, with numerator
$4\cdot27+8\cdot9+32\cdot3+128=404$. The period
$-7\mapsto-10\mapsto-5\mapsto-7$ already appears in `TRA-S56`.
At $m=5+192j$ its defect count is $4+64j$ and magnitude is five.
The first new failure length is 197, beyond the old finite probe. This
poses no gap because the statement is derived symbolically for all $j\ge1$.

To synchronize carries, align a progression to their certified periods
after their transients. A noncaptured negative integer period has at
least one even step: an all-odd period would fix only minus one.
The aligned even counts are affine with strictly positive integer slopes,
so successive arithmetic refinement preserves all previous failures.
If every carry is captured, a sufficiently late original progression
already suffices; no nonempty family of rays is needed.

The full-cone transfer uses suffix admission only as a necessary condition
for an actual upward word. Carry zero freezes the suffix; the original
head cone then has only its strict partner with $k+2$ excursions. Carry
one is captured and its required shifted head is excluded by `TRA-S49`.
No completeness of a selected chart is substituted for the whole-cone
interface. A prior intersection preserves missing escapes but need not
retain either baseline or inherited partner.

## Notation Reconciliation

| Received notation | Integrated family-local notation |
|---|---|
| integer magnitude a | `Mag`; reserve the mechanical increment family a |
| defect weight e | local integer b; reserve e for prime-power depth and z for row zero count |
| defect word R | H_def; avoid the canonical parity-cylinder R family |
| length L, step P_L | `DefLen`, `IsoStep(DefLen)`; preserve bridge L and existing P families |
| rational seed xi | x_def(Mag,b), explicitly in the auxiliary rational domain |
| successful exponents D_a in fraktur | `DefWeights(Mag)`; avoid the determinant base |
| carry C, repertoire P | `Carry`, `CarrySet`; use existing `SufCarry_m` for a word's terminal carry |
| all-slack set A_C | `SuffixLengths(Carry)`, defined as isolated code admission |
| progression M, excursion budget r | `FailAP`, b_exc; preserve Knight rank r |

These are local descriptive operators, not new global registry entries.
The received snapshot retains its notation unchanged.

## Reconciliation Status

The new isolation theorem adds a different quantifier statement to
`TRA-S48`–`TRA-S50`: fixed slack already gives eventual stabilization,
whereas a fixed finite periodic carry set now has common failures uniform
over all slack. Neither statement implies that these abstract lower words
occur in a surviving actual critical component. The canonical ceiling
audit also remains conditional on a compatible prefix and complete row.

The finite carry-55 outcome remains exactly the recorded domain
$4\le m\le128$ with successes at $m=5,14,15$. It is neither extended nor
reclassified as an empirical result by this theorem. The subsequently
verified $m=146$ witness is recorded separately as `TRA-S64`; it changes
neither the old finite domain nor this failure-progression theorem.
Arithmetic failure does not determine whether the full success set is
finite or infinite.

The initial pass deferred comparative reconciliation until the preceding
response arrived. That comparison is now complete in the ladder audit and
Work Entry 45: the late witness and the method limit are compatible, while
the successful-tail transfer proposal does not cover common failure
progressions. No direction replacement or compute activation follows from
the comparison. The existing physical-realization interface remains open.

## Validation

At the first integration, all nine new named results had unique headings
and one dedicated theory index entry each. The results file then had 246
unique equation tags. New local file links resolved, Markdown fences were
balanced, and the ledger was sequential through Entry 44. The source
snapshot matched its recorded SHA-256, and `git diff --check` passed.
No computation or test suite ran in that first pass. Subsequent validation
is recorded in the ladder audit.
