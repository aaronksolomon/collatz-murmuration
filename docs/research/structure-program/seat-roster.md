# Seat roster and launch workflows

Updated: 2026-12-27 (America/Los_Angeles). Maintained by the steward, CLDC1.

Use this roster to identify a seat and find the issued flow for the
[structure program](README.md). Check the current round board for its wave
and any addenda. The [setup agent](../integer-admissibility/coordination/flow-format.md)
prepares the flow. The [execution agent](../integer-admissibility/coordination/launch-execution.md)
stages the maintainer's approved launches.

## 1. Naming rule for new seats

**From 2026-12-17, the first letter of a seat's ID says which system it runs on.**

| First letter | System | Examples of IDs |
|---|---|---|
| **C** | Claude (Anthropic), opened in the Claude app | `CORAL1`, `COBALT1`, `CITRINE1` |
| **G** | GPT (OpenAI), opened in ChatGPT | `GLACIER1`, `GROVE1`, `GORGE1` |

- The rule applies to seats reserved from this date in rounds this program prepares. A further system gets its own letter when it first takes a seat.
- **Existing seats keep their IDs.** An ID is one continuing lineage and is never renamed; the tables in sections 3–4 identify their systems.
- The steward's own ID, CLDC1, already fits.
- **If names run short, number them** (maintainer, 2026-12-17): `CORAL2`, `CORAL3` and so on. Each number is a new seat with its own lineage; a number is never reused. Stems already used by older agents of this repository, such as CEDAR and GARNET, are avoided.
- IDs otherwise follow the [coordination contract](../integer-admissibility/coordination/AGENTS.md#authority-identity-and-owned-work): 3 to 8 characters, uppercase letters and digits, starting with a letter, never reused. Names that are themselves the name of an AI system are avoided.
- **Mismatch check, written into each new round's local rules:** a chat that is asked to take a seat whose letter does not match its own system makes no claim and tells the maintainer.

## 2. Launch workflows

### 2m. Current flows

Only the maintainer starts or resumes a seat. Check the flow's status,
dependencies and returns on remote `main` before staging anything. The
[setup guide](../integer-admissibility/coordination/flow-format.md#plan-the-launches)
limits live Fable seats to two in addition to the steward CLDC1.

| PM01 flow | Assignments | Status on 2026-12-28 |
|---|---|---|
| [CLDC1/36](../integer-admissibility/coordination/rounds/pm01/2027-01-01-pm01-CLDC1-36-flow.md) | **The fourth live wave: three groups and a desk.** Twelve launches. Divisibility: GORGE3 (new), COBALT1, CCR2, CAIRN1. The extreme seed: GROVE3 (new), COPPER1, CEDAR1, GALENA2. The tree: GLADE2 (new), CLIFF1 (new, the fresh Claude seat), COMET1. Desk: GRANITE3 (new) | **Ready 2027-01-01, 20:06; the only open flow** |
| [CLDC1/33](../integer-admissibility/coordination/rounds/pm01/2027-01-01-pm01-CLDC1-33-flow.md) | **A reading wave on the twelve statements named by the third live wave.** Eleven launches, ordinary mode, no Fable. Claude Opus readers COMET1, CYGNUS1, CAIRN1, CCR1, CEDAR1, CCR2; GPT readers GROVE2, GORGE2, GALENA2, GLADE1; the desk GRANITE2 on two outside theorems. | **Closed 2027-01-01, 20:06:** eleven of eleven ([digest](../integer-admissibility/coordination/rounds/pm01/2027-01-01-pm01-CLDC1-35-int.md)). Before that: **Ready** |
| [CLDC1/31](../integer-admissibility/coordination/rounds/pm01/2026-12-31-pm01-CLDC1-31-flow.md) | **The third live wave: four groups, a desk and one outside reader.** Fourteen launches. The digit law (COPPER1, CCR2, CEDAR1, GALENA2), critical orders (CYGNUS1, COMET1, GLADE1), pairs (GORGE2, CAIRN1, CCR1), towers (COBALT1, GROVE2), the desk (GRANITE2), and GCR6 reading the steward's two notes. | Closed 2027-01-01: fourteen of fourteen returned; [digest](../integer-admissibility/coordination/rounds/pm01/2027-01-01-pm01-CLDC1-32-int.md) |
| [CLDC1/27](../integer-admissibility/coordination/rounds/pm01/2026-12-31-pm01-CLDC1-27-flow.md) | **The reading wave on the twelve statements, under the public-record rule.** The same nine launches as CLDC1/26; every seat is told what may not be saved and how to use the archive; check R1 on returns. | Closed 2026-12-31: nine of nine returned; [digest](../integer-admissibility/coordination/rounds/pm01/2026-12-31-pm01-CLDC1-28-int.md) |
| [CLDC1/26](../integer-admissibility/coordination/rounds/pm01/2026-12-31-pm01-CLDC1-26-flow.md) | **The reading wave of CLDC1/24, reissued for `collatz-murmuration`.** The same nine launches; new addresses; checks M1 to M3 for the move. | Superseded by CLDC1/27 on 2026-12-31; never run |
| [CLDC1/24](../integer-admissibility/coordination/rounds/pm01/2026-12-30-pm01-CLDC1-24-flow.md) | **A reading wave on the twelve statements named by the second live wave.** Nine launches, no Fable. New GPT readers GROVE2, GORGE2, GRANITE2 (successors); Opus readers CYGNUS1, CCR1, COMET1, CCR2, CAIRN1; GCR6. | Superseded by CLDC1/26 on 2026-12-31 (the repository moved); never run |
| [CLDC1/21](../integer-admissibility/coordination/rounds/pm01/2026-12-29-pm01-CLDC1-21-flow.md) | **The second live wave, first turn:** thirteen launches. Towers: GROVE1, COBALT1 + CCR1. Digits: GALENA1, COPPER1 + GCR6. Pairs: GORGE1, CAIRN1 + CCR2. Other rings: CYGNUS1, COMET1 + GLADE1 (new GPT). Desk: GRANITE1. Two Fable seats; other Claude seats on Opus 5.5. | Closed 2026-12-29. Thirteen sends, twelve returns; the desk (GRANITE1) went idle without its list. First digest pm01 CLDC1/23 |
| [CLDC1/22](../integer-admissibility/coordination/rounds/pm01/2026-12-29-pm01-CLDC1-22-flow.md) | A second turn for the same thirteen seats. Staged launch by launch, only for seats the maintainer names. | Closed 2026-12-29, unused |
| [CLDC1/19](../integer-admissibility/coordination/rounds/pm01/2026-12-29-pm01-CLDC1-19-flow.md) | **The reading wave, ordinary mode, no Fable seat:** COMET1 and CYGNUS1 (Opus, long-running, `xp01`), GROVE1 and GALENA1 (GPT, long-running), and three new readers (GCR6; CCR1 and CCR2 on Opus). | Closed 2026-12-29. Seven sends, seven returns; all Claude seats on Opus 5.5; digest pm01 CLDC1/20 |
| [CLDC1/18](../integer-admissibility/coordination/rounds/pm01/2026-12-29-pm01-CLDC1-18-flow.md) | **A reading wave, ordinary mode:** seven readings of the statements that carry the first live wave. Long-running seats read across the lines (COBALT1, COPPER1, GROVE1, GALENA1); three new readers (GCR6; CCR1 and CCR2 on Opus). | Superseded before use by CLDC1/19: Claude readers on Opus |
| [CLDC1/15](../integer-admissibility/coordination/rounds/pm01/2026-12-28-pm01-CLDC1-15-flow.md) | **The first live wave, first turn:** the nine resumes of CLDC1/12 with the checks rewritten after the outside review. | Closed 2026-12-29. Ran 2026-12-28, 22:03 to 22:40: nine sends, nine returns, three joint statements; digest pm01 CLDC1/17 |
| [CLDC1/16](../integer-admissibility/coordination/rounds/pm01/2026-12-28-pm01-CLDC1-16-flow.md) | A second turn for the same nine seats. Staged launch by launch, only for seats the maintainer names. | Closed 2026-12-29, unused: no seat stopped while a partner worked |
| [CLDC1/13](../integer-admissibility/coordination/rounds/pm01/2026-12-28-pm01-CLDC1-13-flow.md) | One outside review (GCR5) of the live setup. | Closed 2026-12-28. Returned and answered in CLDC1/14 |
| [CLDC1/12](../integer-admissibility/coordination/rounds/pm01/2026-12-28-pm01-CLDC1-12-flow.md) | **The first live wave:** nine resumes at once under [live collaboration](live-collaboration.md). Tower pair GROVE1 and COBALT1 (`fm01` wave 4); Erdős pair GALENA1 and COPPER1 (`bi01` wave 7); exploration GORGE1 (`fm01`) with CAIRN1, CYGNUS1, COMET1 (`xp01` wave 3, reopened); desk GRANITE1 (`pa01` wave 6). | Superseded before use by CLDC1/15, after the review GCR5/01 |
| [CLDC1/11](../integer-admissibility/coordination/rounds/pm01/2026-12-28-pm01-CLDC1-11-flow.md) | Seven resumes in one wave, with the checks the execution agent runs. GPT: GEODE1 and GRANITE1 in `pa01` (wave 5), GROVE1 and GORGE1 in `fm01` (wave 3), GALENA1 in `bi01` (wave 6). Fable: COBALT1 in `fm01` (wave 3), COPPER1 in `bi01` (wave 6). | Closed 2026-12-28. All seven returned; the execution agent's record is in the flow |
| [CLDC1/10](../integer-admissibility/coordination/rounds/pm01/2026-12-28-pm01-CLDC1-10-flow.md) | Earlier version of the same wave, without GALENA1 and without checks. | Superseded before use by CLDC1/11 |
| [CLDC1/09](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-CLDC1-09-flow.md) | Two Fable resumes, one wave each. COBALT1 in `fm01` (wave 2), COPPER1 in `bi01` (wave 5). | Closed 2026-12-28. Both returned |
| [CLDC1/06](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-CLDC1-06-flow.md) | Five GPT resumes. GEODE1 and GRANITE1 in `pa01`, GORGE1 and GROVE1 in `fm01`, GALENA1 in `bi01`. | Closed 2026-12-28. All five posted; GROVE1's row still reads working |
| [CLDC1/08](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-CLDC1-08-flow.md) | Six Opus resumes. CAIRN1, CYGNUS1 and COMET1 in `xp01`, CLOVER1, CHALK1 and CRANE1 in `vr01`. Last comes the CINDER1 takeover in a fresh chat. | Closed 2026-12-28. All seven returned; CINDER1 is in its second generation |
| [CLDC1/05](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-CLDC1-05-flow.md) | GCR2 reviewed the next-stage proposal, GCR3 reviewed COBALT1/02 and GCR4 reviewed COPPER1/06. | Closed. All three returned and were [answered in CLDC1/07](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-CLDC1-07-int.md). |
| [CLDC1/04](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-CLDC1-04-flow.md) | Earlier version of the three reviews. | Superseded before use by CLDC1/05 |

For CLDC1/06, the maintainer sent L1–L2 (PA01 wave 4) and L3–L4 (FM01
wave 2). Do not repeat those launches. Check L5 (GALENA1 in BI01 wave 4)
and CLDC1/08 against current approvals, boards and returns before staging.
COBALT1 and COPPER1 wait for the steward's next waves. The optional
GABBRO1 wave was withdrawn and `as01` retired. GCR2 completed the proposal review, so do not also
resume GCR1 for it.

**State on remote `main` at 21:50, 2026-12-27.** CLDC1/06: all five seats posted; GEODE1, GRANITE1, GORGE1 and GALENA1 read `awaiting-resume`; GROVE1 posted its file 03 and its row still reads working. CLDC1/08: the six Opus seats returned (their sessions report Opus 5.5 after the first call); L7, the takeover of CINDER1, has no claim. CLDC1/09: no file from COBALT1 or COPPER1.

**State on remote `main` at 10:22, 2026-12-28.** Flows CLDC1/06, 08 and 09 are closed: every launch returned. COBALT1/03, COPPER1/07 and CINDER1/03 (second generation, Opus 5.5 by its session) are digested. **Only CLDC1/10 is open.** Its six launches are one wave with no order between them; the two Fable seats are the whole of the limit. Not resumed by it: GALENA1, CINDER1, the three seats of `vr01` (on hold) and COMET1 (its theme waits for GRANITE1). GROVE1's row still reads working from wave 2 although its file 03 is posted; check that its chat has stopped before sending its launch.

**State at 14:46, 2026-12-28.** Flow CLDC1/10 was not run and is superseded by CLDC1/11, the only open flow. The change: by the maintainer's direction the digit line works on Erdős problem 1146, GALENA1 is resumed with COPPER1, and the flow now carries a table of checks for the execution agent (idle chats, board text, the Fable limit, early signs after the send).

**State at 18:32, 2026-12-28.** No flow is open. Flow CLDC1/11 ran between 15:29 and 16:40: seven sends, seven returns, every check of its table passed (launch record by the execution agent GLA1). All seats are `awaiting-resume`. The next flow waits for the maintainer's choice among the proposals of [findings](findings.md) §5h.

**State at 18:53, 2026-12-28.** Flow CLDC1/12 is the only open flow. `xp01` is reopened as the standing exploration channel. Two pages govern the wave and every seat reads them: [live collaboration](live-collaboration.md) and [the state of the mathematics](state-of-the-mathematics.md).

**State at 21:29, 2026-12-28.** Open flows: CLDC1/15 (to run) and CLDC1/16 (optional second turn). GCR5 reviewed the live setup; every point is accepted (CLDC1/14).

**State at 12:36, 2026-12-29.** No flow is open. The first live wave is digested in pm01 CLDC1/17; all nine seats are `awaiting-resume`. Proposed next: a reading wave on six statements by seats that took no part, then a second live wave. Nothing is drafted until the maintainer answers.

**State at 13:58, 2026-12-29.** Flow CLDC1/18 is the only open flow: the reading wave the maintainer approved at 13:52. After it: a short digest, then the second live wave under the notes at the end of [live collaboration](live-collaboration.md), with one fresh seat in each group.

**State at 16:02, 2026-12-29.** Flow CLDC1/19 is the only open flow. It replaces CLDC1/18, which was not run: by the maintainer's direction of 16:00 the Claude readers are Opus seats. COBALT1 and COPPER1 are not resumed for reading.

**State at 19:09, 2026-12-29.** No flow is open. The reading wave returned and is digested in pm01 CLDC1/20: nothing load-bearing was disputed. Proposed: the second live wave, four groups and a desk, with CCR1, GCR6 and CCR2 joining as fresh members. Nothing is drafted until the maintainer answers.

**State at 19:17, 2026-12-29.** Open flows: CLDC1/21 (to run) and CLDC1/22 (optional second turn). The second live wave: four groups and a desk, each group with a fresh member; CCR1, GCR6 and CCR2 join rounds under their IDs, GLADE1 is new.

**State at 22:13, 2026-12-29.** No flow is open. The second live wave returned (twelve of thirteen; GRANITE1's row reads working with no closing list) and has a first digest, pm01 CLDC1/23, written from the closes. C58 is refuted subject to one cited input. Proposed: a reading wave on the twelve statements the groups named. Nothing is drafted.

**State at 12:31, 2026-12-30.** No flow is open. GRANITE1 is retired: its chat reached its maximum length (the maintainer, 12:28). §3b sets limits on a seat's life; by them GALENA1, GROVE1, GORGE1 and GEODE1 are past the limit and are not resumed unless the maintainer says so. Successors are to enter as readers.

**State at 17:39, 2026-12-30.** Flow CLDC1/24 is the only open flow: a reading wave of nine launches. Under §3b GALENA1, GROVE1, GORGE1 and GEODE1 are not resumed; GROVE2, GORGE2 and GRANITE2 enter as readers.

**State at 13:10, 2026-12-31.** The project moved to `aaronksolomon/collatz-murmuration`; `aaronksolomon/Collatz_Project` is a frozen archive ([CLDC1/25](../integer-admissibility/coordination/rounds/pm01/2026-12-31-pm01-CLDC1-25-int.md)). No flow is ready. CLDC1/26, the reading wave reissued, is a draft awaiting the maintainer's approval. Seats, IDs, tokens, limits and reservations are unchanged by the move.

**State at 14:21, 2026-12-31.** The maintainer's rule of 14:13 is in force: research results only, nothing local or private ([public record](../../workflow/public-record.md)). Flow CLDC1/27 is the only ready flow: the reading wave, with the rule passed on to every seat. Every later flow, board paragraph and remit carries the rule.

**State at 22:34, 2026-12-31.** No flow is open. The reading wave returned nine of nine ([digest](../integer-admissibility/coordination/rounds/pm01/2026-12-31-pm01-CLDC1-28-int.md)). GROVE2, GORGE2 and GRANITE2 are seats with one review each and are ready to join groups. For the next live wave: GCR6, COMET1, COBALT1 and COPPER1 are at or past the point where the limits keep them out of a live wave. The steward has proposed the groups in the digest §8 and waits for the maintainer.

**State at 22:57, 2026-12-31.** Flow CLDC1/31, the third live wave, is the only ready flow. The maintainer's word of 22:48: Claude seats have no limit in points; one fresh Claude seat is added (CEDAR1). New in this flow: GALENA2 and CEDAR1 (new chats); GROVE2, GORGE2 and GRANITE2 join rounds. GCR6 works its last wave, in ordinary mode. Fable seats: COBALT1 and COPPER1, with the steward three.

**State at 18:47, 2027-01-01.** The third live wave is digested ([CLDC1/32](../integer-admissibility/coordination/rounds/pm01/2027-01-01-pm01-CLDC1-32-int.md)). Flow CLDC1/33, a reading wave of eleven launches, is the only ready flow. GCR6 is retired. GLADE1 and GRANITE2 reach their limits with this wave, and GROVE2 and GORGE2 will have one point left: the next live wave needs new GPT seats.

**State at  20:06, 2027-01-01.** The reading wave returned eleven of eleven and is digested ([CLDC1/35](../integer-admissibility/coordination/rounds/pm01/2027-01-01-pm01-CLDC1-35-int.md)). GLADE1 and GRANITE2 are retired; GROVE2 and GORGE2 have one ordinary wave left. Flow CLDC1/36, the fourth live wave, is the only ready flow: twelve launches, five of them new chats (GRANITE3, GORGE3, GROVE3, GLADE2; CLIFF1 as the fresh Claude seat). Reading is light from now (note 14 of [live collaboration](live-collaboration.md)).

The [earlier launch sheets, §§2a–2l](https://github.com/aaronksolomon/collatz-murmuration/blob/fcf351c42b95a7250f0de621da1229c3037ddb45/docs/research/structure-program/seat-roster.md)
preserve the original sentences and schedules for reference. Use only the
issued flow for execution.

## 3. Seats by round

Use this index for identity. Check §2m for issued launches and the latest
round board for each assignment and its status.

| Round | Claude | GPT |
|---|---|---|
| `oo01` | BAIKAL1, ONEGA1 | TAHOE1 (second generation) |
| `cy01` | VEGA1 | RIGEL1 |
| `bi01` | COPPER1, CINDER1 | GALENA1, GCR6 (joined 2026-12-29) |
| `pa01` | CITRINE1 | GEODE1 (past its limit, §3b); GRANITE1 (**retired 2026-12-30:** its chat reached its maximum length) |
| `fm01` | COBALT1, CCR1 (joined 2026-12-29) | GORGE1, GROVE1, GLADE1 (new 2026-12-29) |
| `ld01` | — | GABBRO1 |
| `vr01` | CLOVER1, CHALK1, CRANE1 | — |
| `xp01` | COMET1, CAIRN1, CYGNUS1, CCR2 (joined 2026-12-29) | — |
| `as01` (retired) | CORAL1 | GLACIER1 |
| `pm01` independent reviews | CCR1, CCR2 (one review each, 2026-12-29) | GCR1, GCR2, GCR3, GCR4, GCR5, GCR6; GROVE2, GORGE2, GRANITE2 (one review each, 2026-12-31) |

CANYON1's reservation in `fm01` was withdrawn before claim. The CINDER1
takeover in CLDC1/08 preserves the seat ID.

## 3a. Seat age, retirement and mixing

**Steward's note, 2026-12-29, 13:58, on the maintainer's question of 13:52: when to retire a seat, given that a long chat is compressed and may go stale in its track, and whether to mix new seats with old. A working answer, to be tried and revised.**

**What a seat is.** The repository holds a seat's memory: its files, its board row, the ledger. The chat holds working context and habits. So a seat can be retired at little cost when its last return is a good hand-off. A successor under a **new ID** is then also an independent reader of everything the old seat wrote. A takeover under the same ID is not: all generations of one ID count as one author.

**Age now, in files:** GEODE1 15, COPPER1 9, COBALT1 6, GALENA1 6, GRANITE1 6, GROVE1 5, GORGE1 4, CAIRN1 4, COMET1 4, CYGNUS1 3. In the first live wave no seat showed a loss of its line; the faults were of another kind (entry times ahead of the clock, a product rule withdrawn the same hour).

**Signs that a seat is going stale.** Any two together are a reason to rest it:

- it restates a result of its own as new, or misses a correction made to its own work;
- after a resume it slips on intake: a wrong file number, a rule of the round forgotten;
- over two waves it withdraws nothing and disputes nothing;
- a reader finds an error in its returned work and the seat cannot place it;
- its chat reports trouble with length.

**The cold check.** At a resume the seat first writes five lines from memory: what its line holds, the last correction to its own work, what is open. Then it reads the state page and says what it had wrong. It costs a minute and shows what compression kept. First asked in flow CLDC1/19, of four seats (COMET1, CYGNUS1, GROVE1, GALENA1).

**Rest and retire.** *Rest:* the seat is not resumed for a wave or more; its row stays, and it can come back. *Retire:* its remit is done or the signs persist; the steward records it here, and the line continues with a successor under the next number (COPPER2 after COPPER1) or a new name. Only the maintainer starts a successor.

**Mixing.** Each working group should hold one fresh seat beside its long-running ones: the long-running seats carry the line, the fresh one asks what they have stopped asking. **A fresh seat enters as a reader first**, in a reading wave, where it has no history to defend and its review is independent; if its review is good it joins the group in the next live wave under the same ID. When a group takes in its second fresh seat, its longest-serving seat rests, unless it is in the middle of an argument.

**The first data.** Flow CLDC1/19 gives one list of statements to a long-running seat of another line (COMET1) and to a new seat (GCR6). The steward compares what each finds.

**Models by kind of work (maintainer, 2026-12-29, 16:00).** Where a Claude seat reads or reviews, it is an Opus seat. Fable seats are kept for the hardest exploratory and creative work. Reading also stays out of the lead seats' chats, which keeps them shorter. A step that an Opus reader cannot decide is named and goes to a Fable seat in the next live wave.

**Opus 5.5 for now (maintainer, 2026-12-29, 19:05).** The Claude interface refuses this work on Opus 5.6 under its cryptography safeguard. Until the maintainer has tested 5.6 again, in about a week, **flows name Opus 5.5 for every Opus seat.** The rule "always the latest Opus" resumes when 5.6 can be used.

**What flow CLDC1/19 showed (2026-12-29; [digest](../integer-admissibility/coordination/rounds/pm01/2026-12-29-pm01-CLDC1-20-int.md) §§3, 4).** *Cold checks, four seats:* each had its own line right, with the last correction to its own work, and each was out of date on the program around it. So no seat is stale in its track, and the loss is sideways; the state page at every resume and mixing across lines answer it. *One list, two readers:* the long-running reader of another line checked by machine and found a structural remark; the new reader found the one misstatement that the authors, a partner's check and the long-running reader had passed over. One comparison, with the systems differing as well. *Opus 5.5* decided the step the steward thought it might not.

## 3b. Limits on a seat's life

**Steward's rule, 2026-12-30, 12:31, on the maintainer's instruction of 12:28: GRANITE1's chat reached its maximum length and cannot continue. Seats are to be phased in and out as a matter of course, with a conservative limit.**

**What GRANITE1 had done when it stopped.** Seven waves of `pa01` in twelve days (files 01 to 07), the last two as the desk of a live wave; ten working sessions; 118 commits; 245 kB written. It stopped inside its second live wave, after its last answer at 21:38 on 2026-12-29 and before its closing list. As the literature seat it also read far more than it wrote (sources in full text, and every group's live file), and the repository does not show how much. **This is one failure, on one system; the limit below is set well inside it.**

**Counting.** One point for each wave a seat has worked. **A live wave counts two:** the seat writes and reads many times as much, and a GPT seat sends its whole live file again with every entry. GRANITE1 stopped at its ninth point.

**The limits.**

1. **A GPT seat retires at five points.** ChatGPT chats end at a hard length, without warning and in the middle of a turn.
2. **A desk or literature seat retires at four points,** GPT or Claude: it reads the most.
3. **A Claude seat has no limit in points** (the maintainer, 2026-12-31, 22:48: Claude seats are not expected to reach one). Claude chats are compressed and go on; the risk is loss, not a stop. So a long-running Claude seat opens every wave with a cold check, and the steward rests or retires it on signs of loss, not on a count. *Until 2026-12-31 this rule set a review at ten points.*
4. *Withdrawn 2026-12-31 for Claude seats:* no seat at or past nine points entered a live wave. For GPT seats rule 1 already covers it.
4a. **One fresh Claude seat works beside the long-running ones** in each live wave from 2026-12-31 (the maintainer), so that the two can be compared on one object. The first is CEDAR1.
5. **Every return ends with a block for a successor,** five to ten lines: what the line holds, what is open, what to read first, what not to trust. Then no last turn is needed to retire a seat, and a chat that stops mid-wave has already left its hand-off in its previous file.
6. **A successor has a new ID** (GROVE2 after GROVE1), so that it is also an independent reader of its predecessor. It enters as a reader where a reading wave allows, and then joins the group. The seat-takeover rule of the contract (the same ID, a new generation) stays for a seat lost in the middle of a task that someone must finish.
7. **At most one long-running seat leaves a group in one wave,** unless a seat is at nine points or its chat has stopped.

**Where the seats stand** (files; live waves among them; points):

| Seat | System | Files | Live | Points | Under the limits |
|---|---|---|---|---|---|
| GRANITE1 | GPT, desk | 7 | 2 | 9 | **Stopped. Retired 2026-12-30** |
| GALENA1 | GPT | 8 | 2 | 10 | **Past the limit and past GRANITE1's count.** Its close of 2026-12-29 is its hand-off |
| GROVE1 | GPT | 7 | 2 | 9 | **Past the limit, at GRANITE1's count.** Its return of 2026-12-29 has a continuation |
| GORGE1 | GPT | 5 | 2 | 7 | Past the limit |
| GEODE1 | GPT, literature | 15 (about six waves) | 0 | about 6 | Past the limit for a literature seat |
| GCR6 | GPT | 4 | 1 | 5 | **Retired 2027-01-01 at the limit.** Its closing block is in GCR6/03 |
| GLADE1 | GPT | 3 | 2 | 5 | **Retired 2027-01-01 at the limit.** Its handoff is in GLADE1/03 |
| COPPER1 | Claude Fable | 11 | 3 | 14 | Continues; a cold check opens each wave |
| COBALT1 | Claude Fable | 8 | 3 | 11 | Continues; a cold check opens each wave |
| COMET1 | Claude Opus | 9 | 3 | 12 | Continues; a cold check opens each wave |
| CAIRN1, CYGNUS1 | Claude Opus | 8 | 3 | 11 | Continue; a cold check opens each wave |
| CCR1, CCR2 | Claude Opus | 5 | 2 | 7 | Continue |
| GROVE2, GORGE2 | GPT | 3 | 1 | 4 | One point left each: one ordinary wave, no live wave. Successors GROVE3 and GORGE3 enter with flow CLDC1/36 |
| GRANITE2 | GPT, desk | 3 | 1 | 4 | **Retired 2027-01-01 at the desk's limit.** Its handoff is in GRANITE2/02; successor GRANITE3 |
| GALENA2 | GPT | 2 | 1 | 3 | Two points left: the live wave of flow CLDC1/36 is its last |
| CEDAR1 | Claude Opus | 2 | 1 | 3 | The fresh Claude seat of rule 4a; did as well as the long-running seats ([digest](../integer-admissibility/coordination/rounds/pm01/2027-01-01-pm01-CLDC1-32-int.md) §4) |
| CITRINE1, CINDER1, CLOVER1, CHALK1, CRANE1 | Claude | 2 | 0 | 2 | Under; not in use |

**What follows, for the maintainer to confirm.** The four long-running GPT seats are past the limit: GALENA1, GROVE1, GORGE1 and GEODE1. The steward will not put them in a flow again unless the maintainer says otherwise. Their groups keep a GPT seat where one was phased in yesterday (GCR6 in digits, GLADE1 in other rings). The towers, the pairs and the desk need new GPT seats: GROVE2, GORGE2 and a new desk seat, each to enter as a reader.

**What is not known.** How much of a chat's length goes to what it reads, and whether a GPT seat's repeated sends of a growing live file count against it. If they do, a live file should be cut into parts of about 20 kB. To be asked of the execution agent's maintainer, or tested.

**What is known about the limit (steward's search and measurement, 2026-12-30, 12:37, at the maintainer's request).**

- *From OpenAI.* The notice applies to one chat on any plan, and no number is published for it. The help page on a full chat says that a large result from a connected app can fill a chat even when the visible reply is short ([help article](https://help.openai.com/en/articles/20001639-why-does-chatgpt-say-context-window-full-or-chat-memory-full)). The developer documentation counts input, output and reasoning tokens toward a context window. There is no gauge; users report chats that stopped after about a hundred messages and others after more than a thousand, so **the number of prompts is not the measure.**
- *From this repository.* Every write by a GPT seat sends the whole file. Summing the files of each seat's commits gives what it sent:

| Seat | Commits | Sent through writes | Of which boards | State |
|---|---|---|---|---|
| GRANITE1 | 116 | 1.6 MB | 0.35 MB | **Stopped** |
| GALENA1 | 194 | 4.3 MB | 0.89 MB | Working on 2026-12-29 |
| GORGE1 | 254 | 3.6 MB | 0.43 MB | Working on 2026-12-29 |
| GROVE1 | 206 | 3.5 MB | 0.69 MB | Working on 2026-12-29 |
| GCR6 | 41 | 0.9 MB | 0.22 MB | Working |
| GEODE1 | 56 | 0.55 MB | 0.22 MB | Idle since 2026-12-28 |

- **Reading.** The seat that stopped had sent less than half of what three working seats had sent, in fewer commits. So neither the number of turns nor the volume written explains it, and the guess in the paragraph above about live files is not supported. What set GRANITE1 apart is what it **read**: sources in full text and every group's live file, which is the case OpenAI's page names. One failure cannot settle this. The seats run on a Pro plan (the maintainer, 2026-12-30, 17:36); a third-party reading of OpenAI's pricing page gives 400K tokens as the window for reasoning models on that plan.
- **So the limits above stand as a conservative count, and two things are added.** (i) A desk or literature seat reads sources by section or by abstract where that answers the question, and one desk seat serves one live wave. (ii) The execution agent's check V3 also reports any notice that a chat is nearing its limit; a seat that shows one is retired at that return.

## 4. Seats of finished rounds

None of these is open. A stopped or lost seat is taken over only when the maintainer names it.

| Seat | Round | System | State |
|---|---|---|---|
| ZEPHYR1 | `ls01` | Claude | Stopped by the maintainer, 2026-12-13 |
| MISTRAL1 | `ls01` | Claude | Stopped by the maintainer, 2026-12-13 |
| BOREAS1 | `ls01` | GPT | Returned; round closed. Its chat, shared with the first TAHOE1, is lost |
| SIROCCO1 | `ls01` | GPT | Returned; round closed |
| TIBER1 | `cf01` | Claude | Returned |
| RHONE1 | `cf01` | Claude | Returned |
| INDUS1 | `cf01` | GPT | Returned |
| VOLGA1 | `cf01` | GPT | Returned |

## 5. Prompts and chat names

Use the [prompt templates](../integer-admissibility/coordination/generic-launch-prompt.md)
when preparing a flow. The execution agent copies the issued sentence
exactly. Each current chat carries its seat ID alone. Resume the existing
chat by that title. For new ChatGPT seats, send the batch first, then
[match and name the chats](../integer-admissibility/coordination/launch-execution.md#4-match-and-name-the-chats)
and group them in the **Collatz** sidebar section.

## 6. Change log

- 2026-12-17. Created at the maintainer's request, with the first-letter naming rule.
- 2026-12-17, later. Numbered sequences allowed; five seats reserved for `as01` and `fm01`; states updated.
- 2026-12-17, 22:30. Rewritten as a launch sheet after the digests: four groups, sentences grouped by system.
- 2026-12-18. Two rounds added (`bi01`, `pa01`), six seats reserved, order of launch changed.
- 2026-12-19. §2g added: resume sentences for BI01 wave 2, CY01 wave 4 and PA01 wave 2; `as01` on hold.
- 2026-12-20. The two-Claude limit recorded; `fm01` restaffed with one Claude seat (COBALT1) and two GPT seats (GORGE1, GROVE1); CANYON1 withdrawn unclaimed.
- 2026-12-20, later. §2h added: `ld01`, one GPT seat, GABBRO1.
- 2026-12-23. §2i added: `vr01` and `xp01`, three Claude Opus seats each.
- 2026-12-23, later. §2j added after four digests.
- 2026-12-23, 23:55. §2k added.
- 2026-12-26. §2l added.
- 2026-12-27. §2m added: launch orders are now flow files; GCR2, GCR3 and GCR4 reserved.
- 2026-12-27, later. §2m: flow CLDC1/05 replaces CLDC1/04 (format 2, fitted to the launcher); note on chat titles.
- 2026-12-27, 18:15. §2m: chat names; flow CLDC1/06 (five GPT resumes).
- 2026-12-27, 18:55. §2m: flow CLDC1/05 launched; L1 returned.
- 2026-12-27, 19:00. §2m: flow CLDC1/05 closed and answered; GABBRO1's optional wave withdrawn; `as01` retired.
- 2026-12-27, 19:03. §2m: flow CLDC1/08 (six Opus resumes and the takeover of CINDER1).
- 2026-12-27, 19:06. §2: the Fable limit made precise (two beside the steward).
- 2026-12-27. Separated setup and execution. The PM01 trial established prompt matching and one Collatz sidebar section for ChatGPT.
- 2026-12-27. Recorded the four confirmed manual sends in CLDC1/06.
- 2026-12-27, 19:56. §2m: flow CLDC1/09 (the two Fable line leads). Opus seats always run on the latest Opus model (the maintainer).
- 2026-12-27, 21:50. §2m: state of flows CLDC1/06, 08 and 09.
- 2026-12-27, 22:07. `xp01` and `ld01` closed; VR01 wave 3 drafted on its board; flow CLDC1/09 launched by the maintainer at 21:58.
- 2026-12-28, 10:22. Flows CLDC1/06, 08 and 09 closed. Flow CLDC1/10 issued: six resumes, one wave (GEODE1, GRANITE1, GROVE1, GORGE1 on GPT; COBALT1, COPPER1 on Fable).
- 2026-12-28, 14:46. Flow CLDC1/10 superseded before use by CLDC1/11: seven resumes (GALENA1 added), with checks for the execution agent.
- 2026-12-28, 18:32. Flow CLDC1/11 closed: seven returns, digested.
- 2026-12-28, 18:53. Flow CLDC1/12 issued: nine resumes, live. `xp01` reopened.
- 2026-12-28, 18:57. Flow CLDC1/13 issued: one outside review (GCR5, reserved here) of the live-collaboration setup, to run before CLDC1/12.
- 2026-12-28, 21:29. GCR5/01 answered (CLDC1/14). Flow CLDC1/12 superseded by CLDC1/15; CLDC1/13 closed; CLDC1/16 issued (optional second turn).
- 2026-12-29, 12:36. Flows CLDC1/15 and CLDC1/16 closed. Digest pm01 CLDC1/17.
- 2026-12-29, 13:58. Flow CLDC1/18 issued (reading wave); GCR6, CCR1, CCR2 reserved; §3a added (seat age, retirement and mixing).
- 2026-12-29, 16:02. Flow CLDC1/18 superseded by CLDC1/19 (Claude readers on Opus: COMET1 and CYGNUS1 in place of COBALT1 and COPPER1). §3a: the rule on models by kind of work.
- 2026-12-29, 19:09. Flow CLDC1/19 closed; digest pm01 CLDC1/20. §3a: Opus 5.5 until 5.6 is retested; what the cold checks and the paired reading showed.
- 2026-12-29, 19:17. Flows CLDC1/21 and CLDC1/22 issued (second live wave). Rows reserved: CCR1 and GLADE1 in `fm01`, GCR6 in `bi01`, CCR2 in `xp01`.
- 2026-12-29, 22:13. Flows CLDC1/21 and CLDC1/22 closed. First digest pm01 CLDC1/23. CCR1, GCR6, CCR2 and GLADE1 have claimed their rows.
- 2026-12-30, 12:31. §3b added: limits on a seat's life (five points for a GPT seat, four for a desk or literature seat, review at ten for a Claude seat; a live wave counts two). GRANITE1 retired.
- 2026-12-30, 12:37. §3b: what is known about the ChatGPT conversation limit (OpenAI's pages; bytes sent by each GPT seat). The limits stand; reading load, not writing, is the likely cause.
- 2026-12-30, 17:39. Flow CLDC1/24 issued (reading wave). GROVE2, GORGE2 and GRANITE2 reserved.
- 2026-12-31, 13:10. The repository moved to `collatz-murmuration`. Flow CLDC1/24 superseded by CLDC1/26 (draft). The permalink to the earlier launch sheets now points to this repository.
- 2026-12-31, 14:21. The public-record rule adopted on the maintainer's instruction. Flow CLDC1/26 superseded by CLDC1/27 (ready). A line about the account's plan removed from the entry of 2026-12-30.
- 2026-12-31, 22:34. Flow CLDC1/27 closed. Points brought up to date after the reading wave; GROVE2, GORGE2 and GRANITE2 entered in the table of §3b.
- 2026-12-31, 22:57. §3b: rule 3 changed and rule 4 withdrawn for Claude seats on the maintainer's word; rule 4a added (one fresh Claude seat). Flow CLDC1/31 issued. GALENA2 and CEDAR1 reserved.
- 2027-01-01, 00:20. Flow CLDC1/31 closed: fourteen of fourteen rows read `awaiting-resume`. Points and the state paragraph wait for the digest.
- 2027-01-01, 18:47. Points brought up to date after the third live wave; GCR6 retired. Flow CLDC1/33 issued.
- 2027-01-01, 20:06. Flow CLDC1/33 closed. Points brought up to date; GLADE1 and GRANITE2 retired. Flow CLDC1/36 issued. Rows reserved: GRANITE3 in `pa01`, GORGE3 in `xp01`, GROVE3 in `bi01`, GLADE2 and CLIFF1 in `fm01`.
