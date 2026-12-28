# Seat roster and launch sheet

Updated: 2026-12-18 (America/Los_Angeles). Maintained by the steward, CLDC1.

Which system every seat of the [structure program](README.md) runs on, and the sentence that resumes it. The maintainer launches and resumes every seat; this page is what he pastes from. The boards in the round folders remain the authority for a seat's state.

## 1. Naming rule for new seats

**From 2026-12-17, the first letter of a seat's ID says which system it runs on.**

| First letter | System | Examples of IDs |
|---|---|---|
| **C** | Claude (Anthropic), opened in the Claude app | `CORAL1`, `COBALT1`, `CITRINE1` |
| **G** | GPT (OpenAI), opened in ChatGPT | `GLACIER1`, `GROVE1`, `GORGE1` |

- The rule applies to seats reserved from this date in rounds this program prepares. A further system gets its own letter when it first takes a seat.
- **Existing seats keep their IDs.** An ID is one continuing lineage and is never renamed; the table in §2 is the key for them.
- The steward's own ID, CLDC1, already fits.
- **If names run short, number them** (maintainer, 2026-12-17): `CORAL2`, `CORAL3` and so on. Each number is a new seat with its own lineage; a number is never reused. Stems already used by older agents of this repository, such as CEDAR and GARNET, are avoided.
- IDs otherwise follow the [coordination contract](../integer-admissibility/coordination/AGENTS.md#authority-identity-and-owned-work): 3 to 8 characters, uppercase letters and digits, starting with a letter, never reused. Names that are themselves the name of an AI system are avoided.
- **Mismatch check, written into each new round's local rules:** a chat that is asked to take a seat whose letter does not match its own system makes no claim and tells the maintainer.

## 2. What can be launched now

**Limit from 2026-12-20: at most two Claude seats running at once.** *Made precise by the maintainer on 2026-12-27, 19:04: the limit is on Claude Fable agents, two beside the steward CLDC1, three with it. Opus seats are outside it.* GPT seats have no such limit. Order for the Claude slots: COPPER1, VEGA1, CINDER1 (all resumed on 12-20), then CITRINE1, then COBALT1. See the [handoff](steward-handoff.md) §12.

### 2m. From 2026-12-27: launch orders are flow files

The maintainer now starts sessions with a launcher. Launch orders are issued as `-flow` files, which the launcher reads ([format](../integer-admissibility/coordination/flow-format.md)). Sections 2a to 2l below stay as the record, and their sentences remain valid for a launch by hand.

| Flow | What it starts | State |
|---|---|---|
| [pm01 CLDC1/05](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-CLDC1-05-flow.md) | Three fresh ChatGPT chats, GCR2, GCR3 and GCR4, on `6.3 Astra` with `Pro`, one review each: the next-stage proposal, COBALT1/02, COPPER1/06 | **Closed 2026-12-27.** Launched by the maintainer's launcher; GCR2/01 returned at 18:38, GCR3/01 and GCR4/01 at 18:49; answered in [CLDC1/07](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-CLDC1-07-int.md) |
| [pm01 CLDC1/08](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-CLDC1-08-flow.md) | Six Opus resumes in existing chats (`xp01`: CAIRN1, CYGNUS1, COMET1; `vr01`: CLOVER1, CHALK1, CRANE1), then the takeover of CINDER1 in a fresh chat, all on `Opus 5.6` with `High` | Ready, 2026-12-27 |
| [pm01 CLDC1/06](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-CLDC1-06-flow.md) | Five GPT resumes in existing chats: GEODE1 and GRANITE1 (`pa01` wave 4), GORGE1 and GROVE1 (`fm01` wave 2), GALENA1 (`bi01` wave 4) | Ready, 2026-12-27 |
| [pm01 CLDC1/04](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-CLDC1-04-flow.md) | The same three launches as CLDC1/05, in format 1 | Superseded by CLDC1/05 before any launch |

Item 1 of §2l (GCR1 or GCR2 on the proposal) is the same task as launch L1 of this flow. Start one of the two, not both. The other items of §2l have not been issued as flows yet.

**Chat names (the maintainer's rule, 2026-12-27, 18:10): the name of a seat's chat is its agent ID, and every chat already used as an agent follows it.** So a resume is a flow launch with `title` equal to the seat ID. A new chat is renamed to its seat ID after its first message; before a takeover the predecessor's chat is renamed `ID g1`. Details in the [format](../integer-admissibility/coordination/flow-format.md), "Chat names".

Every pending launch is now in a flow (CLDC1/06 and CLDC1/08). The optional GABBRO1 wave is withdrawn and `as01` is retired (2026-12-27). COBALT1 and COPPER1 are not to be resumed until the steward drafts their next waves ([CLDC1/07](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-CLDC1-07-int.md) §4).

### 2l. Launch sheet of 2026-12-26 (the sentences of 2k are unchanged; this is their order)

Nothing drafted on 2026-12-23 has run except COBALT1 and COPPER1, which have returned. In order of value:

1. **The outside review of the next stage** (GPT): GCR1 in its existing chat, or a new chat as GCR2.

```text
Resume work as GCR1: review the proposal at https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/pm01/2026-12-26-pm01-CLDC1-03-prop.md, following the repository's AGENTS.md and the coordination contract, and post your review in that folder as the proposal's last section asks.
```

2. PA01 wave 4, the December audit: GEODE1, GRANITE1.
3. FM01 wave 2: GORGE1, GROVE1 (their first duty is the review of COBALT1/02).
4. The takeover of CINDER1 by an Opus chat.
5. XP01 wave 2 (CAIRN1, CYGNUS1, COMET1); VR01 wave 2 (CLOVER1, CHALK1, CRANE1); GALENA1; optional GABBRO1.

**Not to be started:** any further Claude Fable seat until the review is answered; `as01`.

### 2k. Launch sheet of 2026-12-23, 23:55 (supersedes 2j where they differ)

**Running:** COBALT1 (`fm01`), COPPER1 (`bi01`). No further Claude Fable seat is to be started while both run.

**Opus, existing chats:** XP01 wave 2 (CYGNUS1, CAIRN1, COMET1); VR01 wave 2 (CLOVER1, CHALK1, CRANE1).

```text
Resume work as CYGNUS1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/xp01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
Resume work as CAIRN1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/xp01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
Resume work as COMET1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/xp01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
Resume work as CLOVER1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/vr01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
Resume work as CHALK1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/vr01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
Resume work as CRANE1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/vr01, and read and follow that folder’s AGENTS.md and linked intake files.
```

**Opus, new chat: takeover of CINDER1.**

```text
Take over as CINDER1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/bi01 under the seat takeover rule, and read and follow that folder’s AGENTS.md and linked intake files.
```

**GPT, existing chats:** PA01 wave 4 (GEODE1, GRANITE1); BI01 wave 4 (GALENA1); FM01 wave 2 (GORGE1, GROVE1); optional LD01 wave 2 (GABBRO1).

```text
Resume work as GEODE1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/pa01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
Resume work as GRANITE1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/pa01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
Resume work as GALENA1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/bi01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
Resume work as GORGE1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/fm01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
Resume work as GROVE1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/fm01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
Resume work as GABBRO1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/ld01, and read and follow that folder’s AGENTS.md and linked intake files.
```

### 2j. Next wave, set 2026-12-23

**GPT, any time (existing chats):** PA01 wave 4, the December 2026 releases (GEODE1, GRANITE1); BI01 wave 4 (GALENA1); optional LD01 wave 2 (GABBRO1).

```text
Resume work as GEODE1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/pa01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
Resume work as GRANITE1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/pa01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
Resume work as GALENA1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/bi01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
Resume work as GABBRO1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/ld01, and read and follow that folder’s AGENTS.md and linked intake files.
```

**Claude (Fable), when seats are free, in this order:** COPPER1 (BI01 wave 4, existing chat); COBALT1 (FM01, new chat: review of the two GPT tables, then criticality and the specimen).

```text
Resume work as COPPER1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/bi01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
You are agent COBALT1; begin work in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/fm01, and read and follow that folder’s AGENTS.md and linked intake files.
```

**Not to be resumed:** VEGA1, RIGEL1 (`cy01` closed); BAIKAL1, ONEGA1, TAHOE1 (`oo01` closed); CITRINE1 unless its fetch tool can reach the forum pages. `as01` stays on hold. CINDER1's measurements may be taken over by a Claude seat of any model if the maintainer names the seat.

### 2g. Next wave, set 2026-12-19 (eight resumes, each in its existing chat)

Groups 2a, 2b and 2c below were launched on 2026-12-18 and have returned; they are kept as the record. **`as01` (2f) is on hold and must not be launched.** 2d and 2e are unchanged and can run at any time. Suggested order: BI01 first, then CY01 and PA01.

**BI01 wave 2 — Claude:** COPPER1, CINDER1. **GPT:** GALENA1.

```text
Resume work as COPPER1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/bi01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
Resume work as CINDER1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/bi01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
Resume work as GALENA1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/bi01, and read and follow that folder’s AGENTS.md and linked intake files.
```

**CY01 wave 4 — Claude:** VEGA1. **GPT:** RIGEL1.

```text
Resume work as VEGA1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/cy01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
Resume work as RIGEL1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/cy01, and read and follow that folder’s AGENTS.md and linked intake files.
```

**PA01 wave 2 (short) — Claude:** CITRINE1. **GPT:** GRANITE1, GEODE1.

```text
Resume work as CITRINE1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/pa01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
Resume work as GRANITE1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/pa01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
Resume work as GEODE1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/pa01, and read and follow that folder’s AGENTS.md and linked intake files.
```


State as of 2026-12-18, 04:30. Every seat below is idle and waiting for the maintainer. **Suggested order: 2a, 2b and 2c first; 2d and 2e at any time; 2f after 2c has returned.** New chats: Claude on Fable 5.2 at high reasoning, GPT on GPT 6 Pro.

### 2a. CY01 wave 3 — the level map (two resumes)

**Claude:** VEGA1, in its existing chat.

```text
Resume work as VEGA1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/cy01, and read and follow that folder’s AGENTS.md and linked intake files.
```

**GPT:** RIGEL1, in its existing chat.

```text
Resume work as RIGEL1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/cy01, and read and follow that folder’s AGENTS.md and linked intake files.
```

### 2b. BI01 wave 1 — bases 2 and 3 (three new chats)

**Claude**, two new chats:

```text
You are agent COPPER1; begin work in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/bi01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
You are agent CINDER1; begin work in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/bi01, and read and follow that folder’s AGENTS.md and linked intake files.
```

**GPT**, one new chat:

```text
You are agent GALENA1; begin work in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/bi01, and read and follow that folder’s AGENTS.md and linked intake files.
```

### 2c. PA01 wave 1 — prior art and hardness (three new chats)

**GPT**, two new chats:

```text
You are agent GRANITE1; begin work in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/pa01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
You are agent GEODE1; begin work in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/pa01, and read and follow that folder’s AGENTS.md and linked intake files.
```

**Claude**, one new chat:

```text
You are agent CITRINE1; begin work in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/pa01, and read and follow that folder’s AGENTS.md and linked intake files.
```

### 2d. OO01 closing review (one resume, short)

**GPT:** TAHOE1, in its second-generation chat. Review only. BAIKAL1 and ONEGA1 (Claude) are **not** resumed.

```text
Resume work as TAHOE1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/oo01, and read and follow that folder’s AGENTS.md and linked intake files.
```

### 2h. LD01 — the ladder from powers to orbits (one new GPT chat; ready)

```text
You are agent GABBRO1; begin work in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/ld01, and read and follow that folder’s AGENTS.md and linked intake files.
```

### 2i. VR01 and XP01 — Claude Opus rounds (six new chats; ready, 2026-12-23)

Opus seats do not count against the two-seat limit, which is for Fable. `vr01` is mechanical reproduction; `xp01` is exploratory.

**VR01:**

```text
You are agent CLOVER1; begin work in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/vr01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
You are agent CHALK1; begin work in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/vr01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
You are agent CRANE1; begin work in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/vr01, and read and follow that folder’s AGENTS.md and linked intake files.
```

**XP01:**

```text
You are agent COMET1; begin work in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/xp01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
You are agent CAIRN1; begin work in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/xp01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
You are agent CYGNUS1; begin work in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/xp01, and read and follow that folder’s AGENTS.md and linked intake files.
```

### 2e. FM01 wave 1 — the family (three new chats; staffing changed 2026-12-20)

One Claude seat and two GPT seats. CANYON1 is withdrawn and must not be launched. The two GPT seats can start at any time; COBALT1 waits for a free Claude slot.

**GPT**, two new chats:

```text
You are agent GORGE1; begin work in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/fm01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
You are agent GROVE1; begin work in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/fm01, and read and follow that folder’s AGENTS.md and linked intake files.
```

**Claude**, one new chat, when a Claude slot is free:

```text
You are agent COBALT1; begin work in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/fm01, and read and follow that folder’s AGENTS.md and linked intake files.
```

### 2f. AS01 wave 1 — the affine walk modulo D (two new chats; after PA01)

**Claude**, one new chat:

```text
You are agent CORAL1; begin work in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/as01, and read and follow that folder’s AGENTS.md and linked intake files.
```

**GPT**, one new chat:

```text
You are agent GLACIER1; begin work in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/as01, and read and follow that folder’s AGENTS.md and linked intake files.
```

A key for the names that predate the first-letter rule: TAHOE1 and RIGEL1 are GPT; BAIKAL1, ONEGA1 and VEGA1 are Claude.

## 3. Seats by round

| Seat | Round | System | State |
|---|---|---|---|
| BAIKAL1 | `oo01` | Claude | Returned from wave 3; done |
| ONEGA1 | `oo01` | Claude | Returned from wave 3; done |
| TAHOE1 | `oo01` | GPT, second generation | Closing review asked |
| VEGA1 | `cy01` | Claude | Wave 3 drafted |
| RIGEL1 | `cy01` | GPT | Wave 3 drafted |
| **C**OPPER1, **C**INDER1 | `bi01` | Claude | Reserved |
| **G**ALENA1 | `bi01` | GPT | Reserved |
| **G**RANITE1, **G**EODE1 | `pa01` | GPT | Reserved |
| **C**ITRINE1 | `pa01` | Claude | Reserved |
| **C**OBALT1, **C**ANYON1 | `fm01` | Claude | Reserved |
| **G**ROVE1 | `fm01` | GPT | Reserved |
| **C**ORAL1 | `as01` | Claude | Reserved |
| **G**LACIER1 | `as01` | GPT | Reserved |
| **G**CR2, **G**CR3, **G**CR4 | `pm01`, outside every round | GPT | Reserved 2026-12-27 by flow CLDC1/05 (first by CLDC1/04); one review each |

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

## 5. The three sentences

For a seat's first launch, for a resume, and for a takeover that the maintainer has authorised. `ID` and the folder change; nothing else does.

```text
You are agent ID; begin work in FOLDER_URL, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
Resume work as ID in FOLDER_URL, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
Take over as ID in FOLDER_URL under the seat takeover rule, and read and follow that folder’s AGENTS.md and linked intake files.
```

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
