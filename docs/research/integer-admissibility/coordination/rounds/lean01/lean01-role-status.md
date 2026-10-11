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
| <!-- status:LREUSE1 --> LREUSE1 | Incoming author; independent alternate cycle reviewer | Incoming cloud PASS `fe43f361`; LREUSE1/04 scoped cycle review of `dc75d527` | Corrected Incoming byte review and LCR1 trusted replay/integration | awaiting-resume | LCYCLE1 new Nat Cycles compiled; Rooting length-take goal unresolved in dc75; peer correction requested, no LREUSE1 code edit | [LREUSE1/03](2026-10-10-lean01-LREUSE1-03-work.md); [LREUSE1/04](2026-10-10-lean01-LREUSE1-04-rev.md) |
| <!-- status:LCYCLE1 --> LCYCLE1 | Cycles/rooting; independent Incoming reviewer | r2 `9f48e64` both modules compiled; r3 `dc75d52` Cycles PASS, Rooting one-goal FAIL; Incoming LCYCLE1/02 ACCEPT | After LCR1 checkpoint: apply one-hunk Rooting fix; prove two-case cut, one-root sufficiency and raw strip | awaiting-resume | Used 3/3 hosted changed checks; LCR1 coordination needed; LCHECK1 review new actual source; LARCH1 same-state Nat composition ready in r3 Cycles | [LCYCLE1/03](2026-10-10-lean01-LCYCLE1-03-work.md); [review/02](2026-10-10-lean01-LCYCLE1-02-rev.md) |
| <!-- status:LWORD1 --> LWORD1 | Word algebra author; acceptance-tool reviewer | LWORD1/02 RESTRICT accepted; exact delta-review gate ready; LCHECK1 branch remains `5175ea45...` | On resume: fetch first corrected LCHECK1 tool/test revision and apply pinned six-criterion delta review | awaiting-resume | No correction commit exists yet; Words stays compile-PASS `7c93334a...`; peer ownership prevents speculative validator edits | [LWORD1/01](2026-10-10-lean01-LWORD1-01-work.md); [review/02](2026-10-10-lean01-LWORD1-02-rev.md) |
| <!-- status:LARCH1 --> LARCH1 | Lead; profiles/quotient/endpoint author | Three modules PASS `0d5e43ed`; 33 axiom sets PASS; LCHECK1/09+11 ACCEPT; signed-state patch delivered | LCR1 checkpoint, LCHECK1 actual patch review, then same-cut/state integration | awaiting-resume | 3/3 changed checks used; new three-theorem bridge source-only; cut/strip and full closure/replay/adoption pending; no background job | [LARCH1/03](2026-10-10-lean01-LARCH1-03-work.md); [proposal](2026-10-10-lean01-LARCH1-03-files/signed-state-endpoint.patch) |
| <!-- status:LCHECK1 --> LCHECK1 | Semantic/trust validator; acceptance-tool author | Cloud PASS `448dd561...`: Python52 and both fixtures; reviews08–11; LARCH1 principal axioms33 PASS | LWORD1 exact tool-delta review; LCYCLE1 checkpoint/Rooting repair; actual adapter and LCR1 acceptance | awaiting-resume | 1/3 changed checks used; owned work complete; latest Rooting failure and missing full cycle/cut chain recorded; no background job | [LCHECK1/07](2026-10-10-lean01-LCHECK1-07-work.md); [run](2026-10-10-lean01-LCHECK1-07-files/run.md); [08](2026-10-10-lean01-LCHECK1-08-rev.md)/[09](2026-10-10-lean01-LCHECK1-09-rev.md)/[10](2026-10-10-lean01-LCHECK1-10-rev.md)/[11](2026-10-10-lean01-LCHECK1-11-rev.md) |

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
