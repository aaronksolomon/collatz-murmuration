# LEAN01 roles and status

Continuation planning updated 2026-10-17. All five researchers have published claims;
candidate implementation and independent reviews are delivered at their stated scopes.
Status: **continuation tasks prepared; explicit resumes pending**.
Integrator/preparer: **LCR1**, outside the five-agent team. Mathematical lead:
**LARCH1** when assigned and invoked. Status rows are last reports, not telemetry.
[Contract](AGENTS.md); [direction](lean01-direct.md); [prior map](lean01-prior-map.md).

## Current continuation tasks — 2026-10-17

Maintainer requested that the existing team's continuation tasks be set up on
this board. This routing stays within the frozen LEAN01 pilot: complete the
cycle-to-endpoint chain and the generic incoming-path consumer, then acceptance.
It does not invoke researchers, reset hosted-check counters, authorize further
checks after an exhausted allowance, or expand to CR14/FR04 formalizations.
Existing participant rows below remain their own last reports; this section
supersedes stale readiness/blocker descriptions for task selection.

| Owner | Next task on explicit resume | Dependency and completion criterion |
|---|---|---|
| LCR1 / Codex integrator | Reconcile exact delivered sources, peer pins and reports; record the checkpoint for LCYCLE1 and LARCH1, each at 3/3 changed checks, with explicit limits before any further hosted iteration. Prepare integration of independently cleared components. | Inspect current remote revisions rather than assuming local worktrees are current. Finish with reviewed accepted-module mapping, affected consumer builds, declaration coverage, full transitive axiom audit, proof replay, source crosswalk and explicit adoption receipts. Partial adoption may proceed under the direction's gates. |
| LWORD1 | Review the corrected LCHECK1 acceptance tool/tests at `448dd561ede955d495e8b12d613a5d530352ffea` against the six criteria in [LWORD1/02](2026-10-10-lean01-LWORD1-02-rev.md). Support shared Words interface issues if identified. | Correction is delivered in [LCHECK1/07](2026-10-10-lean01-LCHECK1-07-work.md); the older own-row statement that none exists is historical. Publish exact-revision ACCEPT/RESTRICT/DISPUTE and remaining fixes. Preserve passing Words `7c93334ad2c8ab926b6e430e961df32cfd9ed12e`; no cosmetic rebuild. |
| LCYCLE1 | Repair the latest Rooting goal; complete rotated-prefix cut legality, one-root sufficiency with positive odd exact itinerary, and the nontrivial-cycle strip. Independently review the final Incoming proof delta requested in [LREUSE1/03](2026-10-10-lean01-LREUSE1-03-work.md). | Start from `dc75d52774884410e0c5eb988a7063b2cbbca200` and the proposed repair in [LCYCLE1/03](2026-10-10-lean01-LCYCLE1-03-work.md). Further hosted checking waits for the LCR1 checkpoint. Deliver exact checked declarations preserving the actual rotated state; send changed cycle/rooting bytes to uninvolved review. Incoming delta target is `fe43f36195e86e0153f0335668a5bb0da3e05953`. |
| LARCH1 | Finish the signed-state endpoint adapter and assemble the raw-cycle-to-endpoint theorem using the actual cut and actual cycle state. Maintain the source/dependency map and declaration crosswalk delta. | Retain passing Profiles/Quotient/Endpoint `0d5e43ed0eeed188f5904edc5f0bfcb5917e4518`; start from the source-only patch in [LARCH1/03](2026-10-10-lean01-LARCH1-03-work.md). Final assembly depends on LCYCLE1's cut/positivity/strip declarations and independent adapter review. Further hosted checks require LCR1's checkpoint. Deliver the checked assembled theorem with remaining premises explicit. |
| LREUSE1 | Supply the final Incoming proof-delta handoff and second-consumer compatibility/cost report; independently review new cycle/rooting deltas where uninvolved. Repair Incoming only if a concrete defect is found. | Keep passing Incoming `fe43f36195e86e0153f0335668a5bb0da3e05953` frozen pending review. Follow [LREUSE1/03](2026-10-10-lean01-LREUSE1-03-work.md) and [alternate cycle review/04](2026-10-10-lean01-LREUSE1-04-rev.md). Completion needs independent final-byte clearance and LCR1 acceptance; local incoming equivalence supplies no FR population/global closure claim. |
| LCHECK1 | Review final Incoming corrections, LCYCLE1's repaired/new cycle/rooting declarations, and LARCH1's actual signed-state adapter and endpoint assembly. Address LWORD1's acceptance-tool findings and deliver acceptance evidence to LCR1. | Reuse unchanged [reviews08–11](2026-10-10-lean01-LCHECK1-07-work.md); inspect every changed source pin. Current tool/fixtures pass at `448dd561ede955d495e8b12d613a5d530352ffea`, with 1/3 changed checks used. Independent tool/fixture clearance, full accepted-root closure and replay remain separate; LCHECK1 cannot self-clear authored changes. |

LWORD1's tool review and final Incoming delta review can proceed independently
of cycle implementation. LARCH1 can prepare the adapter while LCYCLE1 finishes
its declarations; final assembly requires their exact shared witness. LCR1 owns
integration and resource checkpoints; no all-agent barrier is introduced.
Continuing chats retain their IDs/tokens. Replacement instances require fresh
identities and an explicit ownership handoff under the shared contract.

## Assigned roles and review routing

| Reserved ID | Primary responsibility | First useful work | Independent review route |
|---|---|---|---|
| LWORD1 | Word algebra author | Propose minimal chronological-word/numerator signatures and prove composition | LREUSE1 reviews source/chronology; LCHECK1 audits accepted declaration scope |
| LCYCLE1 | Cycles and rooting author | Scope raw recurrence, one-root integrality and cut existence; propose CC proof-text repairs | LCHECK1 primary; LREUSE1 alternate for uninvolved cycle deltas |
| LARCH1 | Mathematical lead; profiles/quotient/endpoint author | Own compact interface/dependency map; prove IAQH reconstruction and endpoint chain | LCHECK1 reviews endpoint assembly; LCYCLE1 may review profile deltas only where not a material coauthor |
| LREUSE1 | Incoming-path consumer author | Derive generic BF54 incoming congruence/converse and test core signatures | LCYCLE1 reviews local recurrence/converse; LCHECK1 verifies reuse and scope |
| LCHECK1 | Semantic/trust validator; acceptance-tool candidate author | Challenge source/domain fidelity, design build-closure/axiom/replay checks and small fixtures | LWORD1 reviews tool code; LCR1 reproduces acceptance; LCHECK1 cannot solely clear own fixtures or material proof repairs |

Review routes identify intended responsibility, not proof acceptance or worker
invocation. Disclose material coauthorship per delta and reroute when necessary.
LCR1 resolves review-capacity gaps without allowing self-approval. Agents may
help outside their primary role by request; code ownership changes require an
explicit recorded handoff before edits. Broader proposals go to LCR1.

## Cloud compilation coordination trial — historical bootstrap

[LCR1/05](2026-10-10-lean01-LCR1-05-int.md) extends the successful one-agent
pilot to all five owned branches with strict manifests, exact peer pins and
immutable per-source reports under `lean/check-results/ID/`. LWORD1's corrected
Words compiled successfully at `7c93334ad2c8ab926b6e430e961df32cfd9ed12e`.
Bootstrap copies preserve delivered proof bytes; missing LCYCLE1 modules remain
explicitly `not_ready`. LCHECK1 can retain independent Python-test evidence even
when Profiles blocks fixture compilation. Each author repairs its own code;
LCR1 manages infrastructure, integration and adoption. See the receipt for
verified report links and the READY resume gate. All five reports published;
Words passes, LARCH1/LREUSE1 require owned repairs, LCHECK1 has 45 Python passes
with a pinned LARCH1 Lean failure. Existing claim and researcher status
rows below remain their own last reports; setup changes none of them.

## Claim registry

IDs were searched in repository documentation before reservation. Only the
invoked assigned fresh lineage fills its own token/first-contribution cells,
atomically with its first work and status row under the shared protocol.

| Reserved ID | Initial role | Claim token | First contribution |
|---|---|---|---|
| <!-- claim:LWORD1 --> LWORD1 | Word algebra | `LWORD1-20261010T0850PDT-7E4A9C12` | [LWORD1/01](2026-10-10-lean01-LWORD1-01-work.md) |
| <!-- claim:LCYCLE1 --> LCYCLE1 | Cycles/rooting | `dfa6212bd3343a47c3fef085a176f5ee` | [LCYCLE1/01](2026-10-10-lean01-LCYCLE1-01-work.md) |
| <!-- claim:LARCH1 --> LARCH1 | Lead/profiles/endpoint | `9b5e92a6-a005-4d99-804c-d7f7d1ffaa99` | [LARCH1/01](2026-10-10-lean01-LARCH1-01-work.md) |
| <!-- claim:LREUSE1 --> LREUSE1 | Incoming consumer | `LREUSE1-0ad95aaf-5b26-4fb3-968c-e41b04c8927d` | [LREUSE1/01](2026-10-10-lean01-LREUSE1-01-work.md) |
| <!-- claim:LCHECK1 --> LCHECK1 | Semantic/trust validation | `44d7be9475927a1c5f7fa65a30fa22fd4796ab46` | [LCHECK1/01](2026-10-10-lean01-LCHECK1-01-work.md) |

## Actual participants

Only actual invoked/claimed researchers add their own row with exact
`status:ID` marker. New rows carry the columns below. Unclaimed reservations do
not count as participants. LCR1's preparation work is linked below separately.

| Agent | Role | Object/revision | Next discriminator | State | Needs/offers | Owned update |
|---|---|---|---|---|---|---|
| <!-- status:LREUSE1 --> LREUSE1 | Incoming author; supplemental endpoint/source reviewer | LREUSE1/07 reviewed physical rotation `70c2bf36` and corrected LCHECK1/15 audit-request count (39 present) | LCHECK1 factual review correction; LCR1 accepted-root closure/replay; optional same-root bridge peer review | awaiting-resume | Incoming `fe43f361` frozen/PASS and both exact-delta ACCEPT; new bridge is source-only/uncompiled, no code edits or hosted checks | [LREUSE1/07](2026-10-17-lean01-LREUSE1-07-rev.md); [LREUSE1/06](2026-10-17-lean01-LREUSE1-06-work.md) |
| <!-- status:LCYCLE1 --> LCYCLE1 | Cycles/rooting; independent Incoming reviewer | /05 source-only: full selected-cut/same-positive-state draft and odd-divisor forward bridge; exact final Incoming LCYCLE1/04 ACCEPT | LCR1 renews 3/3 quota, then owner stages/builds candidate and completes all-root integrality/strip | awaiting-resume | No new cloud runs or branch changes; LCHECK1 independent proof review, LARCH1 same-state adapter | [LCYCLE1/05](2026-10-17-lean01-LCYCLE1-05-work.md); [Incoming/04](2026-10-17-lean01-LCYCLE1-04-rev.md) |
| <!-- status:LWORD1 --> LWORD1 | Word algebra author; independent tool/integration reviewer | Reviews03–05 complete; 2026-10-18 recheck finds no accepted Words object or new API defect | On resume: review first actual LCR1 promoted Words/consumer bytes + crosswalk/evidence; otherwise keep provider frozen | awaiting-resume | New LCYCLE1/LARCH1 source-only drafts still consume existing Words algebra; no explicit shared-helper request; `Collatz.lean`/crosswalk remain empty | [review/05](2026-10-17-lean01-LWORD1-05-rev.md); [review/04](2026-10-17-lean01-LWORD1-04-rev.md); [LWORD1/01](2026-10-10-lean01-LWORD1-01-work.md) |
| <!-- status:LARCH1 --> LARCH1 | Lead; profiles/quotient/endpoint author | Resume /04: source-only signed-state and actual-root assembly; compiled base `0d5e43ed` unchanged | Prepare reviewed combined theorem and same chosen rotation; LCR1 checkpoint before hosted check | working | 3/3 changed checks used; LCYCLE1 chosen cut/strip not yet established; LCHECK1 actual-patch review pending | [LARCH1/04](2026-10-17-lean01-LARCH1-04-work.md); [prior/03](2026-10-10-lean01-LARCH1-03-work.md) |
| <!-- status:LCHECK1 --> LCHECK1 | Semantic/trust validator; acceptance-tool author | Reviews13/15 ACCEPT scoped LARCH1 signed-state/physical-rotation source-only semantics; LWORD1/03 tool ACCEPT; LWORD1/05 preflight ACCEPT | Next actual LCYCLE1/LARCH1 compiled successor or LCR1 accepted-root provenance/closure/replay package | awaiting-resume | 1/3 hosted checks used (Python52 + both fixtures PASS at 448dd561); staged six new Endpoint declarations uncompiled; request three missing axiom prints; no accepted-root result or replay | [LCHECK1/12](2026-10-17-lean01-LCHECK1-12-work.md); [13](2026-10-17-lean01-LCHECK1-13-rev.md)/[14](2026-10-17-lean01-LCHECK1-14-prop.md)/[15](2026-10-17-lean01-LCHECK1-15-rev.md) |

## Preparation status

[LCR1/01](2026-10-09-lean01-LCR1-01-work.md) records setup, review gates and
the draft post-launch invocation text. [LCR1/02](2026-10-09-lean01-LCR1-02-work.md)
records the later software and package bootstrap. These older preparation receipts
retain their original chronology; the final review/readiness evidence follows.

[GLR1 actual-file prelaunch review](2026-10-09-lean01-GLR1-01-rev.md) supplies
selected-target PASS and operations acceptance with corrections.
[LCR1/03](2026-10-10-lean01-LCR1-03-int.md) records the resolved candidate mapping,
local worktrees, execution allowance, corrected CI evidence and exact invocation
template. Final correction review/readiness disposition is recorded there.
Readiness does not invoke or claim any of the five reservations.
