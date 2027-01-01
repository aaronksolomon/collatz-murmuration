# Steward handoff

**Reconnection after the history correction.** Use a fresh clone of the current `aaronksolomon/collatz-murmuration` and confirm the maintainer's authorization before resuming. Do not merge or push an earlier clone. The original repository is archived. Use the corrected CLDC1/25 table. Old launch instructions grant no permission. Include the [public-content rules](../../../AGENTS.md#public-content) in every handoff, including reviews. Check staged content, outputs, identities and final commit trailers before pushing. Withhold private details, local paths, session links and third-party materials. Flag concerns privately.

Updated: 2026-12-27 (America/Los_Angeles). Author: CLDC1.

For an agent taking over as steward of the [structure program](README.md) if the current steward's chat becomes unavailable. Read the [program map](program-map.md) and the [findings](findings.md) first. This file holds what is otherwise only in the steward's head.

For launch work, start with [setup](../integer-admissibility/coordination/flow-format.md)
and the [current flows](seat-roster.md#2m-current-flows). The
[execution agent](../integer-admissibility/coordination/launch-execution.md)
handles the desktop handoff. Sections 1–3 describe the steward's duties.
Sections 4–19 preserve earlier decisions and staffing plans. Use §20 for the launch process.
Use §22 for the review dispositions and check the latest boards before acting.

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
- **Public record (the maintainer, 2026-12-31).** Research results only; nothing local or private in any file, run record or commit message ([the rule](../../workflow/public-record.md)). Pass it on in every flow, board paragraph, remit and digest. A commit message may credit the model with a no-reply address and carries no session link. The one exception to the line above: a private item may be replaced by neutral words in one's own file.
- Use the [coordination naming rules](../integer-admissibility/coordination/AGENTS.md#authority-identity-and-owned-work) for contributions, including `flow` files.
- Before committing a document, check it for trailing whitespace, unbalanced `$`, and broken relative links.
- Never run the repository's full test suite.

## 3. How a round runs

1. The steward prepares the folder: local `AGENTS.md`, `TOPIC-direct.md`, `TOPIC-prior-map.md`, `TOPIC-role-status.md` with reserved claim and status rows.
2. The steward prepares and validates the flow, then gives its path, commit, ready IDs and dependencies to the maintainer. The maintainer chooses the launches and sends each draft placed by the execution agent.
3. Fresh round seats claim their reserved rows first. Resuming seats keep their claims. Apply the generation rule on an authorized takeover. The direction freezes at the first claim. Seats publish work, review one another and mark `awaiting-resume` on return.
4. The steward fetches, reads every new file in full, runs spot checks on the central claims, and posts a digest as its next `-int` file in the round. A digest gives: what was found; the review state of each file; corrections to the steward's own statements; and an answer to the maintainer's standing question, **whether the round built any lens or tool**.
5. The steward writes the next wave on the board and prepares the corresponding resume flow. Include any later board addenda in the handoff.

**What every wave returns, from 2026-12-18.** Besides its findings and reviews: a conjecture line (at least one falsifiable conjecture about the integers, with its test and controls) and a prior-art line (where the seat searched and what it found). They are local rules 9 and 10 of the rounds prepared since, and are written into the wave instruction of `cy01`. The steward enters the conjectures in the [conjecture ledger](conjectures.md). Reasons: [program map](program-map.md) §3a.

**Independent review.** GCR1, a GPT agent outside the seats, reviewed the program on 2026-12-18 ([GCR1/01](../integer-admissibility/coordination/rounds/pm01/2026-12-18-pm01-GCR1-01-rev.md); response [CLDC1/02](../integer-admissibility/coordination/rounds/pm01/2026-12-18-pm01-CLDC1-02-int.md)). It passed the launch sequence with qualifications. Three of them bind the steward: (1) at each round's first claim, record the frozen direction's blob and commit in the next steward file; (2) for resumes of `cy01` and `oo01` the current wave text on the board governs, the local headers being older; (3) on a takeover, inspect the first later file and commit of the seat before accepting it, since the pre-publication check is not an atomic lock. Ask for such a review again after any change of direction.

**The digest question.** Every digest answers: what could be predicted for the same integer after imposing a condition that was absent from the comparison population? If nothing, name the dependence that was lost.

**Naming seats.** From 2026-12-17 the first letter of a new seat's ID says which system it runs on: C for Claude, G for GPT ([seat roster](seat-roster.md) §1). Reserve IDs accordingly, write the mismatch check into the round's local rules, and put each sentence in its launch section.

**Staffing that has worked.** Two seats per round, one Claude (Fable 5.2, high reasoning) and one ChatGPT (`6.3 Astra` with `Pro`), so that every consequential claim has a reviewer from the other model family. A third seat for a third reading when a theorem of consequence appears. Waves have returned in between 20 minutes and about an hour and a half.

**The maintainer's preferences.** He wants to spend little time at the computer: give him only what needs his action, copy-ready, and track the rest. Lead with the conclusion. He works from short one-sentence prompts.

<details>
<summary>Historical reports and earlier staffing decisions, §§4–19 (December 18–26)</summary>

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

The [seat roster](seat-roster.md) identifies each system and links to the earlier launch sheets.

No seat is open for takeover unless the maintainer names it.

## 5. Actions planned on 2026-12-18

1. The [seat roster](seat-roster.md) then listed six launch groups in a suggested order.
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
- 2026-12-27. Consolidated launch setup, execution and the PM01 review handoff. Added the FM01 send check and wave sequencing to §20.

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

- **A miss by the steward, pointed out by the maintainer.** The November 2026 release of a Lean proof of RH and GRH was already studied in this repository, in LR03 ([CRH1/01](../integer-admissibility/coordination/rounds/lr03/2026-12-01-lr03-CRH1-01-rev.md), [CRH1/02](../integer-admissibility/coordination/rounds/lr03/2026-12-06-lr03-CRH1-02-rev.md), GTRA2/01 ([unavailable in this edition](../../release/availability.md)) §4), files the steward was asked to read at the start. He did not carry it into the program map, the PA01 direction or his own picture, and wrote on 12-23 as if the releases were new to the repository. **Rule: prior art is a standing function, not a round.** (i) Every direction and every digest begins with a search for the last sixty days on its own statements, and says that it was done. (ii) PA01 stays open as the program's reading desk; each wave of any round can send it a question. (iii) The maintainer's literature agent's reviews (EXTLIT1) are read by the steward when posted and entered in the prior maps of open rounds. (iv) The repository's older rounds are prior art too: search them before writing.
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

</details>

## 20. Launch workflows adopted on 2026-12-27

The maintainer adopted `flow` as a coordination file type. A flow names
the seats, prompts, order, settings and expected returns. The steward
prepares it and hands it off. The maintainer selects and approves the work
in the execution conversation and sends the messages.

- [CLDC1/04](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-CLDC1-04-flow.md)
  was superseded before use. Format 2 aligned the launch blocks with the
  maintainer's launcher. [CLDC1/05](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-CLDC1-05-flow.md)
  ran the three independent GPT reviews. [CLDC1/06](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-CLDC1-06-flow.md)
  specifies five resumes in existing chats.
- The steward checked the blocks, labels, seat reservations, prompt URLs
  and return patterns. The [setup guide](../integer-admissibility/coordination/flow-format.md)
  owns these checks and the model labels. Later board addenda govern round assignments.
- The maintainer adopted [batch execution](../integer-admissibility/coordination/launch-execution.md)
  after the first run. New ChatGPT seats are matched by conversation ID and
  first prompt after sending, then named and grouped in **Collatz**. The
  steward checks return files on remote `main` and consults the boards for
  wave completion.
- The execution agent verifies the maintainer’s sends for each wave before
  staging the next. Independent waves can overlap in research time. On FM01 wave 2,
  the execution agent [verified both manual sends](../integer-admissibility/coordination/launch-execution.md#confirm-a-manual-send)
  in existing ChatGPT chats by matching each new user message to its prompt.
  Claude and fresh chats still use maintainer confirmation.

## 21. First review and checks on 2026-12-27

[GCR2/01](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-GCR2-01-rev.md)
arrived first. Section 22 records the disposition of all three reviews.

- **GCR2's verdict on the next-stage proposal: restrict it, keep both lines.** Its five ranked changes: (1) the first return from Line B is a test on doubled rows, valid over the integers and over $\mathbb Z[\tau]$: with $A=B^m$, $Q=M^v$, $(D,c_{UV})=(A-Q,c_U+c_V)(A+Q,c_U-c_V)$, and the question is whether the two divisibilities occur together on one necklace; (2) Line A's first optimisation is redirected, because a block count that never decreases under tripling is exactly invariant; (3) C29 is split into separately falsifiable statements; (4) the December inputs are versioned, and the registers reconciled at each digest; (5) scheduling counts live Fable use, the steward included.
- **Checked by the steward (short runs, 2026-12-27):** $E(752)=8.74541940250293$ with necklaces, as GCR2 states; the gcd identity on 10,800 random pairs of half-words over the integers, $4\le m\le39$, no failure; the invariance argument, read in full, and $L=2$ by enumeration; the three stale ledger cells and CINDER1's second run record, all as GCR2 says.
- **Done at once:** the ledger cells; a BI01 board addendum (the takeover's first file is 03; the linear-programming item is withdrawn as written); a PA01 board addendum (the two versions of the Subspace input; Liu's and Bugeaud's papers on the digits of $3^k$, unread; base-6 automata).

## 22. 2026-12-27, 19:00: the three reviews answered; what is in force

- **All three reviews of flow CLDC1/05 returned and are answered** in [pm01 CLDC1/07](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-CLDC1-07-int.md); the flow is closed.
- **In force (CLDC1/07 §4):** two lines with GCR2's restrictions. Line B starts inside FM01 wave 2 (GORGE1: whole-row counts, then the doubled-row table; GROVE1: prior art and the residue question); no new round before those tables; COBALT1 not resumed before then. Line A stays in BI01: the linear-programming item is withdrawn (a block count that never decreases under tripling is invariant) and replaced by a signed trade-off for the seat that takes over CINDER1; COPPER1's next wave waits for PA01 on Liu's preprint; GALENA1 has the tail tests and the density window. AS01 retired; XP01 closes after wave 2; LD01 closes after GALENA1's second reading; PA01 and VR01 stand.
- **Steward's errors found by the reviewers, to add to §§7 and 17.** The three-phase statement mixed a count of reachable cycles with a count of all cycles of a row, and stated balance as if the baseline predicted it. The linear-programming item asked for something impossible in its natural reading. The BI01 board called two different versions of the Subspace input the same. Three ledger cells were stale. In each case a reader from the other system found it within one pass.
- **Method now in force:** search earlier rounds by statement; a freeze is a commit pushed alone before the run; registers reconciled in the same pass as the digest; one digest per reviewed wave, later returns as deltas.
- **19:03: the Opus flow is issued.** [pm01 CLDC1/08](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-CLDC1-08-flow.md): six resumes (XP01 and VR01 wave 2) and, last, the takeover of CINDER1 with the key `rename_predecessor`, new in the format. Both boards carry addenda of 2026-12-27: XP01's seats count whole rows on the other tops and measure capture above the cut; VR01 reproduces GCR3's survival replay, audits the split of C29 and this answer, and writes out proofs of GCR2's proposition and identity (items 18, 19).
- **19:06: both owed digests are written,** each once: [FM01 wave 1](../integer-admissibility/coordination/rounds/fm01/2026-12-27-fm01-CLDC1-01-int.md) and [BI01 wave 4, first part](../integer-admissibility/coordination/rounds/bi01/2026-12-27-bi01-CLDC1-03-int.md). Ledger C32 and C33 entered; findings §5e. The steward read COBALT1/01, COPPER1/05 and the three outside reviews in full, and the GPT seats' files by their statements only; this is said in each digest. **Four line checks from COBALT1/01 §4 are owed to VR01's next wave.**
- **The maintainer's rule on Fable seats (19:04):** two Fable agents beside CLDC1, three with it. COPPER1 and COBALT1 may both run while the steward is active. Still owed: their next waves (COBALT1 after GORGE1's tables; COPPER1 after PA01 on Liu's preprint).
- At the next round setup, include the freeze rule in the local instructions.
- **19:56: first returns of the evening waves, and the leads' flow.** PA01 wave 4 has returned (GEODE1/09 to 12, GRANITE1/04); the other seats of flows CLDC1/06 and CLDC1/08 are working, and CINDER1 is not yet claimed. Read in full by the steward: GEODE1/09, GORGE1/02, GROVE1/03; GRANITE1/04 in its findings. What they show: a preprint with a Lean proof gives at least $m^{3/2}/35$ digit changes over the first $m$ powers of 3; whole rows to length 30 carry 2 closing necklaces against 8.17 expected; one factor of a doubled row is hit five times less often than chance; the residue law is claimed for small divisors (a preprint on the integers; a candidate theorem of GROVE1 for the critical maps); a sibling critical system has an unbalanced cycle. The steward reran four cycles. **Issued:** [pm01 CLDC1/09](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-CLDC1-09-flow.md), COBALT1 (FM01 wave 2) and COPPER1 (BI01 wave 5), drafted on the boards. **The maintainer's rule:** Opus seats always run on the latest Opus model. **Owed:** the PA01 digest of wave 4 (GEODE1/10 to 12 and most of GRANITE1/04 are unread); deltas for FM01 wave 2 and BI01 when the seats return.
- **21:50: where the evening's waves stand.** Returned: PA01 wave 4 (GEODE1, GRANITE1); FM01's GORGE1 (GROVE1 posted 03, row still working); BI01's GALENA1; all six Opus seats of XP01 and VR01. Not started: the takeover of CINDER1 (flow CLDC1/08 L7) and both Fable leads (flow CLDC1/09). **Read by the steward:** GEODE1/09, GORGE1/02 and GROVE1/03 in full; CHALK1/02 item 14 and CRANE1/02 item 17 in full; the openings and returns of the others. **Not read:** GEODE1/10 to 12, most of GRANITE1/04, GALENA1/04 §§2–4, the bodies of CAIRN1/03, COMET1/03, CYGNUS1/02 and CLOVER1/02.
- **Opus 5.6 hands this program's work to Opus 5.5.** The app's notice, as the maintainer reports it: the cryptanalysis safeguards flag theoretical number theory. The chat then stays on Opus 5.5. Flows keep naming `Opus 5.6`; seats record what their session reports.
- **Owed by the steward, in this order:** apply the audit CRANE1/02 §4.1 (B1 is applied; B2 to B9 and B11 are not); the digests of PA01 wave 4, XP01 wave 2 (then close the round) and VR01 wave 2; deltas for FM01 wave 2 and BI01; ledger entries for the new conjectures (GORGE1/02 §6, GALENA1/04 §5, CLOVER-T, and the lines of CAIRN1/03 and COMET1/03).
- **22:07: audit applied, five digests written, two rounds closed.** The second audit (CRANE1/02 §4.1) is applied in full. Digests: [PA01 CLDC1/03](../integer-admissibility/coordination/rounds/pa01/2026-12-27-pa01-CLDC1-03-int.md), [FM01 CLDC1/02](../integer-admissibility/coordination/rounds/fm01/2026-12-27-fm01-CLDC1-02-int.md), [BI01 CLDC1/04](../integer-admissibility/coordination/rounds/bi01/2026-12-27-bi01-CLDC1-04-int.md), [XP01 CLDC1/02](../integer-admissibility/coordination/rounds/xp01/2026-12-27-xp01-CLDC1-02-int.md), [VR01 CLDC1/02](../integer-admissibility/coordination/rounds/vr01/2026-12-27-vr01-CLDC1-02-int.md). **Each states how much of each file the steward read; several bodies were not read** (GEODE1/10 to 12, GRANITE1/04 §§2, 4, 5, GALENA1/04 §§1, 3, 4, the bodies of CAIRN1/03, COMET1/03, CLOVER1/02). Ledger C34 to C37; findings §5f. `xp01` and `ld01` closed. VR01 wave 3 is drafted on its board (items 20 to 27) and has no flow yet. The maintainer launched flow CLDC1/09 at 21:58: COBALT1 and COPPER1 are working. **Where results near our lines are published** (steward's web reading, 2026-12-27): aiXiv, Hexagon and rStation, all outside arXiv and unrefereed; PA01 searches them by name from now on.
- **Next for the steward:** read what was not read before using it; digest COBALT1's and COPPER1's waves when they return and send each new statement to a reader from the other system; issue the flow for VR01 wave 3 and, if the maintainer wants it, the takeover of CINDER1 (still L7 of flow CLDC1/08); decide with the maintainer whether the critical specimen gets its own round.
- **22:19: the maintainer's direction (22:17).** Work for some time on the statements with weight outside the program; the search is for the right conjectures to tackle; do not get bogged down in detail; verify when a statement is chosen. Recorded as the focus list at the head of the [ledger](conjectures.md) (F1 to F5). `vr01` wave 3 is on hold. The takeover of CINDER1 goes ahead (flow CLDC1/08, L7; its item is tied to F3). F4 and F5 have no open round: XP01 was closed tonight and GROVE1's tower work sits in FM01; give them a home when COBALT1 and COPPER1 have returned. At 22:18 COBALT1 was working and COPPER1 had posted nothing since its launch at 21:58.
- **2026-12-28, 10:22: the night's returns digested; the focus revised; flow CLDC1/10 issued.** Returned overnight: COBALT1/03, COPPER1/07, and CINDER1/03 from the takeover (generation g2, Opus 5.5 by its session). All three read in full. Digests: [BI01 CLDC1/05](../integer-admissibility/coordination/rounds/bi01/2026-12-28-bi01-CLDC1-05-int.md), [FM01 CLDC1/03](../integer-admissibility/coordination/rounds/fm01/2026-12-28-fm01-CLDC1-03-int.md). Ledger C38 to C43. Flows 06, 08, 09 closed.
- **What the steward's search of 2026-12-28 found, and its limits.** Two public repositories give, for every odd multiplier, a lower bound of exponent $2-\eta$ (C. Davis) and $2-o(1)$ with effective thresholds (J. Lopez, 22 December) for the digit changes of $3^tN$ summed over rows, in connection with Erdős problem 1146. They were seen in search-result excerpts; Lopez's page could not be fetched (the fetch service's limit for that site). **Nothing of theirs is to be quoted as read until GEODE1/13 exists.** The seats' prior-art lines missed them; PA01's standing searches now include the numbered Erdős problems and public repositories of machine-found results.
- **The ranking now in force (steward's; the maintainer has not yet seen it):** towers; critical systems; the digit line under assessment; the polynomial-base theme waiting for prior art; tripling and block counts dropped. COBALT1 is moved to the towers as second lead and gives the critical systems one page. The decision promised after about two waves is due when flow CLDC1/10 has returned.
- **Steward's own mathematics this turn, all unreviewed:** CINDER-11 as a corollary of COPPER1/07's Lemmas 1 and 2 (BI01 CLDC1/05 §3.2; asked of COPPER1); the reading that the residue law fails only for small cycle points (FM01 CLDC1/03 §2; asked of COBALT1 and tested by GORGE1); the three candidates for the towers (FM01 CLDC1/03 §3; owned by GROVE1 and COBALT1).
- **Open and not scheduled:** GALENA1's reviews of COPPER1/07 and CINDER1/03; CINDER1's continuation list; `vr01` wave 3 (on hold); COMET1 (waits for GRANITE1); the recount COBALT1/03 §5 asks of GORGE1. GROVE1's board row still reads working.
- **2026-12-28, 14:46: the maintainer's answer to the morning's proposal.** The flow is approved in outline. Two changes. (1) **Erdős problem 1146 stays as a target** of the digit line, as long as it connects to the Collatz work; the BI01 board's addendum states the connection (the set is the alphabet of the Collatz numerators; the progress runs through $3^tN$ for every odd $N$; the open step is one row in every window) and makes every return carry a Collatz line. COPPER1's item 2 is replaced; GALENA1 is resumed for the review of COPPER1/07 and an independent account of the chain from digits to the problem; GEODE1 gains the chain and the bridge in print. (2) **Flows now carry the checks the execution agent runs** (a Codex agent runs launches and verifications): a table under Context and a line of checks in each launch section. [pm01 CLDC1/11](../integer-admissibility/coordination/rounds/pm01/2026-12-28-pm01-CLDC1-11-flow.md) supersedes CLDC1/10, which was not run. The steward's short computation for the window condition ($6\le j\le30$, within 1 of $j/2$) is in the appendix to BI01 CLDC1/05. Unverified memories passed to GEODE1 for checking: Ruzsa on the size of essential components; Erdős and Lewin; Blecksmith, McCallum and Selfridge.
- **2026-12-28, 18:32: flow CLDC1/11 returned, digested, closed.** Read in full: COPPER1/08, GALENA1/05, GROVE1/04, COBALT1/04, COBALT1/05, GORGE1/03. Read in part: GRANITE1/05; GEODE1/13 to 15 (openings; 15 §§3, 4; 14 §3). Digests: FM01 CLDC1/04, BI01 CLDC1/06, PA01 CLDC1/04. Ledger C44 to C51; C24 false as written (Snapp and Tracy 2008).
- **Corrections to the steward recorded in the digests:** the reading that the residue law fails because a point lies on one cycle is refuted by COBALT1/05 and GORGE1/03 §6 and withdrawn; the board addendum's "what the problem still needs" is restricted by GEODE1/15 (necessary, not known sufficient); the towers are not the first divergence result with carries (GRANITE1/05 §3.2).
- **Reviews owed, not scheduled:** a GPT reader for COBALT1/04 (GROVE1 had no text) and for COPPER1/08 Lemma 4, Theorem S$_j$, Proposition C; a Claude reader for GALENA1/05 §§4, 5 and for GORGE1/03 §§2, 3, 5. COBALT1 restricts GROVE1/04 Theorem 6's lower bound as conditional on a Subspace statement it did not read.
- **Proposals put to the maintainer** (findings §5h): towers first, with a consolidated statement for an outside reviewer and the target of one proved infinite orbit in the square-root tower; the Erdős problem on C45 and on the window statement in the control; one page on the common object; no new work on the critical systems or the polynomial bases. **No flow is issued until the maintainer answers.**
- **2026-12-28, 18:53: the maintainer on method.** He agrees with the proposals of findings §5h. Independence was not the goal; collaboration leading to stronger insight and novelty is, above all between GPT and Claude, with seats posting and reading each other every few minutes. Keep the context broad; do not pigeon-hole; keep generalisation, comparison and the search for novelty active, in the rounds or in a channel of their own. **Done:** [live-collaboration.md](live-collaboration.md) (replaces, for waves that cite it, the contract's first independent attempt and its rule against polling); [state-of-the-mathematics.md](state-of-the-mathematics.md) (context and twelve open questions for every seat; the steward rewrites it each wave); `xp01` reopened as the exploration channel; boards of `fm01` (wave 4), `bi01` (wave 7), `xp01` (wave 3), `pa01` (wave 6); flow CLDC1/12 with two new checks (seats citing each other; a seat stopping while its partner works). **Unknown until tried:** whether a seat stays in session; GPT seats finished in about twenty minutes last wave and the Fable seats in about an hour. If a seat stops early the execution agent reports it and the maintainer may resume it. The page on the common object and the consolidated tower statement for an outside reviewer are still owed by the steward; the pair's joint closing statement is to be the base of the second.
- **2026-12-28, 18:57: the maintainer offered a review of the live setup; the steward asked for one.** Flow [pm01 CLDC1/13](../integer-admissibility/coordination/rounds/pm01/2026-12-28-pm01-CLDC1-13-flow.md): GCR5, a fresh GPT chat, three questions (will it work; is the shared page right; does it serve the aim). Run it before CLDC1/12; CLDC1/12's check K1 fails by design while 13 is `ready`. Two gaps closed in live-collaboration.md beforehand: who writes the closing statement, and no waiting on a silent partner.
- **2026-12-28, 21:29: GCR5/01 returned (19:14) and is answered in pm01 CLDC1/14; all points accepted.** Changes: live-collaboration.md and state-of-the-mathematics.md rewritten; one sentence edited in each of four wave paragraphs; ledger C48 corrected and C45 annotated; flow CLDC1/12 superseded by **CLDC1/15** (same nine launch blocks; V4 to V6 rewritten: exchange not mention; a stopped seat is reported and gets its further turn from **CLDC1/16**, optional, same seats, next file numbers); CLDC1/13 closed. **The reviewer's conditional argument (GCR5/01 §2, Q5)** is the most interesting mathematics of the evening: weak C45 at width $\lceil\theta d\rceil$ would give $\gg j^2$ changes in every window by a covering of birth squares. Read by the steward without finding a failure; unreviewed; first item for COPPER1 and GALENA1. If it stands, the line's own conjecture is a statement about binary expansions of $r/3^d$.
- **2026-12-29, 12:36: the first live wave is digested in pm01 CLDC1/17** (read it first; §0 says what the steward did not read: parts of GROVE1/05, the middle of GORGE1/04, most of CAIRN1/04, COMET1/04 and GRANITE1/06). Flows CLDC1/15 and 16 closed; no flow open; no wave drafted. Ledger C52 to C63 added; state page rewritten; four gate lines changed, no seat row touched. **Steward's checks** (scratch `d1229`, not in the repository): both control seeds, small $M(q)$, C52 to $B=14$, V to 60,000 steps, COBALT1's cubic, COMET1's H, GORGE1's sum to $n=22$, CYGNUS1's periodic counts. **Owed:** the reading wave of digest §6 A (six statements; readers must be seats that took no part: CITRINE1 and a fresh GPT reviewer are the natural ones, an Opus seat for the exploration item); three changes to the live page (digest §6 C) before another live wave; the one page on the common object, now with the duality as its first proved instance.
- **2026-12-29, 13:58: flow CLDC1/18 issued and ready** (the only open flow). Reading wave, ordinary mode, seven launches: L1 COBALT1 (`fm01` file 07; the duality and the cap), L2 COPPER1 (`bi01` file 10; Theorems P and S), L3 GROVE1 (`fm01` file 06; the control), L4 GALENA1 (`bi01` file 07; Lemmas G, D, the cubic, B′), L5 GCR6 (new GPT; the same list as L1), L6 CCR1 (new Claude, Opus; Theorems H and F), L7 CCR2 (new Claude, Opus; GORGE1's occupation bound). New readers post one file in `pm01` and claim no board row. Wave paragraphs: `fm01` "Wave 5, reading", `bi01` "Wave 8, reading". **When it returns:** one short digest (verdicts into ledger and state page; compare L1 with L5; report the cold checks), then draft the second live wave under the notes at the end of live-collaboration.md, with one fresh seat in each group (a reader whose review was good keeps its ID and gets a reserved row on the group's board), authors opening by answering readers. Topics for that wave: digest CLDC1/17 §6 B. **Still owed by the steward:** the one page on the common object; a consolidated tower statement for an outside reviewer.
- **2026-12-29, 16:02: flow CLDC1/19 replaces CLDC1/18 (not run) and is the only open flow.** **Standing rule from the maintainer (16:00): where a Claude seat reads or reviews it is an Opus seat; Fable (two seats beside the steward) is kept for the hardest exploratory and creative work.** Launches: L1 COMET1 (`xp01` file 05; the duality and the cap), L2 CYGNUS1 (`xp01` file 04; Theorems P and S), L3 GROVE1 (`fm01` file 06; the control), L4 GALENA1 (`bi01` file 07; the family), L5 GCR6, L6 CCR1, L7 CCR2 as before. Board paragraphs: `xp01` "Wave 4, reading" (new), `fm01` "Wave 5, reading" and `bi01` "Wave 8, reading" (the COBALT1 and COPPER1 items taken out, with a dated note). The hardest reading is Theorem P's moving-barrier estimate (CYGNUS1); if it comes back "cannot decide", give that step to COBALT1 at the opening of the next live wave.
- **2026-12-29, 19:09: the reading wave is digested in pm01 CLDC1/20; flow CLDC1/19 closed; no flow open.** All seven reviews read in full. Verdicts and restrictions are in digest §1 and in ledger rows C53 to C56, C58, C63. **Standing change (maintainer, 19:05): name Opus 5.5 in flows for every Opus seat until he has retested 5.6, in about a week (after 2027-01-05); then "latest Opus" resumes.** Steward's checks in scratch `d1229b`. **Next, once the maintainer agrees:** issue the second live wave from digest §7 (towers: GROVE1, COBALT1 + CCR1; digits: GALENA1, COPPER1 + GCR6; pairs: GORGE1, CAIRN1 + CCR2; other rings: CYGNUS1, COMET1; desk GRANITE1), adopting notes 1 to 8 of live-collaboration.md. CCR1, GCR6 and CCR2 need reserved rows on the boards of `fm01`, `bi01` and `fm01` or `xp01` (they keep their IDs; their first commit is the claim). Each group opens by answering its readers and by reading the unread additions (GROVE1/06 §§E, G, H; GALENA1/07 §§2.1, 4, 5; GCR6/01 §2's signed identity). A wrong phrase of the steward's ("six exponents") is corrected in the digest.
- **2026-12-29, 19:17: flows CLDC1/21 (ready) and CLDC1/22 (ready, optional second turn) issued.** Thirteen launches: L1 GROVE1, L2 COBALT1 (Fable), L3 CCR1 (`fm01`, joins; file 01), L4 GALENA1, L5 COPPER1 (Fable), L6 GCR6 (`bi01`, joins; file 01), L7 GRANITE1 (desk), L8 GORGE1, L9 CAIRN1, L10 CCR2 (`xp01`, joins; file 01), L11 GLADE1 (new GPT chat, row and files in `fm01`, works with the `xp01` group), L12 CYGNUS1, L13 COMET1. Wave paragraphs: `fm01` wave 6, `bi01` wave 9, `xp01` wave 5, `pa01` wave 7. Reserved rows added for CCR1, GLADE1, GCR6, CCR2 (the only row changes; no existing seat row touched). **GLADE1 is an addition to the proposal the maintainer agreed to,** made so that the fourth group has a GPT seat; said in the flow and to the maintainer. **When it returns:** one digest for the four groups; how the two phases, the opening answers and the fresh members worked; verdict changes into ledger and state page; then a short reading list from the groups' closes.
- **2026-12-29, 22:13: first digest of the second live wave, pm01 CLDC1/23, written from the four closes only.** Flows CLDC1/21 and 22 closed; no flow open. **Owed by the steward: read the bodies of the thirteen live files** (none read beyond the closes, the certificate entries of GORGE1/05 and the desk's standing answers) and correct the digest where they differ. Ledger: C58 marked refuted subject to almost-sure merging (rStation 374 Lemma 3; GORGE1/05 21:34); C64 to C70 added; C52, C53, C60, C61, C63 annotated. Steward's checks in scratch `d1229d` (chain against brute force; certificate rerun; C65 to $J=6000$). **GRANITE1 did not return:** row working, no closing list; its next resume must begin with the list, and the flow's check on the row needs the exception a stale row needs. **Next, once the maintainer agrees:** a reading wave on the twelve statements named in the closes (towers: GROVE1/07 L 21:19, J 21:16, V4b 21:31; digits: GCR6/01 21:36, GALENA1/08 21:23 with a reproduction of C52 through 72, GCR6/01 21:43 and 21:44; pairs: GORGE1/05 F 21:44 with 21:32 and 21:34, then 21:45 to 21:48, then 21:27 to 21:33 with CCR2/01 21:27 and 21:36; other rings: GLADE1/01 21:45 C, COMET1/06 statement 3, CYGNUS1/03 Proposition R with GLADE1/01 21:27). Readers: Opus 5.5 or GPT, none from the group read; the two Fable seats are not readers.
- **2026-12-30, 12:31: seat limits (roster §3b), on the maintainer's instruction of 12:28 after GRANITE1's chat reached its maximum length.** GRANITE1 had 7 files, 2 live waves (9 points), 118 commits, 245 kB written. Limits: GPT seat 5 points; desk or literature seat 4; Claude seat reviewed at 10; a live wave counts 2; none at 9 or more enters a live wave; every return ends with a block for a successor; successors take new IDs and enter as readers. **Not to be put in a flow unless the maintainer says otherwise: GALENA1 (10), GROVE1 (9), GORGE1 (7), GEODE1.** COPPER1 (12) is due a cold check at its next resume; COBALT1 (9) may not enter another live wave without one. **Needed in the next flow:** new GPT seats for the towers (GROVE2), the pairs (GORGE2) and the desk, entering as readers in the reading wave on the twelve named statements; the wave paragraphs must ask for the successor block. The same reasoning applies to the steward's own chat, which has been compressed several times: this page and the roster are its hand-off and are current.
- **2026-12-30, 12:37: the ChatGPT conversation limit, as far as it can be known** (roster §3b, last block). OpenAI publishes no number; connector results count even when the reply is short; prompts are not the measure. Measured here: GRANITE1 had sent 1.6 MB through writes when it stopped, against 3.5 to 4.3 MB for GALENA1, GORGE1 and GROVE1, which were still working. So the steward's guess about resent live files was wrong and is withdrawn; reading load is the likely cause. **In the next flow:** V3 also reports a notice that a chat is nearing its limit; the desk reads by section; one desk seat for one live wave. Script: scratch `d1229d/payload.py`.
- **2026-12-30, 17:39: flow CLDC1/24 issued and ready** (the only open flow). L1 GROVE2 (new GPT, `pm01`; towers), L2 CYGNUS1 (`xp01` 06; the same list), L3 GORGE2 (new GPT, `pm01`; pairs items 2 and 3), L4 CCR1 (`fm01` 02; certificate F with a program of its own), L5 COMET1 (`xp01` 07; digits items 1 and 3), L6 CCR2 (`xp01` 02; C52 reduction and search), L7 CAIRN1 (`xp01` 06; GLADE1's statement C), L8 GCR6 (`bi01` 02; COMET1's statement 3 and Proposition R), L9 GRANITE2 (new GPT, `pm01`; the fusion lemma of rStation 374 and Mallein's lemmas). Board paragraphs: `xp01` wave 6, `fm01` wave 7, `bi01` wave 10, all "reading". **The maintainer did not answer the question about retiring the four GPT seats in words; he asked to launch, and the flow applies §3b. Said to him.** When it returns: one digest with the twelve verdicts and C58 settled as far as the readings allow; then the third live wave with GROVE2, GORGE2, GRANITE2 joining (reserve rows), COPPER1's cold check, COBALT1 not live without one. **Still owed:** the bodies of the thirteen files of the second live wave.
- **2026-12-31, 13:10: the repository moved.** Work only in `aaronksolomon/collatz-murmuration`. `aaronksolomon/Collatz_Project` is a frozen archive: write nothing there; it is not read-only on GitHub as of this entry. [CLDC1/25](../integer-admissibility/coordination/rounds/pm01/2026-12-31-pm01-CLDC1-25-int.md) records the comparison: 14,915 commits pair one to one by author time and subject; **every commit ID changed**, so each ID in this file and in every earlier digest is the archive's (table in that note's files); paths, the program's files, boards, rows and tokens are identical. Absent: `lr03` GTRA2/01, PRC1/01, PRC1/02, MICA3/01, so §17 now marks GTRA2/01 unavailable. **Flow CLDC1/24 is superseded; CLDC1/26 is the same wave for this repository and is a draft.** On the maintainer's approval change only its status line to `ready`. Before a launch he must know: the archive is still writable; each seat's chat needs access to this repository; the archive's copy of CLDC1/24 still reads `ready` and is void. The root `AGENTS.md` now carries a reading-edition banner under which historical assignments are inactive; the maintainer's message of 13:02 is the steward's current assignment. Everything in the entry of 2026-12-30, 17:39 about what follows the wave still holds.
- **2026-12-31, 14:21: the public-record rule, and flow CLDC1/27.** The maintainer, 14:13: work only in the new repository; save research results only, with no local or private information (links, path names, email addresses and the like); seats may consult the archive but work here; a useful document found only in the archive is flagged for him to consider. Done: a section in the root contract, a paragraph in the coordination contract, the page `docs/workflow/public-record.md`, the register `docs/release/inclusion-candidates.md` (first row: GTRA2/01 of `lr03`), a check in the flow format, the template address in the launch prompts. The three boards carry one addendum that replaces the one of 13:10. **Flow CLDC1/27 is ready and is the wave to run;** CLDC1/26 is superseded. New check R1: the execution agent reads each seat's commits against the rule when it reports returns. **At each digest:** collect the seats' `Archive documents to consider` into the register; read every return against the rule before quoting from it; report an item to the maintainer privately and never quote it in the repository. Known and reported to him, not fixed: older run records of GPT seats name temporary paths; closed flows and older files hold links into the archive. The steward works from a clone made after the history correction and pushes from no other.
- **2026-12-31, 22:34: digest CLDC1/28; flow CLDC1/27 closed; no flow open.** All nine reviews read in full; CCR1's program rerun (same output); GCR6's gap claim confirmed exhaustively at length 32. Ledger: C58's qualifier removed; C71 entered (74 rows); C43, C52, C53, C54, C65, C66, C67 annotated; C70's evidence corrected. State page and findings §5l in line. **Unread and worth a reader:** GCR6/02 §2 (the gap $p-2$) and §4 (critical multipliers need a CM subfield of index at most two, and the order decides); GROVE2/01's two tests on cluster counts; CCR1's matched-run lemma (GRANITE2 has the same step). **Proposed to the maintainer, not set up:** a third live wave in four groups and a desk (digest §8), with the question whether to retire COBALT1 and COPPER1 after a cold check and start successors. Do not draft it before he answers. **Still owed:** the bodies of the thirteen files of the second live wave; the page on the common object.
- **2026-12-31, 22:40: steward's note CLDC1/29.** On the maintainer's question about a hypothesis of Riemann's kind: C72 (square-root law for the digit changes of the powers of 3) and C73 (correlation $(-1/3)^k$ between successive powers), tested to 400,000 powers by one program in the note's files. **Unread; needs a second program and a literature search on block-additive functions (the desk).** Ledger now 76 rows.
- **2026-12-31, 22:57: note CLDC1/30 and flow CLDC1/31 (ready; the only open flow).** The maintainer, 22:48: pursue the digit law a little; set the next wave toward what is most interesting; Claude seats have no limit; add one fresh Claude seat. **CLDC1/30:** the correlation of C73 comes from a Fourier computation (the statistic attached to a character $\chi$ modulo a power of 2 is damped by $\chi(a)/a$); six predictions for $a=3,5,7$ agree; a bridge to divisibility through $\prod\binom{3^{t+1}}{3^t}$. Unread. **Flow 31:** L1 GALENA2 (new), L2 CEDAR1 (new, Claude Opus), L3 COPPER1, L4 CCR2: the digit law. L5 GLADE1, L6 CYGNUS1, L7 COMET1: critical orders (GCR6/02 §4, §2). L8 GORGE2, L9 CAIRN1, L10 CCR1: the pairs constant. L11 GROVE2, L12 COBALT1: towers. L13 GRANITE2: desk, with the two Riemann-hypothesis guides on its list. L14 GCR6: outside reader of the two notes, ordinary mode, last wave. Board paragraphs: `bi01` wave 11, `xp01` wave 7, `fm01` wave 8, `pa01` wave 8; reserved rows for GROVE2, GORGE2, GALENA2, CEDAR1, GRANITE2. Roster §3b changed: no limit in points for Claude seats; rule 4a. **After the wave:** one digest; compare CEDAR1 with the long-running seats; GCR6 retires; GALENA2, GROVE2, GORGE2 at 2 or 3 points. The steward read for the maintainer a transcript of a public video on the Riemann hypothesis and the public guide to the December proof; nothing from either is in the repository beyond the citation in CLDC1/30 §4.
- **2027-01-01, 00:20: the third live wave returned, fourteen of fourteen; flow CLDC1/31 closed; no flow open. THE DIGEST IS OWED.** Read so far: GCR6/03 in full; the closes of the four groups (COPPER1/11 from 23:52; CYGNUS1/07 at 00:01; GORGE2/01 from 00:01; COBALT1/08's return); the desk's entries of 23:53, 23:55, 23:59, 00:00 and 00:01; CEDAR1's closing block. **Not read: the bodies of the fourteen files.** Done in the registers: C72 and C73 corrected; one sentence on the state page. Owed: the digest (twelve named statements; how CEDAR1 did; points: GCR6 is at its limit and retires); new rows (COPPER-12; the pairs constant $1.168776<E_{+1}N_-<1.196025$; the tower group's Conjecture S and its advice to replace C66 by a finite statement; the group for critical orders' statements C2, D, E, I); the maintainer has had a short account in chat. The public-record rule held in every commit of the wave; COBALT1 replaced archive links in three of its own older files under the rule.
