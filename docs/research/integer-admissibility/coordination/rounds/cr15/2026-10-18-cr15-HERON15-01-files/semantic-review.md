# H15C1 — independent semantic review of HERON15/01

Reviewer: **H15C1**, independent noncoauthor internal reviewer.
Reviewed object: `2026-10-18-cr15-HERON15-01-work.md`, complete sections 1–7 and orientation.
Reviewed SHA-256: `09633545962a15437fc322cb6badbcd950f4f17f738adf1f9e7138cdfbb9f736`.
Reviewed Git blob: `8c7e309b4fa78514875e98bbe653e598dacd0c2c`.
Parent-reported publication commit: `7a448a0f52d984875e192f70e86525b5697f0aec`.

**Overall disposition: ACCEPT within the packet's expressly stated domains.**
No proof defect or mandatory mathematical scope repair was found. Acceptance
is of a dependent analytic strengthening and its declared local calibrations;
it is not acceptance of a generic exclusion theorem or an attained global
nonclosing scalar family. The packet already preserves those distinctions.

## Objects and exact dispositions

| Object | Disposition | Checked point |
|---|---|---|
| H15-NR1.1–5 | ACCEPT | One full native source class, positive representative, matched terminal interval, and exact positive past converse |
| H15-CAP1.1–3 | ACCEPT | Exact strict-cap counts, every local defect attained, nonemptiness exception, and precise equality thresholds |
| H15-PIN1.1–3 | ACCEPT | Original canonical indexing and wrap, cancellation of starting height, two-cap guard, and exclusion of KITE's nonzero alias |
| H15-PIN1.4 | ACCEPT | Proper suffix guard `3^s >= M`, with the explicit `s < u` condition and at most one saved step |
| Section 3 calibration | ACCEPT | Exact nonempty proper local example on `(1,2,2)`; the omitted edge and root endpoint fail |
| Section 4 KITE disposition | ACCEPT | Inclusion remains true but the nonzero branch is empty; moment repayment does not activate |
| Section 5 signed calibrations | ACCEPT | Both defect signs occur in the declared local relaxation and fail the required capacity guards |
| Section 6 source/target/gate accounting | ACCEPT | Dependent native/past information, no second arithmetic resource, actual-cycle coverage only with displayed guards, and unpaid global continuation |

## NR1: the terminal upper bound is proved, not assumed

The complete affine congruence is exactly the native class modulo `2P`.
`B` is odd because its initial term is odd and its later terms are even;
`P` is even and `A` odd. Thus the representative in `[0,2P)` is a
nonzero odd `r_*`, and its affine terminal is positive odd. Splitting the
chronological numerator at each prefix gives integral intermediate states.
The integral recurrences, working backward from the odd terminal, give
oddness at every phase; hence every specified outgoing valuation is exact.

The potentially vulnerable step is shifting to `r_*-2P`. At prefix `j`
the shift is exactly `2^(N-E_j+1) 3^j`, including the terminal shift
`2A`; these are even integers. The shifted history is therefore integral
and odd at every phase. Its first value is negative, and the forward map
`(3v+1)/2^e` sends each negative odd integer to a negative value. Therefore
the shifted terminal `z_*-2A` is strictly negative. This proves
`0 < z_* < 2A` with the correct strict endpoint.

Every positive native source is `r_*+2Pk` for a unique `k >= 0`;
all such shifts remain native and positive. A positive odd receiver in
the exact past class is congruent to `z_*` modulo `A`; parity upgrades
that congruence to modulo `2A`. Since `z_*` is the least positive member
of that odd class, its index is also nonnegative. The asserted positive
past predecessor and full prescribed native history follow. No implicit
nonnegative-predecessor assumption is being inserted into the statement.

## CAP1: endpoints, counts, and quantifiers

For a strict cap `r_*+2Pk < U`, the permitted nonnegative integer
indices are exactly `0,...,C_x-1`, where `C_x` is the displayed
nonnegative ceiling. This includes equality `U=r_*`, which makes the
set empty, and equality `U=r_*+2P`, which leaves only index zero.
The receiver count behaves identically. All finite positive real caps
allowed by the statement are covered; integrality of the caps is unused.

When both counts are positive, differences of the complete source and
receiver index intervals fill exactly `[-C_y+1,C_x-1]`. Every value is
attained by two native histories of the same prescribed complete word.
It follows that every admitted pair joins exactly when both counts are
one. This necessity belongs to the declared two-cap local relaxation:
additional multiblock constraints could force joining on a smaller subset.
The packet states that restriction explicitly. The simplified sufficient
thresholds `U <= 2P`, `V <= 2A` and the word-dependent thresholds are
all correct for strict caps.

## PIN1 and KITE absorption

On the original cyclic segment,
`N=Delta+L_t-L_v` gives both displayed cap/period ratios exactly,
including segments crossing the canonical boundary. Thus the minimum
guard is precisely the pair of sufficient cap comparisons in CAP1.

KITE's stronger guard gives `A >= U_v = 2^(L_v+1)M`.
The strict clock bound `2^Delta > A/2` therefore yields `2P > U_t`;
also `U_v <= A < 2A`. Existence of the supplied source and receiver
then forces both native indices to be zero. In particular `z-y=2A`
is impossible. Equivalently, that alias would make the receiver's
predecessor `x-2P < 0`, contradicting the positive past converse.
Neither argument uses product or first moment.

Consequently the retained KITE inclusion and its necessary alias
conditions are correct statements with an empty nonzero branch. Every
checked seam closes individually. For a nonempty unchecked complement,
KITE's strict cap inequality remains algebraically true with zero
left side; for an empty complement its existing separate all-checked
case applies, not a fictitious strict inequality `0 < 0`. HERON's
disposition respects that existing exception.

The subsequent use of AOP-R61 is correctly conditional on both scalars
and the precise applicable domain. The packet explicitly preserves its
real two-block dichotomy, coprime ultra-close closure conditions, and
distinct hard-integer disjoint-cycle alternative. It does not infer
unconditional two-break closure or a universal three-break minimum.

## Proper suffix and exact calibrations

At the original canonical root, `L_v=0` and
`Delta=ceil(sn/u)>s log_2 3`. The minimum cap/period guard therefore
reduces to `3^s >= M`, with a strictly larger dyadic comparison.
Properness `s<u` remains separately required. If the least depth for
`M` is `s_*`, the depth for `2M` is at least `s_*` and at most
`s_*+1`, because `3^(s_*+1) >= 3M > 2M`. The claimed saving of at
most one step is correct.

For `(u,n)=(3,5)` and `(1,2,2)`, the chronological mechanical
numerator is `9+6+8=23`, `D=5`, and all heights are zero. The
suffix `(2,2)` has `(P,A,B)=(16,9,7)` and least pair `(1,1)`.
Its true local history and receiver meet all stated caps; `9>=23/5`
but `9<46/5`. The original exponent-one edge cannot be the outgoing
edge of state one, whose actual valuation is two; also `D*1 != 23`.
The packet correctly marks those full-word gates as failed or omitted.

For the original one-step exponent-two block, `(P,A,B)=(4,3,1)`
and both cap counts are two. The histories `9 -> 7` and `1 -> 1`
have actual valuation two and yield the displayed defects `+6` and
`-6` under the stated separate source/receiver choices. All displayed
states are positive odd and below `46/5`. Both native periods are
below their corresponding caps, so the gluing guard fails. These are
local witnesses only. State one, the three-divisible source/past state,
small basin, distinctness failure, absence of a full endpoint, and
unpaid global scalar/identity conditions are accurately disclosed.

## Source, overlap, and provenance

I inspected the directly cited AOP-R56, R59, R60, R61; IAQH common
context, R13 and R14; PUMA15/02; KITE15/01; and the relevant
BOBCAT15/01 statements. AOP already supplies the full native class and
prefix converse. PUMA15/02 explicitly proves the positive past converse
and a one-center strict-cap count. H15-NR1/CAP1 reorganize that same
integer genealogy; the substantive scoped consequence is the elimination
of KITE's alias and the weaker suffix selector. The packet does not
claim the imported converse as new. IAQH-R13's adjacent PIN transcript
and this complete-block transcript have different hypotheses; there is
no claimed independent full-determinant budget or blanket supersession.
IAQH-R14's genuine-cycle population bounds are not improved here.

The five local source mirrors each contain exactly one extra final LF
relative to their cited remote bytes. Independently hashing the mirrors
after removal of that LF reproduces all five printed source Git blobs:

- AOP: `7726e50008a7e30f054a41757f4dc0953fee2a10`.
- IAQH: `d1e5fbaded3d67573075620a1aa6aff64649ce6a`.
- PUMA15/02: `09241b865dba2f0ea40d67f8df91b8b021a6cb2c`.
- KITE15/01: `5b03f428807fbe0df17e833a14a739c5716d4417`.
- BOBCAT15/01: `024351724175f1d9ac0efac063b18c18b09138e9`.

This is a semantic review of the exact candidate bytes identified above.
The publication commit was supplied by the parent and was not independently
queried remotely by this reviewer. Source inspection, analytic checking,
and document hashing only: no numerical search, code experiment, external
model, installation, Lean, board claim, or repository/remote write was made.
