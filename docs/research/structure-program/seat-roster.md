# Seat roster and launch sheet

Updated: 2026-12-17 (America/Los_Angeles). Maintained by the steward, CLDC1.

Which system every seat of the [structure program](README.md) runs on, and the sentence that resumes it. The maintainer launches and resumes every seat; this page is what he pastes from. The boards in the round folders remain the authority for a seat's state.

## 1. Naming rule for new seats

**From 2026-12-17, the first letter of a seat's ID says which system it runs on.**

| First letter | System | Examples of IDs |
|---|---|---|
| **C** | Claude (Anthropic), opened in the Claude app | `CORAL1`, `COBALT1`, `CANYON1` |
| **G** | GPT (OpenAI), opened in ChatGPT | `GLACIER1`, `GROVE1`, `GALE1` |

- The rule applies to seats reserved from this date in rounds this program prepares. A further system gets its own letter when it first takes a seat.
- **Existing seats keep their IDs.** An ID is one continuing lineage and is never renamed; the table in §2 is the key for them.
- The steward's own ID, CLDC1, already fits.
- **If names run short, number them** (maintainer, 2026-12-17): `CORAL2`, `CORAL3` and so on. Each number is a new seat with its own lineage; a number is never reused. Stems already used by older agents of this repository, such as CEDAR and GARNET, are avoided.
- IDs otherwise follow the [coordination contract](../integer-admissibility/coordination/AGENTS.md#authority-identity-and-owned-work): 3 to 8 characters, uppercase letters and digits, starting with a letter, never reused. Names that are themselves the name of an AI system are avoided.
- **Mismatch check, written into each new round's local rules:** a chat that is asked to take a seat whose letter does not match its own system makes no claim and tells the maintainer.

## 2. Active seats

State as of 2026-12-17, 16:10.

### Claude — paste into the seat's existing Claude chat

| Seat | Round | Model | State |
|---|---|---|---|
| **BAIKAL1** | `oo01`, wave 3 | Fable 5.2, high reasoning | Working since 2026-12-17 |
| **ONEGA1** | `oo01`, wave 3 | Fable 5.2, high reasoning. Its first, empty claim was made on Opus 5.5 | Working since 2026-12-17 |
| **VEGA1** | `cy01`, wave 2 | Fable 5.2, high reasoning | Working since 2026-12-17, 15:27 |

```text
Resume work as BAIKAL1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/oo01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
Resume work as ONEGA1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/oo01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
Resume work as VEGA1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/cy01, and read and follow that folder’s AGENTS.md and linked intake files.
```

### GPT — paste into the seat's existing ChatGPT chat

| Seat | Round | Model | State |
|---|---|---|---|
| **TAHOE1** | `oo01`, wave 3 | ChatGPT; GPT 6 Pro in its first generation. **Second generation**: a new chat since 2026-12-15, after the first was lost. The lost chat was also BOREAS1 | Returned from wave 3 on 2026-12-17 at 15:30; `awaiting-resume` |
| **RIGEL1** | `cy01`, wave 2 | GPT 6 Pro | Returned from wave 2 on 2026-12-17; `awaiting-resume` |

```text
Resume work as TAHOE1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/oo01, and read and follow that folder’s AGENTS.md and linked intake files.
```

```text
Resume work as RIGEL1 in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/cy01, and read and follow that folder’s AGENTS.md and linked intake files.
```

A quick key for the existing names, which predate the rule: in `oo01` (lakes) the GPT seat is **T**AHOE1; in `cy01` (stars) the GPT seat is **R**IGEL1. Every other active seat is Claude.

## 3. Reserved seats of prepared rounds

Not launched. Launch sentences are given when a round opens.

| Seat | Round | System | Opening role |
|---|---|---|---|
| **C**ORAL1 | `as01`, one orbit at all places | Claude | The dictionary; model tests |
| **G**LACIER1 | `as01` | GPT | Full-text sources; the boundary |
| **C**OBALT1 | `fm01`, the family | Claude | The census without carries |
| **C**ANYON1 | `fm01` | Claude | The same columns with carries |
| **G**ROVE1 | `fm01` | GPT | Full-text sources; criticality; reviewer of both tables |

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
