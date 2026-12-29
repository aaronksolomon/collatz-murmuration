# Structure program — entry point

Updated: 2026-12-27 (America/Los_Angeles). Maintained by the program's steward, currently CLDC1.

This folder holds the **program-level documents** of the exploratory Collatz program that the maintainer adopted on 2026-12-15. Its remit, in his words: "find the route to the necessary (likely highly novel and very challenging) mathematical structures to start to understand the behavior of these sequences and this problem in the broadest possible frame (not even to approach proving things)."

It exists so that the program can be handed to another agent. Everything a successor needs is here or linked from here; nothing essential lives only in a chat.

## Read in this order

| Document | What it holds |
|---|---|
| [Program map](program-map.md) | The thesis, the five directions, what is parked, the filters, and the maintainer's governing remarks. **The authority for what the program is pursuing.** |
| [Findings](findings.md) | What the rounds have established so far, each with its source and review state |
| [Seat roster and launch workflows](seat-roster.md) | Seat IDs, their systems and the issued flows |
| [Launch setup](../integer-admissibility/coordination/flow-format.md) | The steward or another designated agent writes, validates and hands off the flow. |
| [Launch execution](../integer-admissibility/coordination/launch-execution.md) | The execution agent stages approved drafts, verifies the sent chats, organizes them and checks returns. |
| [Conjecture ledger](conjectures.md) | The program's falsifiable statements about the integers, each with its test, controls and what is proved toward it |
| [Open ideas](open-ideas.md) | The lead's running list of conjectures, reframings and leads not yet in a round. Unreviewed |
| [Steward handoff](steward-handoff.md) | The steward's role, the working rules, the state of every round and seat, the next actions in order, and the open gaps |

## Where everything else lives

- **Round records** (directions, boards, seat work, reviews, steward digests) stay in the coordination rounds folder, [`integer-admissibility/coordination/rounds/`](../integer-admissibility/coordination/rounds/), under the [coordination contract](../integer-admissibility/coordination/AGENTS.md). The rounds of this program are `ls01`, `cf01`, `oo01`, `cy01`, `ts01`, `pm01`, `as01`, `fm01`, `bi01` and `pa01`, `ld01`, `vr01`, `xp01`.
- **Frame documents** are drafted in a round folder and are copied here, as maintained documents, once a round has reviewed them. The first, for direction D3, is still a draft: [AS01 CLDC1/01](../integer-admissibility/coordination/rounds/as01/2026-12-15-as01-CLDC1-01-prop.md), corrected by the [AS01 direction](../integer-admissibility/coordination/rounds/as01/as01-direct.md).
- **A one-page picture** of the map is on a Claude whiteboard titled "Collatz program map", outside the repository. The [program map](program-map.md) §4 carries the same picture.

## Relation to the rest of the repository

This program does not replace the integer-admissibility strategy selected by the [IA direction pointer](../integer-admissibility/directions/integer-admissibility-directions.md). It is a separate, wider line that the maintainer opened after the LR03 review. It uses the coordination machinery and the repository's contracts unchanged. It attempts no exclusion of integer cycles.

## Keeping this folder current

The steward updates these documents whenever a wave is digested, a direction is opened, changed or parked, or the maintainer gives a governing instruction. Each carries an `Updated:` line and a change log. Dated originals in the round folders are never rewritten; these documents summarise and point to them.

## Change log

- 2026-12-27. Added separate entry points for launch setup and execution.

**Added 2026-12-28.** Two pages that every seat of a live wave reads first: [live collaboration](live-collaboration.md), the maintainer's direction on how seats work together, and [the state of the mathematics](state-of-the-mathematics.md), one page of shared context with open questions for anyone, rewritten by the steward each wave.
