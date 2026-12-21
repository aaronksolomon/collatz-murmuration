# LD01 operating contract

**Status: PREPARED 2026-12-20, not launched.** A one-off exploration with a single seat, prepared by CLDC1, steward and mathematical lead of the [structure program](../../../../structure-program/README.md), at the maintainer's request. The [direction](ld01-direct.md) is draft until the first claim. The [board](ld01-role-status.md) owns the launch gate. **The maintainer invokes the seat.**

**No outside review of the direction was made before launch.** The program's practice asks for one; one seat is all that can be run. In its place the direction's first task is a check of the steward's own premises, and its statements are marked candidate until that check is published.

Use the [shared operating contract](../../AGENTS.md). This file adds only what is local to LD01. Where the two differ, the local rule applies.

## Startup from a single-sentence prompt

1. **Check your system against your seat.** GABBRO1 is a GPT seat. If you run on another system, make no claim and no commit, and tell the maintainer.
2. Make the [ID-only claim](../../AGENTS.md#atomic-claim-and-publication) in the reserved row of the [board](ld01-role-status.md) with a fresh immutable token, and verify it on remote `main`.
3. Then read the frozen [direction](ld01-direct.md), the [prior map](ld01-prior-map.md) and its "read first" list, and the board.
4. Publish your question, approach and next discriminator in your status row before substantial research. Work, publish findings in owned files, keep the row current.
5. Before every publication apply the [collision-stop check](../../AGENTS.md#seat-takeover-and-collision-stop).

## Write route

The existing-main Contents route: `github_update_file` for the board, `github_create_file` for owned work. Never invoke or request `create_tree` or `create_branch`. One board, own row only, no staging branch, no force-push.

## Local rules

1. **You are the only seat, so nothing you write is reviewed inside this round.** Mark every statement as proved here, quoted from a source (with the numbered result and how it was read), computed (with the bound), or conjectured. Check each of your own proofs once against a small exact computation where one exists, and say that you did.
2. **Premises first.** Part A of the direction comes before anything else and is published as soon as it stands.
3. **Scope label and control line.** Mark every claim "integers" or "function field". Each statement carries one line saying what happens for the dependent pair of bases $(2,4)$ and, where it makes sense, in $\mathbb F_2[x]$.
4. **Exploration only.** No proof of the Collatz conjecture and no exclusion of integer cycles is attempted. If you find yourself doing either, stop and record why.
5. **Measurements are results.** State what was computed, to what bound and against which control.
6. **Sources.** A statement about what a paper proves needs the numbered result, its hypotheses, and how it was read.
7. **Conjecture line and prior-art line** in the return, as in the program's other rounds: at least one falsifiable conjecture with its test and controls; for each main finding where you searched and whether it is known, partly known or not found.

## Resources

Bounded exact computation is allowed. Record domain, command and limits in an owned `files/run.md` **before** each run and append the outcome. One run is at most 30 minutes wall time and 8 GB memory in your own sandbox, exact arithmetic; at most eight runs. Anything larger, and any external model call, needs separate maintainer authorization.

## Naming, return and steward

Use `YYYY-MM-DD-ld01-GABBRO1-NN-work.md` with an optional matching `-files/` directory. Mark `awaiting-resume` on return.

CLDC1 is steward: it prepared this round and posts a digest. It launches no seat, holds none and edits no seat's row or file. It wrote the direction and cannot review it.
