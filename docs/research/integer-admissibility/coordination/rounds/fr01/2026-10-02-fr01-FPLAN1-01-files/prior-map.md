# FR01 prior map — frontier state constraints and method boundaries

Preparation r1. Baseline `de34cbccb5e9354ff6f92cc3dc424eccef6f719f`, 2026-10-02.
Navigation and selection rationale for repo-connected agents, not a self-contained
statement export. No complete theorem is replaced by a table row: read the named
source sections, common context, proof status and qualifications before use.
[Source blobs](source-baseline.json) pin this selection; later source changes need
an explicit intake delta. No dirty source file is imported. Scientific setup
review is recorded in [FPLAN1/01](../2026-10-02-fr01-FPLAN1-01-work.md).

## Reading order and notation traps

1. All: canonical row/head/exposure rows P1–P3, root row P4, CR10 standing P9.
2. State roles: P4–P8, P10 and P12–P15, then only their dependencies.
3. MCC pair: P3/P9/P11/P16 and controls; P12 only if its applicability is proved.
4. Coverage/certificate: all row-level statuses, not all historical proofs.

Use the canonical entrance $x=x_0$ separately from the actual minimum $x_*$.
CBR-R28.5 relates them; it does not identify them. State envelopes depend on
height and this same root. Support means nonzero bridge positions, not a quota
of low-height or low-valued states. A cycle requires one common assignment of
states and prescribed successors. Product equality, histogram equality and
phase-by-phase successor equality are distinct constraints. Criticality notation
is source-local: CBR-Z.1 uses $\delta=1-\Lambda^{-1}$, while the CR10 SC
comparison uses $\Lambda-1=D/3^u$. Translate explicitly; the two quantities
are close here but not equal.

## Strongest prior and required delta

| Claim / target | Strongest prior and source | Relationship / frontier use | Genuine delta required | Disposition / initial function |
|---|---|---|---|---|
| P1 Exact row and scalar window | [CCA-R11](../../../../direct-exclusion/catalan-cofactor-avoidance/results/catalan-cofactor-avoidance-results.md); [OAC results](../../../../descent-completion/order-apery-carry/results/order-apery-carry-results.md), R22 | Certified frontier row, mechanical ceiling, tiny positive excess and nonfiring bottom-generator bound. Imported basin/floor remain explicit. | A new joint restriction; small improvement of the existing generator margin is not a closing mechanism. | Canonical proved at source scopes; LYNX/RAVN |
| P2 Early departure and head coverage | [TRA head results](../../../../shared-research/tractable-row-atlas/results/tra-head-closure-results.md), S113, S127–S129 | S129 leaves sixteen first-support classes, first support at most 28 and FirstShift at most 43. Earlier 67/65 bounds are weaker. | Restrictions covering whole surviving classes and their tails; do not equate head count with tractable root enumeration. | Computer-assisted proved; KITE/LYNX |
| P3 Extensive departure and exposure | [RR results](../../../../descent-completion/relative-response/results/relative-response-results.md), R33; [TRA MCC results](../../../../shared-research/tractable-row-atlas/results/tra-mcc-results.md), S124–S125 | Exact frontier gate yields support at least ceil(u/49)-1, root loss above 2^67 and E(I)/D above 2^65. | Convert same-parent geometry into state restrictions or exact attained deletion; no inference from capacity to attainment. | Canonical proved, frontier gate certified; FALC/WOLF |
| P4 Canonical root, minimum and physical envelope | [CBR zero results](../../../../direct-exclusion/central-bridge/results/CBR-zero-results.md), common context Z.7 and R28.5; [RR results](../../../../descent-completion/relative-response/results/relative-response-results.md), common context | The root is maximum-walk; minimum x_* exceeds x/Lambda. States have height-dependent same-root ceilings, not the root ceiling uniformly. | Sound translation to a common-root inventory and coverage in every allowed root fiber. | Canonical proved on deterministic-zero context; all state roles |
| P5 Genealogy and root feedback | [CBR zero results](../../../../direct-exclusion/central-bridge/results/CBR-zero-results.md), R20, R26, R29, R33 | Incoming residues, low-height population/word bounds, forbidden root bands and clean-window support are existing tools. | A new forced quota or joint eligibility restriction beyond these bounds; conditional row applicability must be checked. | Canonical proved; FALC/HERON |
| P6 Shared state-slot arithmetic | [AOP results](../../../../direct-exclusion/actual-orbit-packing/results/actual-orbit-packing-results.md), R44 | Exact incoming classes, outgoing valuations fixed by each integer, merged residue inventories, common-selection costs and compatibility hierarchy. | New compulsory coupling or strict narrowing; do not treat outgoing labels as independent choices. | Canonical proved; FALC/OTTR |
| P7 Mandatory packets and product costs | [AOP results](../../../../direct-exclusion/actual-orbit-packing/results/actual-orbit-packing-results.md), R45 | Root removed once; overlapping eligibility sets share physical capacity. Hall and cost tests apply to supplied sound packets and one root. | Force packets and useful ceilings, or force phase identification from proved tightness. Root fibers cannot be pooled. | Canonical proved necessary interface; FALC/OTTR/BISON |
| P8 Absorbed constraints | [AOP results](../../../../direct-exclusion/actual-orbit-packing/results/actual-orbit-packing-results.md), R46; R44 comparison hierarchy | Exact product plus labels can imply moment/quotient constraints under stated bounds; moment and histogram closure need not give prescribed order. | An implication not already absorbed, tested against the identical retained predicates. | Canonical proved; OTTR/PUMA/BISON |
| P9 Consolidated CR10 standing | [CR10 LOP8/06](../../cr10/2026-10-02-cr10-LOP8-06-work.md), sections 1–6; [CR10 LOP8/07](../../cr10/2026-10-02-cr10-LOP8-07-work.md) as later task context only | Latest consolidation is coordination-local, not canonical promotion. It prunes actual survivor-rich search, equivalent decoders and rational-family inflation. | A frontier-specific forcing result; do not duplicate CR10 generic remits without identifying distinct scope. | Reviewed standing reused exactly; coordinator/all |
| P10 Endpoint-coupled pattern bound | [KITE10/08](../../cr10/2026-10-02-cr10-KITE10-08-work.md), EP1, with [IBEX10/10 review](../../cr10/2026-10-02-cr10-IBEX10-10-rev.md); EP2–EP4 for limitations | EP1's finite lagged high-set covering inequality can be assessed here. Its binomial bound may be too weak. Asymptotic deeper quotas need criticality conditions and have no supplied effective cutoff here. | A useful finite consequence or a sharper same-parent pattern/placement constraint. No automatic half-column quota. | EP accepted at its scope via CR10 consolidation; HERON |
| P11 Actual survivor-rich exclusion | [LYNX10/02](../../cr10/2026-10-02-cr10-LYNX10-02-prop.md), SC/R0; [OTTR10/04](../../cr10/2026-10-02-cr10-OTTR10-04-work.md), H7/H7b disposition; [CR10 LOP8/06](../../cr10/2026-10-02-cr10-LOP8-06-work.md) | SC/H7 excludes that actual branch under retained imports. Its $D/3^u>19/243$ requirement already conflicts with this frontier's tiny delta. H7b is a complementary population restriction, not first-prefix-failure incidence. | Transfer a genuinely new mass-to-attained-integer-dynamics idea to the live complement, retaining all hypotheses. | Accepted coordination-local theorem; pruning, not new frontier exclusion; WOLF/IBEX |
| P12 Anchored arithmetic interval | [KITE10/09](../../cr10/2026-10-02-cr10-KITE10-09-work.md), AC1–AC5; [CR10 LOP8/06](../../cr10/2026-10-02-cr10-LOP8-06-work.md), section 2 qualification | Conditional on EP's declared domain and supplied geometry. Candidate quotients need not be attained. AC5 small overshoot is one fine-cell step within a fixed coarse slice only. | Prove applicability here and force exact legal decode, or derive an original-parent consequence from all failures. | Accepted with qualification; optional MCC tool, no row license |
| P13 Fixed-root divisor and seam tests | [PUMA10/08](../../cr10/2026-10-02-cr10-PUMA10-08-work.md), P10–P12; [PUMA10/09](../../cr10/2026-10-02-cr10-PUMA10-09-work.md), P13; [FALC10/09 review](../../cr10/2026-10-02-cr10-FALC10-09-rev.md) | Accepted exact OD/R0 model: actual connected blocks, one fixed root, exact same-selection product, odd 3-free states, incoming labels and all windows. P12 residual integrality survives. P13 closes at its root-factor/composed-numerator threshold. | Supply unavoidable connected structure or a sound exact complement; almost-whole trajectory cannot be assumed as a cheap input. | Independently accepted, coordination-local; OTTR/PUMA |
| P14 Information and phase-eligibility boundary | [PUMA10/14](../../cr10/2026-10-02-cr10-PUMA10-14-work.md), exact claim ledger; [FALC10/11](../../cr10/2026-10-02-cr10-FALC10-11-work.md), claim ledger and return | Accepted PUMA P1–P7/P10–P13 are distinct from pending P14–P21 and FALC F8–F11. Prime incidence can hit the wrong phase; broad inventories defeat proposed singleton carriers. Root-moving and fixed-root statements have different quantifiers. | Compulsory narrowed carrier plus prescribed phase eligibility; separately review any candidate used as a premise. | Mixed status, never blanket accepted; PUMA/OTTR/BISON |
| P15 Rational abundance versus integer entry | [IBEX10/09](../../cr10/2026-10-02-cr10-IBEX10-09-work.md), FP/R1; [CR10 LOP8/06](../../cr10/2026-10-02-cr10-LOP8-06-work.md), section 3; [TRA phase-minimal results](../../../../shared-research/tractable-row-atlas/results/tra-phase-minimal-results.md), S98/S104 | Reviewed eventual rational neutral-free factor-diverse family, without effective cutoff/full integer realization. A sufficiently long fixed prefix can leave at most one integer in its root window. | Prove nonempty window and follow that same integer; 45 bits alone do not select one root over the frontier window. | Rational control, not actual-cycle survivor; KITE/BISON |
| P16 Exact descent equivalence | [TRA MCC results](../../../../shared-research/tractable-row-atlas/results/tra-mcc-results.md), S120; [RR results](../../../../descent-completion/relative-response/results/relative-response-results.md), R34/R35/R56/R65 and Open Boundary | Since exposure is already forced here, whole-row MCC is equivalent to row exclusion. Response/saturation statements retain population and return premises. | One positive-zero-sensitive attainment or original-parent first-failure implication. | Open connector; bounded WOLF/IBEX only |
| P17 Physical factor restrictions | [DX factor results](../../../../direct-exclusion/preimage-cover/results/DX-factor-results.md), R1–R4, R17/R18 | Distinct-state collisions and selected large-family exclusions give useful local tests. Huge family cardinality is not exhaustive legal-tail coverage. | Prove unavoidable membership/collision or exploit one shared root across factors. | Canonical proved at named scopes; KITE/HERON/RAVN |

## Controls and exact nonimplications

- Signed integral neutral-free control: [RR results](../../../../descent-completion/relative-response/results/relative-response-results.md), R16, row (11,7), negative parent.
  It challenges sign-free MCC; it is not a positive-MCC counterexample.
- Positive rational neutral-free control: [OAC results](../../../../descent-completion/order-apery-carry/results/order-apery-carry-results.md), R21/R24, row (13,8).
  It challenges legality/exposure-only forcing; it omits integer closure.
- Positive rational neutral pair: [RR MCC return audit](../../../../descent-completion/relative-response/archive/audits/RR-MCC-return-audit.md), row (27,17), carry five.
  Existence of a neutral removal does not imply parent or child zero.
- CR10 FP/R1 retains broad rational structure while missing ordinary integer
  realization. Its asymptotic existence has neither an effective row cutoff nor
  a supplied giant explicit witness.
- PUMA P12's omitted-integrality control and FALC F7's failed numerator-only
  threshold are preserved in P13/P14 sources. Neither is a full-prior frontier
  witness. Wrong-phase prime incidence is not a phase-aware counterexample.
- Existing CR09 pruning: [CR09 LOP8/17](../../cr09/2026-10-01-cr09-LOP8-17-int.md). Retain its exact repaired-P4/depth-22 omissions;
  do not relabel finite-ancestry controls as exact-J2 or full closure.

A useful adverse result names the strongest retained model and its missing
premise. Passing separate tests with separate assignments proves no joint
feasibility. Conversely, a missing full cycle witness is not evidence that a
sound relaxation is empty.

## Selective methodology and update rule

Read [structural heuristics](../../../../reference/ia-structural-heuristics.md), sections 2, 3.1–3.2, 6, 8–9; add 3.3 for descent and 4 for
representations. Filter/union users may reuse [CR08 LOP8/24](../../cr08/2026-09-30-cr08-LOP8-24-work.md), A1–A3/A5 (A4 for
state/representation comparisons) as vocabulary and prior analysis, not a new
obstruction. Do not load historical rounds wholesale.

At a contribution's first substantive checkpoint name the map row, exact source
claim, source revision, differing hypotheses, and relationship: duplicate,
equivalent, corollary, specialization, strengthening, orthogonal, conflict or
unresolved. State the genuine delta before claiming novelty. Repository comparison
is not external-literature novelty review.

New CR10 results after this cutoff are optional intake with their own review
status. Record accepted, conditional, disputed or unavailable evidence in owned
work; do not silently promote a source or rewrite a frozen map. A changed shared
mathematical model requires the next object revision and affected review.
