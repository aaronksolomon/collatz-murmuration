# CR10 operating rules

Read the [shared coordination contract](../../AGENTS.md), [direction](cr10-direct.md)
and [single live board](cr10-role-status.md). These local rules implement the
maintainer's ten-fresh-agent, pre-named CR10 setup. Shared rules apply except
where the maintainer's explicit assignment takes precedence.

## Identity and invocation

The maintainer assigns one reserved name from the board to each fresh chat.
Claim only that exact name; do not self-select a different code, reuse an old
chat's identity, or take over an occupied reservation. Ten reservations are not
ten running agents. LOP8 coordinates separately.

At first authorized invocation, generate one unique claim token and retain it.
Keep unpublished preclaim drafts in session-specific scratch or an isolated
worktree; do not create unclaimed ID-owned files in a shared checkout.
Fetch current main; check the reserved name has no different claim and no prior
independent lineage. In one conditional, non-force publication create your first
owned contribution, fill only your reservation's token/first-contribution fields,
and add your own participant row. Recheck the current head before publication.
On an unrelated head race, refetch and reapply only your own reservation fields,
participant row and contribution; retry non-force while preserving other changes.
Before substantive research, verify remote main contains your own token and first
contribution; a local draft or an uncertain publication response is not a claim.
On a lost response, find that same token on main before retrying. A matching token
means your claim already succeeded; a different token means collision: preserve
the winner and request reassignment, without assuming the occupied identity.
Record the direction commit/blob in that first checkpoint.

A fresh chat replacing an unavailable agent needs a fresh maintainer-assigned
unused ID; it may inherit the task and sources, not the old identity.
Publication does not launch or resume workers.

## Sustained work and fast communication

Apply the shared contract's milestone-driven publish/check/adapt loop. A lemma,
useful partial, failed approach, resolved case, correction, review or new dependency
triggers a compact publication and relevant board/peer-delta check. Stay working
and continue to the next useful discriminator; use an independent in-scope branch
when a peer reply is pending. No clock, minimum runtime or result quota is required.
Initial-task completion, successful push and one failed route are not return gates.

Before a substantial new proof route or computation, inspect relevant updates.
Acknowledge changed requests and corrections in owned work, then adapt.
Do not redo unchanged reviews, read whole histories, poll idly or publish empty
checkpoints.

Every actual return uses awaiting-resume, even if the initial task is complete.
The checkpoint must distinguish `unfinished continuation` from `initial task
complete / available for retargeting`; in either case record the concrete stopping
reason, claims/status, source/request cutoff, dependencies, exact next discriminator
and enough context to resume without chat history. A newer owned checkpoint
prevails over a stale board row.

## Ownership, review and scope

Agents own their contributions, matching files and their board fields. LOP8 owns
assignment revisions and round integration. Once launched, direction bytes freeze;
scientific changes require a linked coordinator proposal, not silent edits.
This file may receive explicit operational amendments without changing the science.

The direction's source map is navigation plus scope guardrails, not substitute
theorem authority. Read exact source statements before using them. New claims need
independent review; a material coauthor is not the sole reviewer. Preserve useful
counterexamples and prior-result comparisons.

No paid calls, tnh-gen, external job submission or unapproved resource expansion.
Bounded connected-agent computation follows the direction's resource section and
an owned files/run.md. Draft experiment designs do not authorize central runs.


## Continuing-wave routing

For a maintainer resume, use the live board's current coordinator assignment
and updated prior map; older direction role descriptions remain initial context.
Read your latest owned checkpoint, acknowledge the named wave revision, and
reuse unchanged reviews. The frozen direction changes only through an explicitly
authorized linked continuation, never by silently editing its bytes. Preparation
or publication alone does not start a researcher. Generic-science guardrails
belong to that current assignment; operational identity, milestone and sustained-
work rules above continue to apply.


## Maintainer-authorized wave5 closeout

On wave5/r0 resume, [LOP8/12](2026-10-03-cr10-LOP8-12-work.md) replaces
exploratory wave4 tasks with bounded review, refutation, consolidation and
existing-proof generalization. No new search, experiment or research computation
is authorized; prior bounded-compute permission is suspended for this closeout.
Routine artifact/link/hash checks remain allowed. Protected broad-search roles
become synthesis roles for this wave only. Sustain useful closeout work at
material checkpoints; return awaiting-resume after explicit dispositions, with
pending dependencies preserved. Final canonical promotion/pruning belongs to
local Codex after these returns. Frozen direction unchanged.
