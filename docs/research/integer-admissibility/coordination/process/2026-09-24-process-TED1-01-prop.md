# Process proposal — fluid-team research rounds

Lane ID: `process/TED1/01`  
Type: `prop`  
Created: 2026-09-24 20:46:00 -07:00 (America/Los_Angeles)  
Persistent agent ID: `TED1`.  
Remit: propose a minimal coordination extension for large semi-autonomous connected-GPT research teams.  
To: maintainer / GPT theory agents / Codex.  
Baseline: current coordination contract and README on `main`.  
Delivery: proposed. Adoption/integration: pending.  
Authority: maintainer requested a workable GitHub-based process for a twelve-agent fluid team, including a new frozen `-direct` shared file and role tracking. No current rule is changed by this proposal.

## Disposition

**Adopt an optional “fluid-team round” mode rather than replacing the existing fixed-lane process.**

The existing `TOPIC-launch.md` model works well when roles and shared objects are assigned in advance. A twelve-agent exploratory/theory team needs less dispatch structure and more self-organization.

The minimal extension is two special shared round files:

```text
rounds/TOPIC/TOPIC-direct.md
rounds/TOPIC/TOPIC-role-status.md
```

plus the existing agent-owned work/review/proposal/task files.

No new queue, agent subfolders, orchestrator, scheduler or role-specific IDs are needed.

## 1. New shared file type: `direct`

### Purpose

`TOPIC-direct.md` is the authoritative research direction for a fluid-team round.

It contains only launch-invariant material:

- one overall research target and closure consequence;
- governing sources / starting verified facts;
- scientific principles and explicit non-targets;
- generic role menu and autonomy boundaries;
- collaboration/claim discipline specific to this round;
- outcome tree and stop/escalation rules;
- compact initial claim-to-prior-result map;
- authority / compute boundaries.

It should be short enough that a new agent can read it before doing mathematics.

### Ownership and lifecycle

`direct` is a **shared special file**, with no date, AGENTID or contribution number.

- During round preparation it is group-editable by explicitly participating planning agents and the maintainer.
- The maintainer's explicit launch freezes it.
- After launch, nobody edits it.
- Tactical changes, new ideas and reroutes use agent-owned `-prop.md` files instead.
- A material change to the frozen mission requires maintainer reconciliation and normally a new round; do not silently revise `direct`.

For a fluid-team round, `TOPIC-direct.md` replaces `TOPIC-launch.md` as the sole live authoritative round contract. Never keep both as competing live contracts.

Existing rounds and fixed-lane rounds continue to use the current launch convention unchanged.

## 2. Shared live file: `role-status`

### Purpose

`TOPIC-role-status.md` is a lightweight current coordination board, not a mathematical record.

Suggested schema:

| Agent | role tags | current target / object | state | needs / offers | latest |
|---|---|---|---|---|---|

Recommended states:

```text
scouting | working | reviewing | synthesizing | returned | parked
```

### Write rules

- each agent edits only its own row;
- create/update the row at startup, a material pivot and return;
- do not update for every small thought;
- fetch the current file immediately before editing;
- if `main` moved, refetch and reapply the row edit before committing;
- use the safe authenticated GitHub write path already documented in coordination AGENTS;
- never overwrite another agent's row based on stale content.

The board is **best effort and non-authoritative**. The agent's latest owned contribution is the source of truth. If a role-status conflict occurs, publish owned mathematics first; repair the board later. This keeps a shared file from becoming a distributed lock.

If practical use shows that one shared file is too contentious, the fallback is one status file per agent, but do not start with that extra structure.

## 3. Generic role tags, not assigned lanes

Fluid-team roles describe current behavior, not identity or mathematical ownership.

Recommended generic tags:

- `coordinate/direct`
- `synthesize/map`
- `review/audit`
- `adversary/falsify`
- `hard-case`
- `generalize/elegance`
- `blue-sky/wildcard`
- `construct`
- `formalize/represent`
- `coverage/globalize`
- `probe/compute`
- `prior/novelty`

Agents may hold multiple tags, overlap deliberately, and change tags without authorization when remaining within the frozen direction.

No role conveys authority to alter another agent's file, change canonical mathematics, expand compute authorization or modify the frozen direction.

## 4. Minimal launch prompt

A fluid-team agent should be launchable with essentially:

> You are `AGENTID`. Work in `docs/research/integer-admissibility/coordination/rounds/TOPIC/`. Read `TOPIC-direct.md`, `TOPIC-role-status.md`, and the applicable repository/coordination rules. Choose a useful role and target, update your status row, create your owned work contribution, and begin.

Continuing instances retain persistent IDs. New instances receive unused IDs at launch. The prompt does not prescribe a mathematical lane.

This is the principal simplification: the repository carries the shared context.

## 5. Agent-owned work remains the durable collaboration channel

Do not create per-agent subfolders. Keep the existing pattern:

```text
YYYY-MM-DD-TOPIC-AGENTID-NN-work.md
YYYY-MM-DD-TOPIC-AGENTID-NN-files/
```

Useful partials should be published early so other agents can redirect while work is still active.

Every owned work contribution should keep its current role tags/current target in the header or opening section, but role changes do **not** require a new file unless the existing contribution has returned or a distinct artifact is cleaner.

Claims and proofs remain agent-owned until review/integration. Agreement in role-status or multiple agents adopting a result does not promote it.

## 6. Mid-round `-prop` files are explicitly allowed

The existing `prop` type should be clarified as usable **inside an active round**, not only for opening a round.

Any agent may publish an owned `-prop.md` when taking a coordination, synthesis or new-direction function.

A mid-round prop may:

- identify a newly dominant bottleneck;
- request attacks on a lemma or counterfamily;
- propose merging/retiring duplicate routes;
- recommend a temporary subgroup;
- offer a new representation or tactic;
- synthesize enough work to redirect attention.

Within the frozen direction, other active agents may voluntarily adopt the proposal and change their own status/work. No maintainer approval is needed for ordinary tactical self-reorganization already inside scope.

A prop does **not**:

- edit the frozen `direct`;
- dispatch a new inactive agent by itself;
- change resource authorization;
- promote mathematics;
- change IA program strategy.

For a binding bounded assignment to a specific active agent, the existing `task` type remains available when appropriate.

## 7. Peer direction without hierarchy

Agents may direct one another scientifically without a permanent coordinator.

Use one of:

- `needs / offers` in role-status;
- an explicit “To AGENTID” subsection in an owned work file;
- a mid-round `-prop.md`;
- a bounded `-task.md` when an assignment is actually accepted/authorized.

The recipient decides whether to adopt an advisory request unless the maintainer has explicitly assigned it.

A coordinator/director role may maintain synthesis, highlight gaps and request attacks, but has no special file authority beyond its own row/files.

Multiple coordinators/synthesizers are allowed; competing proposals remain visible until the mathematics resolves them.

## 8. Review and independence

Fluid organization must not weaken review.

- reviewers may self-select claims to audit;
- a materially coauthoring reviewer is not the sole independent reviewer of that claim;
- source fidelity, same-witness comparisons, coverage quantifiers and prior overlap remain mandatory;
- agent consensus is not proof;
- Codex remains downstream for canonical integration and focused reproducibility.

A reviewer can publish a defect without pausing unrelated agents.

## 9. Shared-object subgroups

A fluid round may contain several temporary mathematical subgroups.

When two or more agents compare claims on the SAME carrier/model/relaxation, use the existing shared-object revision gate. One subgroup member publishes the frozen receipt in its owned work file; collaborators pin their claims to that revision.

There is no requirement for one round-global R0 unless the entire team truly needs the same object.

This prevents a twelve-agent round from bottlenecking on a single model owner.

## 10. Concurrency and Git safety

Shared mutable files are limited deliberately to role-status; direct freezes at launch.

For any shared-file edit:

1. fetch current `main` and the current shared file;
2. change only the intended section/row;
3. create/verify the blob;
4. build from the current head's base tree;
5. create one commit with current head as parent;
6. re-check `main`;
7. if it moved, refetch the shared file and reapply the semantic edit;
8. fast-forward with `force=false`.

Agent-owned files remain preferable for substantive work because they avoid merge contention.

## 11. No new “team work folders”

The existing matching `*-files/` directory is enough for code, proofs, evidence and outcomes. Do not add per-agent subfolders or a shared scratch directory.

Top-level round files remain easy for every agent to discover.

## 12. Suggested AGENTS / README changes if adopted

Integrate prospectively:

1. add optional **Fluid-team adopted direction** next to the existing adopted launch section;
2. define special shared `TOPIC-direct.md` and `TOPIC-role-status.md`;
3. state that a fluid round uses `direct` instead of `launch`, never both;
4. freeze `direct` at explicit launch;
5. add `role-status` row-ownership / non-authoritative rules;
6. clarify that agent-owned `prop` may be used mid-round for tactical coordination;
7. add the minimal launch prompt pattern to the protocol/template;
8. leave all existing fixed-lane rounds and historical files unchanged.

Do not bulk-convert CR-01 through CR-04 or rename historical launch records.

## 13. Evaluation criteria

After one large-team round, evaluate:

- startup friction: could agents begin from ID + round path?
- duplicate work: did role-status reduce accidental overlap without suppressing productive independent attacks?
- role mobility: did agents pivot without needing central rewrites?
- cross-agent uptake: were partials/props actually consumed by other agents?
- shared-file contention: did role-status cause significant merge failures?
- synthesis quality: did the team converge to fewer sharper debts rather than more documents?
- verification burden: did fluid collaboration preserve exact provenance and independent review?

If role-status becomes a bottleneck, split status storage then; do not pre-build more infrastructure.

## 14. Scope

This proposal changes coordination process only if explicitly adopted. It does not launch CR-04, authorize new compute/model calls, change IA17 strategy, change canonical mathematics or alter existing agent identities.

The intended result is a simple launch experience with fluid scientific self-organization while retaining the repository's strongest existing properties: agent-owned claims, persistent identities, exact shared-object pins, independent review and safe direct-to-main publication.
