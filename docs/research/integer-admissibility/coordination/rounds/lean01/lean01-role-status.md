# LEAN01 roles and status

First-wave assessment, 2026-10-10. All five researchers have published claims;
candidate implementation and independent reviews are delivered at their stated scopes.
Status: **five-agent cloud compilation READY; explicit resumes pending**.
Integrator/preparer: **LCR1**, outside the five-agent team. Mathematical lead:
**LARCH1** when assigned and invoked. Status rows are last reports, not telemetry.
[Contract](AGENTS.md); [direction](lean01-direct.md); [prior map](lean01-prior-map.md).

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

## Cloud compilation coordination trial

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
| <!-- status:LREUSE1 --> LREUSE1 | Incoming consumer; independent word chronology reviewer | Incoming r1 frozen candidate; Words r2 semantic review ACCEPT | LCR1 bounded Words/Incoming checks and LCYCLE1/LCHECK1 exact-revision review | awaiting-resume | Candidate f40f1819 verified; local elaboration, axiom audit, replay and independent Incoming review pending | [LREUSE1/01](2026-10-10-lean01-LREUSE1-01-work.md); [review/02](2026-10-10-lean01-LREUSE1-02-rev.md) |
| <!-- status:LCYCLE1 --> LCYCLE1 | Cycles/rooting | Raw-cycle and chosen-cut interface r1; exact CC proof-repair patch | Complete candidate proofs on Words b87ad7ac; local build/replay | working | LCHECK1: review exact CC patch; LARCH1: use retained cut/state; LCR1: local checks needed | [LCYCLE1/01](2026-10-10-lean01-LCYCLE1-01-work.md) |
| <!-- status:LWORD1 --> LWORD1 | Word algebra author; acceptance-tool reviewer | Words compile PASS; LCHECK1 tool review `LWORD1/02` = RESTRICT on mutable request command plan | On resume: review LCHECK1 correction/regression tests; preserve Words `7c93334a...` unless concrete downstream defect | awaiting-resume | Tool design otherwise sound within trusted-LCR1 model; 45 Python tests pass; LCHECK1 Lean fixtures blocked upstream by LARCH1 Quotient, not Words | [LWORD1/01](2026-10-10-lean01-LWORD1-01-work.md); [review/02](2026-10-10-lean01-LWORD1-02-rev.md) |
| <!-- status:LARCH1 --> LARCH1 | Lead; profiles/quotient/endpoint author; hosted compiler | Profiles r2, Quotient r1, Endpoint r2 bootstrapped on `lean01/larch1`; Words pin `7c93334ad2c8ab926b6e430e961df32cfd9ed12e` | Consume exact hosted bootstrap feedback; repair owned Lean proof diagnostics within three checks; integrate only on LCYCLE1 reviewed interface | working | Preserve 31-name audit and prior static reviews; hosted compilation is not axiom/replay/adoption | [LARCH1/02](2026-10-10-lean01-LARCH1-02-work.md); [prior/01](2026-10-10-lean01-LARCH1-01-work.md) |
| <!-- status:LCHECK1 --> LCHECK1 | Semantic/trust validator; acceptance-tool author | CC/Incoming/Profiles/R2 reviewed; tested tool and both fixtures delivered; Words API correction requested | On resume: corrected Words, bounded host evidence, raw-cycle/parameter deltas and independent tool review | awaiting-resume | Prepared Mac worktree unavailable here; all published scoped candidates reviewed; no Lean success or adoption claimed | [LCHECK1/01](2026-10-10-lean01-LCHECK1-01-work.md); [R2/06](2026-10-10-lean01-LCHECK1-06-rev.md); [API/05](2026-10-10-lean01-LCHECK1-05-rev.md); [files](2026-10-10-lean01-LCHECK1-01-files/) |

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
