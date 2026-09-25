# Round <stable ID> — <target>

This template is for an agent-owned contribution. Once a round is adopted,
Codex may consolidate its live proposal set into the special shared
`rounds/TOPIC/TOPIC-launch.md` contract described in [AGENTS](AGENTS.md). A
launch file has no date, `AGENTID` or contribution number and is not an agent
lane return. An adopted fluid-team round instead uses `TOPIC-direct.md` and
`TOPIC-role-status.md` under the scoped fluid-team rules; never use both `direct`
and `launch` as live contracts. Drafting a contract does not activate a round.

Lane ID: TOPIC/AGENTID/NN
Type: work | rev | int | prop | task
Path: rounds/TOPIC/YYYY-MM-DD-TOPIC-AGENTID-NN-TYPE.md
Created: YYYY-MM-DD HH:MM:SS ±HH:MM (America/Los_Angeles)
Persistent agent ID: <one ID per agent instance, unchanged across rounds/remits>
Assigned remit: <current task or role; independent of AGENTID>
Actor / lineage: <continuing chat or execution instance; link first contribution>
To: <recipient(s); assigned agent ID separately for a task>
In reply to: <message link, if applicable>
Baseline: <commit; named local delta/unavailable evidence, if material>
Round ID: <stable ID; independent of daily message number>
Owner: <workspace; GPT theory owner; Codex integrator/owned paths>
Program interface: <governing direction/node, when relevant>
Shared-object revision: <R0/R1/... when this lane depends on a frozen common object>

Delivery: proposed | active | returned
Review: pending | reviewed | disputed (identify affected claim)
Integration: not applicable | pending | <commit/source links>
Disposition: continue | revise | park | audit | reconcile (authority reference)

Use only applicable fields. Append partial updates while active and finish with one
compact synthesis. Start updates with disposition, delta and next owner; use
established IDs/symbols and source links, defining new shorthand once. Put any
artifacts in the exact same-stem `*-files/` directory. `AGENTID` identifies the
authoring instance, not its remit; retain it across rounds. `NN` advances within
`(TOPIC, AGENTID)` across all types and dates.

## Fluid-team startup and checkpoints

Minimal invocation after explicit launch:

> You are `AGENTID`. Work in `rounds/TOPIC/`. Read the frozen `TOPIC-direct.md`,
> the applicable agent rules and current `TOPIC-role-status.md`; verify invocation
> authority, inspect relevant new work, choose a role/target and next discriminator,
> publish owned work, update your row, and begin.

The actual prompt supplies the repository and full round path. Retain a continuing
instance's verified identity; assign a new instance an unused ID. During preparation,
use a review/planning remit instead: the startup text is not launch authorization.
Keep role tags, target/discriminator and last relevant read checkpoint in the owned
header or latest entry. Follow [the operating loop](AGENTS.md#fluid-team-operating-loop)
at consequential checkpoints, not on a polling schedule. Answer handoffs explicitly;
mark candidate-dependent conclusions conditional. When ending unfinished work,
record `awaiting-resume` and the next action instead of implying background work.

## Contract

- **Target / closure consequence:** exact question and what success would establish.
- **Imports / mode:** connected source IDs + paths; or reviewed disconnected input
  identity. State material unpublished deltas and unavailable evidence.
- **Obstruction / novelty:** strongest known limit; what would add information.
- **Authority / limits:** existing instruction reference, exact allowed work;
  compute/API domains, calls/model/cost/time ceilings only if explicitly authorized.
- **Branches:** discriminator → preserved payload → successor node or terminal
  conclusion. Cover expected adverse/null/identity-only outcomes, not just success.
- **Escalation:** precise scope/resource/scientific-choice boundary.

## Claim-to-prior-result map

The round-opening owner initializes this table before lane dispatch. Use the
theory result index for discovery and confirm each comparison in the linked
authoritative source. Add rows as the round develops; lane owners carry their
relevant rows in their own primary documents, and the final reviewer consolidates
the dispositions.

| Proposed claim or target | Strongest repository prior | Relationship | Genuine delta required | Disposition / owner |
|---|---|---|---|---|
| `<claim or target>` | `<result ID and source link, none located, or unresolved>` | `<duplicate / equivalent / corollary / specialization / strengthening / orthogonal / conflict / unresolved>` | `<information not already supplied by the prior result>` | `<reuse / note / audit / candidate result; owner>` |

Do not assign a new theorem ID while the relationship is unresolved. A new
proof, notation, operation count, or presentation is not by itself a new claim.
This is a repository-prior comparison, not an external-literature novelty
certificate or a second global theorem registry.

## Shared-object revision receipt (when applicable)

For a multi-lane round whose claims must concern one common carrier/comparator,
the designated owner freezes `R0` before any cross-lane strictness, coverage,
forcing or method-limit claim is returned. `R0` is a mathematical revision
label only; it is not a file number, agent identity or theorem ID.

Record compactly:

- domain/carrier and strata;
- observation/selection policy and information budget;
- candidate set/window and boundary pins;
- common witness variables plus the target-to-witness soundness inclusion;
- complete inherited-comparator ledger (`imposed` / `implied` /
  `inapplicable` / `omitted`);
- common objective, budgets/demands and no-double-charge convention;
- deliberate omissions, controls/nonvacuity and coverage boundary;
- baseline and applicable prior-result-map revision.

Any change to the mathematical object, witness system, comparator inventory,
objective/charging rule, observation policy or coverage boundary advances the
revision to `R1`, `R2`, etc. Later revisions do not retroactively strengthen
claims proved for earlier ones. Pure link/status/prose repairs need not advance
the mathematical revision.

## Return and disposition

- **Established / refuted / conditional:** exact claims and authoritative sources.
- **Changed picture / debt:** only the new information and narrowest remaining gap.
- **Evidence:** source receipt (baseline, direction/round, used IDs/paths, named
  deltas, unavailable local evidence); links to preserved returns/compute manifest.
- **Next:** action, owner, condition; at most three alternatives if a decision is needed.
- **Decision:** maintainer/GPT disposition and scope; ordinary authorized continuation
  needs no repeated approval. Keep review, adoption and delivery distinct.

Full mathematics belongs in results/proofs; chronology in the owning ledger;
operational detail and measured usage in the existing manifest/provenance.
