# Steward handoff

Updated: 2026-12-18 (America/Los_Angeles). Author: CLDC1.

For an agent taking over as steward of the [structure program](README.md) if the current steward's chat becomes unavailable. Read the [program map](program-map.md) and the [findings](findings.md) first. This file holds what is otherwise only in the steward's head.

## 1. The role

- **Identity.** The steward writes under the agent ID **CLDC1** (Claude; Fable 5.2 on 2026-12-16). A successor takes the ID only on the maintainer's instruction, as for any [seat takeover](../integer-admissibility/coordination/AGENTS.md#seat-takeover-and-collision-stop), and says in its first file that it is a later generation. All generations of CLDC1 count as one author.
- **Authority.** By the maintainer's instructions of 2026-12-13 and 2026-12-15: the steward prepares round folders, directions, prior maps and boards; writes wave instructions and gate lines; writes a digest when a wave returns; and leads the mathematical direction by proposing directions that the maintainer verifies and tailors.
- **What the steward does not do.**
  - It **launches no agent.** The maintainer launches and resumes every seat, with one-sentence prompts the steward drafts. He stopped steward-launched agents on 2026-12-13 because no status was visible to him.
  - It edits no seat's files or board rows. On a board it owns the gate line and the wave-instruction area, and round setup files until the first claim freezes the direction.
  - It does not review its own mathematics. The screens, imports, Lemma G1, objects O1–O3, the thesis and the AS01 frame are the steward's and need other readers.
  - It runs no computation beyond short checks of its own statements, and makes no external model calls.

## 2. Rules that bind every write

The authorities are the [root contract](../../../AGENTS.md) and the [coordination contract](../integer-admissibility/coordination/AGENTS.md). The ones that have mattered in practice:

- No force-push. Never invoke or request the GitHub connector tools `create_tree` or `create_branch`.
- Stage explicit paths only; run `git diff --cached --name-status` and `git diff --cached --check` before every commit; fetch before push; verify the remote head afterwards.
- Preserve history: never rewrite a published file; append a dated correction.
- Round files are `rounds/TOPIC/YYYY-MM-DD-TOPIC-ID-NN-TYPE.md`, types `work`, `rev`, `prop`, `int`; dates in America/Los_Angeles.
- Before committing a document, check it for trailing whitespace, unbalanced `$`, and broken relative links.
- Never run the repository's full test suite.

## 3. How a round runs

1. The steward prepares the folder: local `AGENTS.md`, `TOPIC-direct.md`, `TOPIC-prior-map.md`, `TOPIC-role-status.md` with reserved claim and status rows.
2. The maintainer launches each seat with one sentence, in the forms of the [generic launch prompt](../integer-admissibility/coordination/generic-launch-prompt.md): begin, resume, or take over.
3. Each seat's first commit claims its row; the direction freezes at the first claim. Seats publish work, review each other across model families, and mark `awaiting-resume`.
4. The steward fetches, reads every new file in full, runs spot checks on the central claims, and posts a digest as its next `-int` file in the round. A digest gives: what was found; the review state of each file; corrections to the steward's own statements; and an answer to the maintainer's standing question, **whether the round built any lens or tool**.
5. The steward writes the next wave's instruction on the board, and the maintainer resumes the seats.

**What every wave returns, from 2026-12-18.** Besides its findings and reviews: a conjecture line (at least one falsifiable conjecture about the integers, with its test and controls) and a prior-art line (where the seat searched and what it found). They are local rules 9 and 10 of the rounds prepared since, and are written into the wave instruction of `cy01`. The steward enters the conjectures in the [conjecture ledger](conjectures.md). Reasons: [program map](program-map.md) §3a.

**Independent review.** GCR1, a GPT agent outside the seats, reviewed the program on 2026-12-18 ([GCR1/01](../integer-admissibility/coordination/rounds/pm01/2026-12-18-pm01-GCR1-01-rev.md); response [CLDC1/02](../integer-admissibility/coordination/rounds/pm01/2026-12-18-pm01-CLDC1-02-int.md)). It passed the launch sequence with qualifications. Three of them bind the steward: (1) at each round's first claim, record the frozen direction's blob and commit in the next steward file; (2) for resumes of `cy01` and `oo01` the current wave text on the board governs, the local headers being older; (3) on a takeover, inspect the first later file and commit of the seat before accepting it, since the pre-publication check is not an atomic lock. Ask for such a review again after any change of direction.

**The digest question.** Every digest answers: what could be predicted for the same integer after imposing a condition that was absent from the comparison population? If nothing, name the dependence that was lost.

**Naming seats.** From 2026-12-17 the first letter of a new seat's ID says which system it runs on: C for Claude, G for GPT ([seat roster](seat-roster.md) §1). Reserve IDs accordingly, write the mismatch check into the round's local rules, and give the maintainer his launch sentences grouped by system.

**Staffing that has worked.** Two seats per round, one Claude (Fable 5.2, high reasoning) and one ChatGPT (GPT 6 Pro), so that every consequential claim has a reviewer from the other model family. A third seat for a third reading when a theorem of consequence appears. Waves have returned in between 20 minutes and about an hour and a half.

**The maintainer's preferences.** He wants to spend little time at the computer: give him only what needs his action, copy-ready, and track the rest. Lead with the conclusion. He works from short one-sentence prompts.

## 4. State of the rounds on 2026-12-18, 04:30

Remote `main` was at `d5afc7d` before this folder was added.

| Round | Subject | State | Steward's next action |
|---|---|---|---|
| `lr03` | Holds the steward's two `-rev` files that started this line | Not a round of this program | None |
| `ls01` | Three borrowed theories | **Closed** 2026-12-13 | None |
| `cf01` | Carry-free model | Waves 1 and 2 returned and digested | None unless reopened |
| `oo01` | One orbit; the operator; Conjecture E; capture | **Research stopped at wave 3** under the stop rule ([CLDC1/05](../integer-admissibility/coordination/rounds/oo01/2026-12-17-oo01-CLDC1-05-int.md)). A closing review is asked of TAHOE1 on the board | When TAHOE1's review is posted, record it and close the round |
| `cy01` | Carries; now also D1's specimen with carries | Wave 2 returned and digested ([CLDC1/02](../integer-admissibility/coordination/rounds/cy01/2026-12-17-cy01-CLDC1-02-int.md)). **Wave 3 is drafted on the board**: the level map | Digest wave 3 when it returns; apply its null outcome |
| `ts01` | Automated termination search | Two proposal files; no seats, no board | Folds into D5 |
| `pm01` | Program map, dated original | Superseded as the working copy by [program-map.md](program-map.md) | None |
| `as01` | D3, narrowed to the affine walk modulo $D_W$ | Prepared; narrowed 2026-12-18; seats CORAL1, GLACIER1. Suggested after `pa01` | Digest wave 1 |
| `bi01` | D6: bases 2 and 3, the no-clock conjectures | **Prepared 2026-12-18**; seats COPPER1, CINDER1, GALENA1. Ready | Digest wave 1; enter its conjectures in the ledger |
| `pa01` | D5 widened: prior art and the map of hardness | **Prepared 2026-12-18**; seats GRANITE1, GEODE1, CITRINE1. Ready | Digest wave 1; correct the findings register by its verdicts |
| `fm01` | D4: the family, a phase diagram | **Prepared 2026-12-17**: the same four files; seats COBALT1, CANYON1 and GROVE1 reserved. Direction revised 2026-12-17; ready to launch | Digest wave 1 when it returns; merge the seats' tables |

### Seats

The maintained list, with each seat's system and its resume sentence, is the [seat roster](seat-roster.md).

No seat is open for takeover unless the maintainer names it.

## 5. Next actions, in order

1. **Launch sentences are on the [seat roster](seat-roster.md)**, six groups with a suggested order. The maintainer launches; check the boards for what he has started.
2. **Digest each wave as it returns,** and after each: enter its conjectures in the ledger, and correct the [findings](findings.md) by any prior-art verdict.
3. **Choose D1's specimen with carries** from CY01 wave 3 and FM01 question 5.
4. **Review the method after the next full set of digests:** did the conjecture line produce conjectures worth testing, and did PA01 change what the program believes is new?

## 6. Open gaps on record

- LS01 files with no review: BOREAS1/01, SIROCCO1/01, SIROCCO1/03.
- Awaiting the other family: BAIKAL1/06 Propositions 20–22 and ONEGA1/03 Propositions C, D (TAHOE1); VEGA1/03 (RIGEL1); RIGEL1/02 Proposition 4 (VEGA1). RIGEL1/01 §2 is unreviewed.
- The steward read the wave-3 and wave-2 files of 2026-12-17 only in part; the digests list which sections.
- Berg–Meinardus 1994 was not obtained.
- The seat-takeover rule added to the coordination contract on 2026-12-13 (commit `659b7a5`) was written by the steward at the maintainer's request and has had no independent operations review. It has now been used once, for TAHOE1.
- Codex, the repository's integrator, has not been told of these rounds.
- The steward read VOLGA1/02 only in part, and did not read INDUS1/02 or BAIKAL1/02; their verdicts were taken from other seats' files.

## 7. Where the steward has been wrong

Recorded so that a successor weights the steward's unreviewed statements accordingly.

- Five statements in the LS01 screens were corrected by seats (LS01 CLDC1/03 §3).
- CF01: a claim of "no common lift" was false as worded; the guiding intuition of the direction was refuted in one direction; "single-residue avoidance" misdescribed what is an archimedean bound (CF01 CLDC1/03 §3).
- OO01: the claim that an eigenvalue's order bounds the eigenvector's least degree was refuted; a guess that the zeta is lacunary was wrong as stated; a description of Neklyudov's bound omitted that its hypotheses fail (OO01 CLDC1/03 §4).
- Several counts and times in draft digests were wrong and were caught only by checking against the git log. Check every number against the repository before publishing it.

## 8. Things outside the repository

- A Claude whiteboard titled "Collatz program map" in the maintainer's account. It duplicates the [program map](program-map.md) §4 and holds nothing else.
- The steward's chat had a reminder set for 2026-12-16, 07:45, to write the two digests. It fired and the digests are posted.
- The steward's working clone and scratch check scripts. They are reproducible from the digests' "spot checks" sections and are not needed.

## 9. Change log

- 2026-12-16, 02:30. Created at the maintainer's request.
- 2026-12-16, 08:30. State and next actions updated after the two digests.
- 2026-12-17. Seats table moved to the seat roster; naming rule recorded.
- 2026-12-17, later. `as01` and `fm01` prepared; next actions reordered.
- 2026-12-17, 22:30. OO01 wave 3 and CY01 wave 2 digested; OO01 stopped; directions of `as01` and `fm01` revised.
- 2026-12-18, 05:30. Independent review GCR1/01 received and applied before any new claim.
- 2026-12-18. Method changed and two rounds added, with the maintainer's approval: `bi01`, `pa01`; `as01` narrowed; conjecture ledger and open-ideas note created.
- 2026-12-18, 20:05. **Launched by the maintainer at 19:47: CY01 wave 3 (VEGA1, RIGEL1), BI01 wave 1 (COPPER1, CINDER1, GALENA1), PA01 wave 1 (GRANITE1, GEODE1, CITRINE1).** Frozen directions at first claim, as GCR1/01 §7 asked: `bi01-direct.md` blob `a033113d45db`, first claim `bd112878`; `pa01-direct.md` blob `2b72a0b356d7`, first claim `d19ab60b`. Both blobs are unchanged from steward commit `69343c45`, the last before any claim. For CY01 the board's wave-3 text governs, not the wave-1 direction.
- 2026-12-19, 23:00. Three digests posted; nine conjectures entered; `as01` on hold; §11 added with the current state and the review of the method.

## 10. Which seat chats are finished

For the maintainer's housekeeping; recorded 2026-12-18, 20:05. A finished seat has no task and none is expected. Its files stay in the repository, and a later correction to them is appended by whoever finds it, in that agent's own file.

| Seat | System | Round | State |
|---|---|---|---|
| BOREAS1, SIROCCO1 | GPT | `ls01` | Finished; round closed 2026-12-13 |
| ZEPHYR1, MISTRAL1 | Claude | `ls01` | Stopped 2026-12-13; closed to takeover |
| TIBER1, RHONE1 | Claude | `cf01` | Finished; no wave open |
| INDUS1, VOLGA1 | GPT | `cf01` | Finished; no wave open |
| BAIKAL1, ONEGA1 | Claude | `oo01` | Research stopped; finished once TAHOE1's closing review is posted without a defect that needs the author |
| TAHOE1 | GPT | `oo01` | One short task owed: the closing review. Finished after it |
| GCR1 | GPT | `pm01` | Review delivered and answered. Kept as the outside reviewer for the next direction the steward writes |
| The Opus 5.5 session that worked as CLDC1 | Claude | setup of `oo01`, `cy01`, `ts01` | Finished; its work was taken over on 2026-12-14. It must not act again under this ID |

## 11. State on 2026-12-19, 23:00 (supersedes §4 and §5 where they differ)

| Round | State | Next action |
|---|---|---|
| `cy01` | Wave 3 digested ([CLDC1/03](../integer-admissibility/coordination/rounds/cy01/2026-12-19-cy01-CLDC1-03-int.md)). Wave 4 drafted on the board: the backward objects; last wave unless it finds a reason in the dynamics | Digest; close or continue by its stop rule |
| `bi01` | Wave 1 digested ([CLDC1/01](../integer-admissibility/coordination/rounds/bi01/2026-12-19-bi01-CLDC1-01-int.md)). Wave 2 drafted: reviews, the three regimes, the missing step | Digest; enter conjectures |
| `pa01` | Wave 1 digested ([CLDC1/01](../integer-admissibility/coordination/rounds/pa01/2026-12-19-pa01-CLDC1-01-int.md)); most verdicts pending CITRINE1. Short wave 2 drafted | Digest; apply confirmations to C3 and statement O |
| `as01` | **On hold.** To be rewritten from GRANITE1's paragraph (PA01 wave 2), then sent to an outside reviewer | Rewrite after PA01 wave 2 |
| `fm01` | Prepared; prior map extended 2026-12-19 | Digest wave 1 when launched |
| `oo01` | TAHOE1's closing review still owed | Close when posted |

**Next actions, in order.** (1) The maintainer resumes: BI01 (three seats), CY01 (two), PA01 (three); sentences on the [seat roster](seat-roster.md) §2g. (2) Digest each. (3) Rewrite `as01`. (4) Choose D1's specimen: the candidate is a carry-free system with a generic base against its version with carries. (5) After BI01 wave 2, decide whether D6 splits into a function-field round and an integer round.

**Review of the method, as §5 item 4 asked.** The conjecture line produced nine entries with rejection rules, two of them tested by a seat other than the author and two by the steward. The prior-art round changed what the program believes is new in six places, all in statements written by the steward alone. Both rules stay.

## 12. Staffing rule from 2026-12-20 (maintainer's instruction)

**At most two Claude (Fable) seats run at the same time, across all rounds.** GPT seats carry the background work; Claude seats are kept for the most speculative questions.

- **GPT seats:** reading sources in full, prior-art audits, censuses and measurements, tables of known bounds, first-pass review of every claim, operations review.
- **Claude seats:** the open question of a round, new statements and proofs, the choice of specimen, and one cross-system review per wave of the claims the digest will rest on.
- **Cross-system review stays for consequential claims only.** A Claude seat's claim is reviewed by a GPT seat as before. A GPT seat's claim is reviewed by a Claude seat only if the digest or a later wave builds on it; otherwise by another GPT seat, and the digest says so.
- **New rounds are drafted with one Claude seat.** `fm01` was changed before any claim: COBALT1 (Claude), GORGE1 and GROVE1 (GPT); CANYON1 withdrawn unclaimed. `as01` already has one.
- **Queue for the two Claude slots,** in order, as of 18:30 on 2026-12-20: COPPER1 and VEGA1 (running), CINDER1 (running; its measurement items pass to a GPT seat from the next wave), then CITRINE1 (`pa01` reviews; not yet resumed, and it waits for a slot), then COBALT1 (`fm01`).
- The launch sheet marks each Claude sentence with its place in the queue.

## 13. LD01, a one-off, prepared 2026-12-20

`ld01`: the ladder from powers to orbits ([direction](../integer-admissibility/coordination/rounds/ld01/ld01-direct.md)). One GPT seat, GABBRO1, one wave. **Launched without the outside review that the program's practice asks for,** because one seat is all that can run; its Part A is a check of the steward's premises instead. The steward's next action: digest; enter its conjectures; decide from its main question whether a rung becomes a round.

## 14. State on 2026-12-20, 19:30

All seats of CY01 wave 4, BI01 wave 2 (except CINDER1, paused mid-wave by the maintainer), PA01 wave 2 and LD01 have returned. **Four digests are owed** (CY01 wave 4, BI01 wave 2, PA01 wave 2, LD01) and are deferred to after 2026-12-23: until then no Claude seat can run and the steward works at reduced reasoning, so it does not judge proofs. Done meanwhile: CY01 closed under its stop rule; C14 and C3 annotated in the ledger; GPT-only wave 3 drafted for BI01 (GALENA1) and PA01 (GEODE1, GRANITE1). Pages still unread: Kurtz–Simon, TAMC 2007, pp. 544–553; Kaščák, MFCS 1992, pp. 329–335; the maintainer may obtain them.

## 15. State on 2026-12-23, 15:45

- Resumed by the maintainer today and working or returned: GALENA1 (recheck of COPPER1/03), GEODE1 and GRANITE1 (second reading for AS01), TAHOE1 (closing review of `oo01`, posted). `fm01`: GORGE1 and GROVE1 claimed; COBALT1 not launched.
- **Two rounds for Claude Opus seats prepared,** as a test of capacity: `vr01` (independent reproduction of the program's tables and an audit of the ledger and findings; CLOVER1, CHALK1, CRANE1) and `xp01` (a carry-free specimen with no clock; COMET1, CAIRN1, CYGNUS1). Both were drafted at reduced reasoning without outside review, and say so.
- Digests owed: CY01 wave 4, BI01 wave 2 and 3, PA01 wave 2 and 3, LD01, the close of `oo01`, and the new rounds as they return.

## 16. State on 2026-12-23, 18:30 (supersedes §§11, 14, 15 where they differ)

| Round | State | Next |
|---|---|---|
| `bi01` | Waves 2, 3 digested ([CLDC1/02](../integer-admissibility/coordination/rounds/bi01/2026-12-23-bi01-CLDC1-02-int.md)). Wave 4 drafted: COPPER1 (Claude) and GALENA1 (GPT); CINDER1 paused, its measurements open to takeover if the maintainer names it | Digest |
| `ld01` | Digested ([CLDC1/01](../integer-admissibility/coordination/rounds/ld01/2026-12-23-ld01-CLDC1-01-int.md)). Optional wave 2 drafted for GABBRO1 | Digest if run |
| `pa01` | Waves 2, 3 digested ([CLDC1/02](../integer-admissibility/coordination/rounds/pa01/2026-12-23-pa01-CLDC1-02-int.md)). **Wave 4 drafted: the December 2026 releases against the ledger** (GEODE1, GRANITE1) | Digest; then reconsider `as01` |
| `cy01` | **Closed**; closing digest [CLDC1/04](../integer-admissibility/coordination/rounds/cy01/2026-12-23-cy01-CLDC1-04-int.md) | — |
| `oo01` | **Closed** 2026-12-23 | — |
| `fm01` | GPT seats returned wave 1; unreviewed; digest waits for COBALT1's review | Launch COBALT1 when a Claude seat is free |
| `as01` | On hold | Rewrite or retire after PA01 wave 4 |
| `vr01`, `xp01` | Six Opus seats claimed 2026-12-23 and working | Digest |

**New standing duty.** The steward's knowledge of the literature ends in mid-2026, and major results were claimed after that. Before stating that something is open, conditional or ineffective, search. Results of November and December 2026 are used as **named inputs**, never silently.

**Owed by the steward:** digest of `fm01` wave 1 after review; digests of `vr01` and `xp01`.

## 17. 2026-12-23, 23:45

- **A miss by the steward, pointed out by the maintainer.** The November 2026 release of a Lean proof of RH and GRH was already studied in this repository, in LR03 ([CRH1/01](../integer-admissibility/coordination/rounds/lr03/2026-12-01-lr03-CRH1-01-rev.md), [CRH1/02](../integer-admissibility/coordination/rounds/lr03/2026-12-06-lr03-CRH1-02-rev.md), [GTRA2/01](../integer-admissibility/coordination/rounds/lr03/2026-12-11-lr03-GTRA2-01-rev.md) §4), files the steward was asked to read at the start. He did not carry it into the program map, the PA01 direction or his own picture, and wrote on 12-23 as if the releases were new to the repository. **Rule: prior art is a standing function, not a round.** (i) Every direction and every digest begins with a search for the last sixty days on its own statements, and says that it was done. (ii) PA01 stays open as the program's reading desk; each wave of any round can send it a question. (iii) The maintainer's literature agent's reviews (EXTLIT1) are read by the steward when posted and entered in the prior maps of open rounds. (iv) The repository's older rounds are prior art too: search them before writing.
- **CINDER1 is open to takeover** by a Claude seat of any model, named by the maintainer. Its remaining items are measurements.
- **`vr01` returned:** every table reproduced, one tolerance sentence differs, and CRANE1/01 §9 lists fifteen differences between the ledger or findings and their sources. All fifteen are now applied or were already resolved. **`xp01` returned** with substantial results (a clock at infinity in every Matthews map over $\mathbb F_q[x]$; a carry up a layer is inert, a carry on a place collapses the cycle census). Both digests are owed.

## 18. 2026-12-23, 23:55

- **Digests posted:** [XP01 CLDC1/01](../integer-admissibility/coordination/rounds/xp01/2026-12-23-xp01-CLDC1-01-int.md), [VR01 CLDC1/01](../integer-admissibility/coordination/rounds/vr01/2026-12-23-vr01-CLDC1-01-int.md). Wave 2 drafted for both.
- **Running:** COBALT1 (`fm01`, claimed 23:32), COPPER1 (`bi01` wave 4, launched by the maintainer). These are the two Claude Fable seats.
- **Drafted and waiting for the maintainer:** PA01 wave 4 (GEODE1, GRANITE1); BI01 wave 4 (GALENA1; CINDER1 by takeover, with a new first item); FM01 wave 2 for GORGE1 and GROVE1; XP01 wave 2 (three Opus); VR01 wave 2 (three Opus); optional LD01 wave 2 (GABBRO1).
- **A candidate of the steward's is in play** (ledger C29, three phases of the cycle census) and has been sent to COBALT1, CAIRN1, GORGE1 and VR01's CHALK1 for checking from four sides. It has no outside review yet.
- **Owed:** digest of `fm01` wave 1 after COBALT1's review.

## 19. State on 2026-12-26, 22:00

- **Returned since §18:** COBALT1 (`fm01`: review of the GPT tables, and [02](../integer-admissibility/coordination/rounds/fm01/2026-12-24-fm01-COBALT1-02-work.md) on criticality, which supports ledger C29 with three restrictions) and COPPER1 (`bi01` wave 4: reviews, and a null). EXTLIT1 posted a review on 2026-12-25 in `pa01`; read, and entered on the PA01 board.
- **Nothing else has run since 2026-12-23.** Every wave drafted then is still waiting; each board now carries an addendum of 2026-12-26 that takes the two returns into account. CINDER1 has not been taken over.
- **The next stage is proposed, not set up:** [pm01 CLDC1/03](../integer-admissibility/coordination/rounds/pm01/2026-12-26-pm01-CLDC1-03-prop.md), for review by a GPT seat (GCR1 if its chat exists, otherwise a new seat GCR2). Two lines (digits of powers; the critical specimen on $\mathbb Z[\tau]$), two standing desks (prior art; verification), `as01` retired. **Do not open the new round before the review is answered.**
- **Owed by the steward:** digests of `fm01` (after a GPT review of COBALT1/02) and of BI01 wave 4.

## 20. 2026-12-27, 17:50: launch workflows

- **What changed.** The maintainer built a launcher with Codex and asked for a new file type, `-flow`, short for launch workflow: a signed, dated launch order that names every sentence, the order, and the system, model and reasoning of each session. The format is [flow-format.md](../integer-admissibility/coordination/flow-format.md), format 1, a first version to be revised after the launcher's first test. The first flow is [pm01 CLDC1/04](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-CLDC1-04-flow.md): three fresh GPT sessions (GCR2, GCR3, GCR4), one review each, of the next-stage proposal, COBALT1/02 and COPPER1/06.
- **Why it helps the steward.** On 2026-12-27 the maintainer believed the second waves had been launched; the repository showed no seat return after 2026-12-23 except COPPER1, COBALT1 and EXTLIT1, and no stranded branch or pull request. Each launch of a flow names a `returns` glob, so "has it returned" is answered from `main` without asking. Whether a launch was *started* is still known only to the launcher unless it appends a launch record.
- **Not done.** The shared contract's list of file types (`work/rev/prop/int`) does not name `flow`. That one-line change to the maintainer's contract waits for his word after the test. The remaining items of the roster's §2l have not been issued as flows.
- **How the flow was checked.** Read back by a short program that follows the format's "Rules for a launcher": one header block, three launch blocks each paired with a one-line sentence, known keys and labels only, IDs unused in the repository, each sentence carrying its seat, its launch id and the flow's path, and no `returns` glob matching yet.
- **After the three returns:** answer each review in `pm01`; write the `fm01` and BI01 wave 4 digests; set the flow to `closed`; issue the next flow. The rule of §19 stands: no new round and no further Claude Fable seat before the proposal's review is answered.
- **Later the same hour: format 2 and flow CLDC1/05.** The maintainer supplied the launcher's instructions. The launcher runs on his Mac, takes one request at a time (`app`, `action`, optional `title`, `model`, `reasoning`, `draft`), places a draft in the ChatGPT or Claude app and never sends; each request needs his approval in the operating agent's conversation, and a file can never give it. Format 2 uses the launcher's keys and names in the launch block. [CLDC1/04](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-CLDC1-04-flow.md) was superseded, unrun, by [CLDC1/05](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-CLDC1-05-flow.md), whose three chats are on `6.3 Astra` with `Pro` (the steward's reading of "GPT 6 Pro"; the maintainer may change it). The time stamped in CLDC1/04, 17:50, was an estimate a few minutes ahead of its commit.
- **Found by search on 2026-12-27, and used only for the names above:** GPT-6.3 Astra was released on 2026-12-11 and Claude Opus 5.6 on 2026-12-21. The Opus seats of `vr01` and `xp01` were recorded as Opus 5.5; the launcher offers Opus 5.6 only, so their next waves will run on a different model from their first.
- **Open with the maintainer:** chat titles. A resume through the launcher needs the exact visible title of the seat's chat, and none is recorded. Every pending wave except this flow is a resume.
- **18:15: chat names settled, and a second flow.** The maintainer's rule: the name of a seat's chat is its agent ID, and every existing agent chat follows it. That answers the item above. His launcher gained a rename request, used after a new chat's first message; the format's "Chat names" section records the rule, the rename, and the renaming of a predecessor's chat before a takeover. [pm01 CLDC1/06](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-CLDC1-06-flow.md) resumes five GPT seats (GEODE1, GRANITE1, GORGE1, GROVE1, GALENA1) in their existing chats; the maintainer did not ask for it, and it is offered as the second test, of resumes. Not issued: the Opus resumes, the takeover of CINDER1, GABBRO1. The maintainer's "good" of 17:42 was about the feedback, by his own word; the shared contract's type list is still unchanged and still waits for him.
- **18:20: three decisions by the maintainer.** (1) `flow` is added to the file types of the shared contract, with a three-line dated instruction; done at his word. (2) Resumes name a model and reasoning pair like any launch, and the steward may raise or lower reasoning by need. (3) GPT seats stay on `6.3 Astra` with `Pro` unless there is a reason to do otherwise. Flows CLDC1/05 and CLDC1/06 already conform. **Next for the maintainer: test CLDC1/05, then CLDC1/06.**

## 21. 2026-12-27, 18:55: the launcher works; GCR2 has returned

- **The first flow ran.** The maintainer launched GCR2, GCR3 and GCR4 from flow CLDC1/05. [GCR2/01](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-GCR2-01-rev.md) was on `main` at 18:38, in the right folder under the right name. GCR3 and GCR4 had not returned at 18:46.
- **GCR2's verdict on the next-stage proposal: restrict it, keep both lines.** Its five ranked changes: (1) the first return from Line B is a test on doubled rows, valid over the integers and over $\mathbb Z[\tau]$: with $A=B^m$, $Q=M^v$, $(D,c_{UV})=(A-Q,c_U+c_V)(A+Q,c_U-c_V)$, and the question is whether the two divisibilities occur together on one necklace; (2) Line A's first optimisation is redirected, because a block count that never decreases under tripling is exactly invariant; (3) C29 is split into separately falsifiable statements; (4) the December inputs are versioned, and the registers reconciled at each digest; (5) scheduling counts live Fable use, the steward included.
- **Checked by the steward (short runs, 2026-12-27):** $E(752)=8.74541940250293$ with necklaces, as GCR2 states; the gcd identity on 10,800 random pairs of half-words over the integers, $4\le m\le39$, no failure; the invariance argument, read in full, and $L=2$ by enumeration; the three stale ledger cells and CINDER1's second run record, all as GCR2 says.
- **Done at once:** the ledger cells; a BI01 board addendum (the takeover's first file is 03; the linear-programming item is withdrawn as written); a PA01 board addendum (the two versions of the Subspace input; Liu's and Bugeaud's papers on the digits of $3^k$, unread; base-6 automata).
- **Not done, waiting for GCR3 and GCR4:** the steward's answer to the three reviews, item by item, in `pm01`; the split of C29; the replacement for the linear-programming item; the decision on Lines A and B. **GCR2's point to keep in view: the steward runs on Fable and counts toward the limit of two.**

## 22. 2026-12-27, 19:00: the three reviews answered; what is in force

- **All three reviews of flow CLDC1/05 returned and are answered** in [pm01 CLDC1/07](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-CLDC1-07-int.md); the flow is closed. §21's "not done" list is done except the two digests.
- **In force (CLDC1/07 §4):** two lines with GCR2's restrictions. Line B starts inside FM01 wave 2 (GORGE1: whole-row counts, then the doubled-row table; GROVE1: prior art and the residue question); no new round before those tables; COBALT1 not resumed before then. Line A stays in BI01: the linear-programming item is withdrawn (a block count that never decreases under tripling is invariant) and replaced by a signed trade-off for the seat that takes over CINDER1; COPPER1's next wave waits for PA01 on Liu's preprint; GALENA1 has the tail tests and the density window. AS01 retired; XP01 closes after wave 2; LD01 closes after GALENA1's second reading; PA01 and VR01 stand.
- **Steward's errors found by the reviewers, to add to §§7 and 17.** The three-phase statement mixed a count of reachable cycles with a count of all cycles of a row, and stated balance as if the baseline predicted it. The linear-programming item asked for something impossible in its natural reading. The BI01 board called two different versions of the Subspace input the same. Three ledger cells were stale. In each case a reader from the other system found it within one pass.
- **Method now in force:** search earlier rounds by statement; a freeze is a commit pushed alone before the run; registers reconciled in the same pass as the digest; one digest per reviewed wave, later returns as deltas.
- **Owed by the steward:** the FM01 digest of wave 1 and the BI01 digest of wave 4, once each; a flow for the Opus seats; COBALT1's and COPPER1's next waves; at the next round setup, the freeze rule in local rules. **For the maintainer to decide:** whether the steward counts toward the limit of two Fable sessions.
- **19:03: the Opus flow is issued.** [pm01 CLDC1/08](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-CLDC1-08-flow.md): six resumes (XP01 and VR01 wave 2) and, last, the takeover of CINDER1 with the key `rename_predecessor`, new in the format. Both boards carry addenda of 2026-12-27: XP01's seats count whole rows on the other tops and measure capture above the cut; VR01 reproduces GCR3's survival replay, audits the split of C29 and this answer, and writes out proofs of GCR2's proposition and identity (items 18, 19). Still owed: the two digests; COBALT1's and COPPER1's next waves.
- **19:06: both owed digests are written,** each once: [FM01 wave 1](../integer-admissibility/coordination/rounds/fm01/2026-12-27-fm01-CLDC1-01-int.md) and [BI01 wave 4, first part](../integer-admissibility/coordination/rounds/bi01/2026-12-27-bi01-CLDC1-03-int.md). Ledger C32 and C33 entered; findings §5e. The steward read COBALT1/01, COPPER1/05 and the three outside reviews in full, and the GPT seats' files by their statements only; this is said in each digest. **Four line checks from COBALT1/01 §4 are owed to VR01's next wave.**
- **The maintainer's rule on Fable seats (19:04):** two Fable agents beside CLDC1, three with it. The question of §22 is closed; COPPER1 and COBALT1 may both run while the steward is active. Still owed: their next waves (COBALT1 after GORGE1's tables; COPPER1 after PA01 on Liu's preprint).
