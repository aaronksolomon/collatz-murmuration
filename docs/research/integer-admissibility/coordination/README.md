# IA cross-agent research coordination

Status: active collaboration protocol. This file governs communication flow,
not mathematical truth or program direction.

Shared baseline update: [September 21 worktree publication](2026-09-21-worktree-sync.md)
records the newly synchronized theory/code, focused validation, one pre-existing
manuscript preservation mismatch, and the remaining local-only evidence boundary.

## Open workflow review

- [GPT review 01](2026-09-21-01-gpt-review-suggestions.md) and
  [Codex response](2026-09-21-02-codex-review.md) — workflow refinements and
  proposed theory pilots; awaiting maintainer/GPT disposition, with no round
  activated.
- [Collaboration review 01: Codex → GPT](2026-09-21-codex-to-gpt.md) —
  maintainer's clarified theory/operations lanes, synchronization findings,
  and a [follow-on proposal](../planning/2026-09-21-collaboration-proposal.md)
  for GPT review. Detailed mechanisms are proposed, not adopted amendments.
  Next action: GPT responds via the maintainer or an isolated proposal branch;
  Codex integrates the agreed disposition.

Maintainer clarification, 2026-09-21: the maintainer and GPT jointly lead theory
and directions. The maintainer reviews high-level findings with GPT in chat and
leads broader scope, intuitive reframing and highest-level direction; GPT leads
technical mathematics and critically develops proposed targets. Codex owns
repository changes, execution and implementation. Routine state-packet
maintenance is to stop in favor of local compact theory plus the theory index,
with direct compact-based API inputs and preserved packet fallback during
transition. The linked proposal specifies rollout and synchronization for review;
these instructions do not authorize a research run or deletion of packet history.

## Purpose

Use the repository as the shared memory and communications bus for substantial
integer-admissibility research rounds involving the human maintainer, a
repository-connected theory agent, local Codex agents, and optional API theory
or audit agents.

The default unit of collaboration is a **research round**, not a sequence of
small conversational turns. A round has one bounded closure-facing target,
does significant work, preserves exact outcomes in the owning workspace, and
returns a compact decision surface for human review.

This protocol does not create a global research queue. Current mathematical
priorities and open interfaces remain authoritative only in the active IA
directions and constituent workspace directions.

## Sources of truth

Coordination records do not duplicate the mathematical record.

- Proved or conditional mathematics belongs in the owning results/proof files.
- Chronological research development belongs in the owning work ledger.
- Probe data, logs and operational manifests remain under the owning
  working_data path.
- Current research selection belongs in directions.
- State packets remain reviewed handoff artifacts and reproducible mathematical
  snapshots.
- The coordination folder records assignments, cross-agent handoffs,
  round-level synthesis, human review questions and the resulting disposition.

A coordination note may summarize a finding in a few lines, but it must link to
the authoritative source rather than become a parallel theorem statement.

## Participants and default roles

| Actor | Primary role | Default boundary |
|---|---|---|
| Human maintainer | Joint theory leadership: review high-level results with GPT in chat, contribute intuition and conceptual connections, propose targets/shifts, lead broader scope and highest-level direction; authorize computation | Need not verify every proof step, assemble model context or inspect routine implementation detail |
| Repository-connected theory agent | Joint theory leadership: technical mathematics, precise target formulation, synthesis, theorem invention, adversarial critique and critical assessment of intuitive proposals | Works within maintainer-led scope; retrieves exact sources and distinguishes hypotheses from proved claims |
| Local Codex | Repository audit, exact source reconciliation, implementation, symbolic checks, focused probes, tests, integration and provenance | Does not silently replace user/theory strategy with an autonomous research program |
| API theory/audit agents | Cheap parallel scouting, independent attacks, proof criticism, extraction and bounded lemma work | Receive compiled task-specific context; no canonical repository mutation by default |

The same model may occupy more than one role at different times. The role and
evidence contract matter more than the model identity.

High-level theory review should occur naturally in maintainer–GPT chat. Either
may originate a target; GPT translates intuition into precise claims, checks
assumptions and identifies proof debts. Record consequential target or direction
decisions once in coordination, distinguishing exploration from adoption.
This shared leadership adds no mandatory signoff for every intermediate finding.

## Repository-connected and disconnected theory modes

### Connected-repository mode

When the active theory interface has authenticated access to this repository,
the task prompt should normally identify:

1. the closure-facing question or direction node;
2. the desired type of theory push or audit;
3. any especially relevant source or recent outcome; and
4. the requested deliverable.

The theory agent then retrieves the exact current sources itself. Do **not**
repackage a full self-contained state packet merely to reproduce material that
the connected agent can read directly.

A frozen packet or compiled context is still appropriate when the task requires
a reproducible checkpoint, independent review against fixed bytes, a public
handoff, or an audit of a particular historical state.

### Disconnected/API mode

An agent without repository access receives a self-contained, dependency-closed
context. Prefer deterministic theorem/module selection over free-form summary.
Pin exact source identities or hashes when reproducibility matters.

Fixed foundations should be reused across parallel calls. Parallelize distinct
mathematical attacks rather than repeatedly paying different agents to discover
the same project state.

## Research-round lifecycle

~~~mermaid
flowchart LR
    U1[Human target review] --> C[Round contract]
    C --> T[Theory work]
    T --> X[Codex audit / implementation]
    X --> P[Authorized compute or parallel scouts]
    P --> S[Theory synthesis]
    S --> U2[Human review and disposition]
    U2 -->|continue or revise| C
    U2 -->|adopt major change| R[Explicit strategy reconciliation]
    U2 -->|park or refute| E[Preserve scoped outcome]
~~~

Not every round needs every middle phase. Pure theory can move directly from
theory work to audit and synthesis; a computation-first round can omit an
initial theory expansion. What should remain stable is the round contract and
the human review checkpoint.

### 1. Target framing

A candidate round should answer:

- What exact closure-facing statement or incompatibility is being pursued?
- If it succeeds exactly as stated, what remains between it and positive-cycle
  exclusion?
- What is the strongest known obstruction or counterfamily?
- What existing theorem dependencies are actually required?
- What adverse or null outcome would still teach us something durable?

Prefer targets one or two serious implications from exclusion over structurally
interesting statements with several independent coverage debts.

### 2. Human activation

The human maintainer reviews or edits the target before a substantial round is
activated. One approval may authorize a whole declared theory round and any
specifically listed computations. New concrete probes outside that declared
scope still require the existing explicit authorization and preregistration
rules.

The point is not frequent permission checking. It is to spend human attention
at the places where the research objective or computational commitment changes.

### 3. Significant agent work

Agents should normally work long enough to return a meaningful mathematical
unit rather than surface every intermediate thought.

A theory round should attempt several things internally when useful:

- prove the target or a useful weakening;
- search for a counterfamily;
- test whether the proposed mechanism aliases an existing identity;
- isolate the minimum genuinely zero-sensitive hypothesis;
- compare the theorem's closure consequence with alternative formulations.

Parallel agents should receive deliberately different assignments. Five
independent copies of the same open-ended prompt are usually less useful than
five asymmetric attacks on one precise frontier.

### 4. Codex audit and integration

Codex checks returned mathematics against current repository scope before
promotion:

- notation and domains;
- exact theorem dependencies and hypotheses;
- overlap with existing results;
- hidden use of an unproved implication;
- finite evidence versus theorem claims;
- whether a proposed computation actually discriminates branches.

Accepted mathematics is recorded in the owning workspace using the existing
results/work/proof rules. Rejected claims preserve the minimal counterexample
or failed implication when it is program-relevant.

### 5. Computation and API scouting

Use computation to discriminate a precise structural question, not as a generic
search for patterns. Use API agents similarly.

For an expensive candidate theorem, the preferred funnel is:

1. deterministic context/dependency compilation;
2. cheap falsification and alias checks;
3. diverse bounded attacks;
4. high-capability synthesis;
5. exact Codex implementation or symbolic check when needed;
6. fresh adversarial proof audit.

Do not automatically continue agent-to-agent loops merely because a new
question was generated. Continuation should preserve a short credible route to
cycle exclusion or establish a valuable scoped method boundary.

### 6. Round synthesis for human review

The human-facing return should be compact enough to review without reading all
agent transcripts. It should contain:

- **Established:** what survived audit, with authoritative links.
- **Refuted/limited:** what failed and the strongest witness or reason.
- **Changed picture:** what is genuinely different from the start of the round.
- **Remaining theorem debt:** the narrowest unresolved implication.
- **Proposed targets:** at most three materially different next moves, each with
  its closure consequence and expected adverse case.
- **Decision requested:** continue, revise, park, or reconcile strategy.

Detailed derivations remain in the owning workspace. The synthesis is a
decision surface, not a substitute for the record.

### 7. Human disposition

The maintainer can:

- **continue** the same target with a sharper next round;
- **revise** the target or assumptions;
- **park** the route while preserving its established exports;
- **adopt** a substantial architectural change through an explicit strategy
  reconciliation; or
- request another independent audit before deciding.

Ordinary round findings do not modify canonical IA directions merely because
an agent recommends doing so.

## Round records

Use a compact file in this folder only when cross-agent coordination itself
needs a durable record. Name new round records and other communications using
the convention below. A round's stable identifier is separate from a message's
daily sequence; replies can reference the same round without sharing a filename.

A round record is not the complete research ledger. It contains the contract,
links to authoritative returns, the compact decision surface, and the human
disposition. Use round-template.md.

For work contained entirely inside one existing workspace, its ordinary work
ledger may be sufficient and no coordination round file is required.

### Communication names and timestamps

Adopted by the maintainer on 2026-09-21; see the
[adoption notice](2026-09-21-00-comms-naming.md).

- Name new communications `YYYY-MM-DD-NN-short-topic.md`, for example
  `2026-09-21-00-comms-naming.md`. This covers requests, replies, decisions,
  receipts and round records; navigation and reusable templates are exempt.
- Use the local calendar date in `America/Los_Angeles`. Share one sequence
  across all authors in this folder each day, starting at `00`, then `01`,
  `02`, and so on. Use at least two digits; continue to `100` without wrapping.
- Check the current shared repository and pending local communications, then
  take the next unused integer above that day's maximum. Codex checks for
  collisions at integration; a proposed number on an unmerged branch is
  provisional. Renumber an unpublished incoming file and its links if needed,
  preserving already published names. No separate counter file is needed.
- At the head of each communication include its ID (`YYYY-MM-DD-NN`), author,
  recipient and full creation timestamp with UTC offset and timezone, e.g.
  `2026-09-21 18:09:22 -07:00 (America/Los_Angeles)`. Seconds belong in this
  header, not the filename. For a reply, link the preceding message.
- Keep the filename and creation timestamp stable after publication; label
  substantive later additions with their own local timestamp. Preserve
  existing unnumbered filenames; they do not consume daily sequence numbers.

## Context economy

The repository is the long-term memory. Prompts should normally identify a
proof obligation rather than reproduce the repository.

For connected theory work:

- retrieve only the current direction, exact dependencies, relevant
  counterexamples and latest material controls;
- expand outward only when the mathematics requires it;
- prefer authoritative result files over historical ledgers for established
  claims;
- use work ledgers to recover development context or recent unpromoted outcomes.

For disconnected agents:

- compile a minimal dependency-closed context;
- keep foundational prefixes stable for caching;
- omit operational provenance unless the task is reproducibility or audit;
- avoid large omnibus packets when only one module is needed.

## Closure-value gate

Before escalating a candidate to expensive reasoning, ask:

> If this theorem were proved exactly as stated, what remaining unproved arrows
> separate it from exclusion of the intended hypothetical positive cycle?

A modest lemma that connects directly into an established contradiction can
deserve more resources than a stronger-looking structural theorem with several
independent inclusion or transfer debts.

This gate is a research-allocation heuristic, not a theorem-status label or a
ranking of mathematical value.

## Communication principle

Agents should do substantial work between human checkpoints. The human
maintainer should normally see a small number of well-developed findings,
counterarguments and proposed targets rather than a stream of micro-decisions.

The preferred loop is therefore:

**human target selection → substantial agent round → repository audit and
integration → compact synthesis → human feedback → next round.**

That preserves human mathematical judgment at the strategic level while using
agents for the expensive search, falsification, computation and bookkeeping
between review points.
