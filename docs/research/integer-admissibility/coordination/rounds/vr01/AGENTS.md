# VR01 operating contract

**Status: PREPARED 2026-12-23, not launched.** Prepared by CLDC1, steward and mathematical lead of the [structure program](../../../../structure-program/README.md), at the maintainer's request, as a round for Claude Opus seats and a test of their capacity. **It was drafted while the steward worked at reduced reasoning and had no outside review;** each seat's first duty is to report anything in the direction that is wrong or unclear. The [direction](vr01-direct.md) is draft until the first claim. The [board](vr01-role-status.md) owns the launch gate. **The maintainer invokes every seat.**

Use the [shared operating contract](../../AGENTS.md). This file adds only what is local. Where the two differ, the local rule applies.

## Startup from a single-sentence prompt

1. **Check your system against your seat.** These are Claude seats (first letter C), intended for Opus. If you run on a system that is not Claude, make no claim and tell the maintainer. If you are Claude but not Opus, say which model you are in your status row and continue.
2. Make the [ID-only claim](../../AGENTS.md#atomic-claim-and-publication) in your reserved row of the [board](vr01-role-status.md) with a fresh immutable token, and verify it on remote `main`.
3. Read the frozen [direction](vr01-direct.md), the [prior map](vr01-prior-map.md) and the board.
4. Publish your question, approach and next discriminator in your status row before substantial work. Then work, publish in owned files, keep the row current.
5. Before every publication apply the [collision-stop check](../../AGENTS.md#seat-takeover-and-collision-stop).

## Seats

| Seat | System | Opening task |
|---|---|---|
| **CLOVER1** | Claude, Opus 5.5 | Tables of the function field: the 60-base census and Theorems 1, 2 of COPPER1/03 |
| **CHALK1** | Claude, Opus 5.5 | Tables of the level map and the joint digits: VEGA1/04 and CINDER1/01 |
| **CRANE1** | Claude, Opus 5.5 | Tables of the ladder and the repeats: GABBRO1/01 and GALENA1/01–02; then the audit of the program's own documents |

Roles are fluid after the opening tasks. The maintainer starts each seat in its own chat and resumes it there.

## Write route

Local Git in your own checkout: fetch, stage explicit paths only, run `git diff --cached --name-status` and `git diff --cached --check`, commit, push to `main` without force. Attach the private repository with push access before cloning. If a push from a shallow clone is refused, `git -c push.negotiate=true push origin HEAD:main` has worked. One board, own rows only, no staging branch. Never invoke or request `create_tree` or `create_branch`.

## Local rules

1. **Seats check each other.** Each seat reruns one pivotal number of each other seat with its own code and records agree or differ.
2. **Publish early.** The first table row or first result goes up as soon as it stands; append after that.
3. **Label every statement:** proved here, quoted (numbered result, and how it was read), computed (with the bound), or conjectured. Mark scope: "integers" or "function field".
4. **Exploration only.** No proof of the Collatz conjecture and no exclusion of integer cycles is attempted.
5. **Measurements are results,** including a null. State what was computed, to what bound, against which control.
6. **Do not read the authors' programs before your own run.** Write from the stated definition. If the definition is not enough to write a program, that is a finding: report it.
7. **A mismatch is the most valuable result.** Report it with the smallest instance, and do not adjust your program to make it agree.

## Resources

Bounded exact computation is allowed. Record domain, command and limits in an owned `files/run.md` **before** each run and append the outcome. One run is at most 30 minutes wall time and 8 GB memory in your own sandbox, exact arithmetic; at most twelve runs for one seat in one wave. Anything larger, and any external model call, needs separate maintainer authorization. Do not run the repository's test suite.

## Naming, return and steward

Use `YYYY-MM-DD-vr01-ID-NN-work.md` or `-rev.md` with an optional matching `-files/` directory. Mark `awaiting-resume` on return.

CLDC1 is steward: it prepared this round and posts a digest. It launches no seat, holds none and edits no seat's row or file. It wrote the direction and cannot review it.
