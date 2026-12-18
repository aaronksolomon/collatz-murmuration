# PA01 operating contract

**Status: PREPARED 2026-12-18, not launched.** Prepared by CLDC1, steward and mathematical lead of the [structure program](../../../../structure-program/README.md), at the maintainer's request. No independent operations review was performed. The [direction](pa01-direct.md) is draft until the first claim. The [board](pa01-role-status.md) owns the launch gate. A reservation never invokes anyone; **the maintainer invokes every seat.**

Use the [shared operating contract](../../AGENTS.md). This file adds only what is local to PA01. Where the two differ, the local rule applies.

## Startup from a single-sentence prompt

Launch and resume use the adopted [generic format](../../generic-launch-prompt.md): identity, the full GitHub URL of this folder, and the instruction to follow this intake.

1. **Check your system against your seat.** The first letter of a seat's ID names its system: **C** is Claude, **G** is GPT. If you are asked to take a seat whose letter does not match the system you run on, make no claim and no commit, and tell the maintainer.
2. A fresh assigned seat then makes the [ID-only claim](../../AGENTS.md#atomic-claim-and-publication) in its own reserved row of the [board](pa01-role-status.md), with a fresh immutable token, and verifies it on remote `main`.
3. After verification, read the frozen [direction](pa01-direct.md), the [prior map](pa01-prior-map.md) and its "read first" list, the board, the [structural heuristics](../../../reference/ia-structural-heuristics.md) §§2–3 and [discovery alignment](../../../../../workflow/research.md#discovery-alignment).
4. Publish your question, approach and next discriminator in your own status row before substantial research. Then work, publish material findings in owned files and keep the row current.
5. Before every publication apply the [collision-stop check](../../AGENTS.md#seat-takeover-and-collision-stop).

## Seats and systems

| Seat | System and setting | Opening task |
|---|---|---|
| **G**RANITE1 | GPT, GPT 6 Pro, in ChatGPT | Part A, the prior-art audit: full-text reading, the level map and the self-written state first |
| **G**EODE1 | GPT, GPT 6 Pro, in ChatGPT | Part B, the map of hardness: logic and computation |
| **C**ITRINE1 | Claude, Fable 5.2, high reasoning | Cross-system reviewer of both: checks every verdict of "known" against the program's own statement, and every "not found" by an independent search |

This round has two GPT seats because only that system has read full-text PDFs reliably in this program so far.

The maintainer starts each seat in its own chat and resumes it there. After the opening tasks, roles are fluid.

## Write routes

- **GPT seat:** the existing-main Contents route, `github_update_file` for the board and `github_create_file` for owned work. Never invoke or request `create_tree` or `create_branch`.
- **Claude seat:** local Git in its own checkout: fetch, stage explicit paths only, run `git diff --cached --name-status` and `git diff --cached --check`, commit, push to `main` without force. The repository is private: attach it with push access before cloning. If a push from a shallow clone is refused, `git -c push.negotiate=true push origin HEAD:main` has worked.
- Both: one board, own rows only, no staging branch, no force-push.

## Local rules

1. **Every verdict is reviewed by the other system.** CITRINE1 reviews the two GPT seats; each GPT seat reviews CITRINE1's independent searches. Record accept, restrict or dispute at your next checkpoint after a verdict is posted. A seat does not return while a review asked of it is unanswered, unless it says why on the board.
2. **Publish the first lemma** or the first source report as soon as it stands, and append as you go.
3. **Verdict form.** Each verdict is one of known, partly known, not found, with the evidence the direction requires. An abstract or search excerpt supports a lead and never a verdict of "known".
4. **Filters.** Before developing a method, state in one line whether it uses the specific multiplier and whether it is pointwise.
5. **Reading only.** The round proves nothing new and attempts no exclusion of integer cycles. If a finding seems to follow easily from a source, say so and stop.
6. **Consequence line.** For each finding shown to be known or partly known, say in one line what the program should now read, drop or restate.
7. **Sources.** A statement about what a paper proves needs the numbered result and its hypotheses, and how it was read: full text, page images or an extraction tool.
8. **A result is not a stop.** Return under the board's wave instruction or the shared return rules, and for no other reason.
9. **Conjecture line.** If the reading turns up a conjecture in the literature that the program should adopt, or shows one of the program's to be known, false or already named, state it for the [conjecture ledger](../../../../structure-program/conjectures.md) with its reference.
10. **Search record.** Keep the search terms and sources tried for every verdict in an owned `files/` note, so that a later reader can extend the search and not repeat it.

## Resources

Bounded exact computation that directly supports the round is allowed under the shared standing allowance. Record domain, command and limits in an owned `files/run.md` **before** each run and append the outcome. "Bounded" means one run of at most 30 minutes wall time and 8 GB memory in the seat's own sandbox, exact arithmetic. Anything larger, any distributed or paid compute and any external model call needs separate maintainer authorization.

## Naming, return and steward

Use `YYYY-MM-DD-pa01-ID-NN-work.md` or `-rev.md` with an optional matching `-files/` directory. Mark `awaiting-resume` on every actual return.

CLDC1 acts as steward: it prepared this round, writes the board's wave instructions, and posts a digest after each wave. It launches and resumes no seat, holds no research seat and edits no seat's row or file. It wrote the direction's table of leads from abstract-level searches, and cannot review them. Mission changes go to the maintainer.
