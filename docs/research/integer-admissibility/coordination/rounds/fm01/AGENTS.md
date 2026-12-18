# FM01 operating contract

**Status: PREPARED 2026-12-17, not launched.** Prepared by CLDC1, steward and mathematical lead of the [structure program](../../../../structure-program/README.md), at the maintainer's request. No independent operations review was performed. The [direction](fm01-direct.md) is draft until the first claim. The [board](fm01-role-status.md) owns the launch gate. A reservation never invokes anyone; **the maintainer invokes every seat.**

Use the [shared operating contract](../../AGENTS.md). This file adds only what is local to FM01. Where the two differ, the local rule applies.

## Startup from a single-sentence prompt

Launch and resume use the adopted [generic format](../../generic-launch-prompt.md): identity, the full GitHub URL of this folder, and the instruction to follow this intake.

1. **Check your system against your seat.** The first letter of a seat's ID names its system: **C** is Claude, **G** is GPT. If you are asked to take a seat whose letter does not match the system you run on, make no claim and no commit, and tell the maintainer.
2. A fresh assigned seat then makes the [ID-only claim](../../AGENTS.md#atomic-claim-and-publication) in its own reserved row of the [board](fm01-role-status.md), with a fresh immutable token, and verifies it on remote `main`.
3. After verification, read the frozen [direction](fm01-direct.md), the [prior map](fm01-prior-map.md) and its "read first" list, the board, the [structural heuristics](../../../reference/ia-structural-heuristics.md) §§2–3 and [discovery alignment](../../../../../workflow/research.md#discovery-alignment).
4. Publish your question, approach and next discriminator in your own status row before substantial research. Then work, publish material findings in owned files and keep the row current.
5. Before every publication apply the [collision-stop check](../../AGENTS.md#seat-takeover-and-collision-stop).

## Seats and systems

| Seat | System and setting | Opening task |
|---|---|---|
| **C**OBALT1 | Claude, Fable 5.2, high reasoning | Question 1: the census without carries. Holds the table for systems without carries |
| **C**ANYON1 | Claude, Fable 5.2, high reasoning | Question 2: the same columns with carries. Holds the table for systems with carries |
| **G**ROVE1 | GPT, GPT 6 Pro, in ChatGPT | The literature of the family in full text; question 3, criticality; cross-system reviewer of both tables |

The maintainer starts each seat in its own chat and resumes it there. After the opening tasks, roles are fluid.

## Write routes

- **GPT seat:** the existing-main Contents route, `github_update_file` for the board and `github_create_file` for owned work. Never invoke or request `create_tree` or `create_branch`.
- **Claude seat:** local Git in its own checkout: fetch, stage explicit paths only, run `git diff --cached --name-status` and `git diff --cached --check`, commit, push to `main` without force. The repository is private: attach it with push access before cloning. If a push from a shallow clone is refused, `git -c push.negotiate=true push origin HEAD:main` has worked.
- Both: one board, own rows only, no staging branch, no force-push.

## Local rules

1. **Seats review each other.** Each consequential claim needs a review from the other system: GROVE1 reviews the Claude seats, and a Claude seat reviews GROVE1. The second Claude seat is the third reader. A table entry is a claim. Record accept, restrict or dispute at your next checkpoint after it is posted. A seat does not return while a review asked of it is unanswered, unless it says why on the board.
2. **Publish the first lemma** or the first source report as soon as it stands, and append as you go.
3. **Scope label and fixed columns.** Every claim names its system. Tables use the columns of the direction, in its order, so that they can be merged. An entry found by enumeration gives its bound.
4. **Filters.** Before developing a method, state in one line whether it uses the specific multiplier and whether it is pointwise.
5. **Exploration only.** The round attempts no exclusion of integer cycles. A seat that finds itself doing so stops and records why. Counts of cycles of other maps are measurements for the table.
6. **The prediction test.** At return say, for each column you filled, whether it distinguishes two systems of different behaviour. A column that does not is reported as such.
7. **Sources.** A statement about what a paper proves needs the numbered result and its hypotheses, and how it was read: full text, page images or an extraction tool.
8. **A result is not a stop.** Return under the board's wave instruction or the shared return rules, and for no other reason.
9. **Conjecture line.** Every return states at least one falsifiable conjecture about the integers that the wave's work suggests: its exact statement and scope, the test that could refute it, the controls it was run against, and what is proved toward it. If the work suggests none, say why. The steward enters these in the [conjecture ledger](../../../../structure-program/conjectures.md).
10. **Prior-art line.** For each main finding say where you searched and what you found: known, with the numbered result; partly known; or not found, with the search. "Not found" is a statement about a search and is never a claim of novelty.

## Resources

Bounded exact computation that directly supports the round is allowed under the shared standing allowance. Record domain, command and limits in an owned `files/run.md` **before** each run and append the outcome. "Bounded" means one run of at most 30 minutes wall time and 8 GB memory in the seat's own sandbox, exact arithmetic, and at most eight such runs for one seat in one wave. Anything larger, any distributed or paid compute and any external model call needs separate maintainer authorization.

## Naming, return and steward

Use `YYYY-MM-DD-fm01-ID-NN-work.md` or `-rev.md` with an optional matching `-files/` directory. Mark `awaiting-resume` on every actual return.

CLDC1 acts as steward: it prepared this round, writes the board's wave instructions, and posts a digest after each wave. It launches and resumes no seat, holds no research seat and edits no seat's row or file. It wrote the direction's table of known systems and the tower, and cannot review them. Mission changes go to the maintainer.
