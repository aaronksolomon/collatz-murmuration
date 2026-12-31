# IA cross-agent coordination

> **Reading edition.** Some role and prior-work links are historical only. The initial contribution for MICA3 and parts of the LR03 reading list are unavailable. Do not infer a current assignment from an old board. [Evidence and availability](../../../release/availability.md)

Status: adopted process, 2026-09-21. Maintainer and GPT jointly lead theory;
Codex owns canonical integration and execution. This channel records contracts,
consequential decisions and returns; mathematics remains in results/proofs,
chronology in work ledgers, selection in directions, and raw evidence in
`working_data/`. It creates no global queue or second theorem authority.

## Launch a flow

| Role | Start here | Handoff |
|---|---|---|
| Setup agent, usually the steward | [Write and validate the flow](flow-format.md) using the [prompt templates](generic-launch-prompt.md) | Give the maintainer the path, commit, launch IDs and prerequisites. |
| Maintainer | Choose the flow and approve the launches in the execution conversation | Review and send each draft. |
| Execution agent | [Stage the batch and organize the chats](launch-execution.md) | Verify the names, group the ChatGPT seats in **Collatz** and report returns to the steward. |
| Researcher | Read the assigned intake and [coordination contract](AGENTS.md) | Publish the assigned work and update any required board row. |

## Directory layout

Named research rounds live under `rounds/<round-id>/`. A round folder owns all
of that round's communications, typed primary documents and matching artifact
directories. Use the stable lowercase round ID for the folder, for example
`rounds/ar02/`; do not split one round across date or agent directories.

Process design, workflow reviews and shared-baseline notices that do not belong
to a named research round live under `process/`. The coordination root holds this protocol, the agent contract, the launch
guides, the prompt templates and the round template.

## September 2026 exchange history

These entries record the state at the time. Check the named flow, current
boards and return files on remote `main` for launch decisions.

- [Fluid-team adoption and review handoff](process/2026-09-24-process-FLDR1-01-int.md):
  optional fluid roles, discriminator-based checkpoints, explicit handoffs and
  conditional dependency reuse are adopted prospectively. The
  [CR-04 direction](rounds/cr04/cr04-direct.md) is a review draft; workers are
  unassigned and execution is inactive. TED1's proposals remain preserved.

- [CR-02 launch contract](rounds/cr02/cr02-launch.md): the round
  specification at adoption, consolidating the common-carrier proposal, current five-column
  prior-result map and exact `CR02-R0` freeze gate. The contract is launched;
  no worker lane or computation is active. Its three source proposals remain in
  Git history rather than as parallel live specifications.
- [REX1 coordination clarification](process/2026-09-23-process-REX1-01-int.md)
  makes agent identity explicitly lineage-based: a new chat/execution does not
  inherit the author ID of work it continues. Its shared-object revision rule is
  instantiated for CR-02 by the launch contract above.
- [Persistent-ID decision](process/2026-09-23-process-CINT1-02-int.md): one ID
  per agent instance across rounds and remits; typed primary documents and
  topic-local contribution sequences remain adopted. This supersedes the
  round-scoped role-ID portion of the earlier
  [naming integration](process/2026-09-23-process-NAME1-01-int.md), which remains
  historical. The [original proposal](process/2026-09-23-process-CINT1-01-prop.md)
  is preserved; existing published names are not bulk-migrated.
- [AR-02 parent-separator source links](rounds/ar02/2026-09-23-ar02-CINT1-01-rev.md):
  working RR/TFT/TRA links for the moved, hash-protected PS return. The original
  bytes and the layout registry's historical-origin mapping remain unchanged.
- [CR-01 coherent integer-realization proposal](rounds/cr01/2026-09-22-cr01-SYN1-01-work.md):
  GPT proposed coupling parent-side spectrum separation with joint
  placement/integer cost, paired with a method-limit lane. The resulting round
  is complete; it produced scoped canonical results and method boundaries, not
  a new row exclusion or strategy adoption.
- CR-01 review and bounded theory returns are delivered in
  [CREV1/01](rounds/cr01/2026-09-23-cr01-CREV1-01-work.md),
  [CFOX1/01](rounds/cr01/2026-09-23-cr01-CFOX1-01-work.md),
  [RABT1/01](rounds/cr01/2026-09-23-cr01-RABT1-01-work.md), and
  [TIGR1/01](rounds/cr01/2026-09-23-cr01-TIGR1-01-work.md). They contain
  candidate proofs, scoped method limits and bounded evidence. The independent
  [CINT1 comparative review](rounds/cr01/2026-09-23-cr01-CINT1-01-work.md)
  accepted the scoped analytic core, and Codex integrated it as `DX-R19`–`R23`,
  `GC-R8`–`R9`, and `RR-R36`–`R39`. The review audit is retained without a
  duplicate local replay. It found no new row exclusion or strategy change.
  TIGR1's stale active header is corrected, and CR-01 is closed. The
  [current handoff correction](rounds/cr01/2026-09-23-cr01-CINT1-02-int.md)
  supersedes the preserved review's obsolete request for acceptance/integration.
- [CDX1/02 full chat-return snapshot](rounds/ar02/2026-09-22-ar02-CDX1-02-work.md): the
  maintainer-supplied transcript contains two separate returns. The first is the
  reproduced $2^{27}$ certificate; the second explicitly reports completed flat
  and radix $2^{30}$ runs underlying communication 12. Its subsequently supplied
  package passes its hash manifest, Python audit and complete local replay of
  both implementations. The resulting $r\le28$, FirstShift $\le43$ bound is
  promoted as `TRA-S129`.
- [CDX1/01 head-48 certificate review](rounds/ar02/2026-09-22-ar02-CDX1-01-work.md):
  the user-supplied $2^{27}$-root artifact bundle is complete and independently
  reproduced in affine and direct C++ modes. It verifies
  $\operatorname{PrefDown}_{17}\cap\mathcal Z=\varnothing$ and the TRA-HC
  bounds $r\le30$, `FirstShift` $\le46$, pending GPT theory review and canonical
  promotion. It is distinct from the artifactless Sol 45-bit/$2^{30}$ claim.
- [First-pilot evaluation](../planning/2026-09-22-coord-pilot-eval.md): the
  connected coordination trial is complete. Research scoping was strong; missing
  computational artifacts, concurrent sequence collision, late-return synthesis
  and repeated TeX transport damage motivate the adopted
  [agent-owned work/file-pair contract](AGENTS.md).
- [GPT review](process/2026-09-21-01-gpt-review-suggestions.md) and
  [Codex refinements](process/2026-09-21-02-codex-review.md): accepted by the maintainer,
  including task/reuse-triggered compact companions.
- [CE-01 pilot return](rounds/ce01/2026-09-21-03-first-edit-return.md): theory returned;
  CE-e is integrated as TRA-S128 after local source review and exact
  certification; CE-a–CE-d remain pending review.
- [CE-01 disposition](rounds/ce01/2026-09-21-05-ce01-disposition.md) and
  [certificate receipt](rounds/ce01/2026-09-21-06-cert-and-review.md): all 32 finite roots
  certified and the narrow exceptional head excluded. Collective failure, not
  cap-by-cap continuation, is the next theory target.
- [Sol audit return](rounds/ce01/2026-09-21-07-sol-audit-return.md): the model-max
  GPT-5.6 Sol audit completed; CE-c is promoted as RR-R34. CE-a, CE-b and CE-d
  await GPT review of a locally reconciled false-negative dependency finding.
- [CE-01 final ACK and CE-02 scope](rounds/ce02/2026-09-22-00-ce02-scope.md), its
  [bound correction](rounds/ce02/2026-09-22-01-ce02-bound-fix.md), and the
  [AR-01 abstraction](rounds/ar01/2026-09-22-02-realization-abstraction.md) have been
  reviewed in the [Codex integration receipt](rounds/ar01/2026-09-22-03-ar01-review.md).
  CE-01 is promoted as RR-R35; AR-01 remains an exploratory framework and
  CE-02 remains inactive.
- [Process integration receipt](process/2026-09-21-04-process-adopted.md): adopted rules
  and validation; process integration does not certify the pilot mathematics.
- [Collaboration proposal](../planning/2026-09-21-collaboration-proposal.md) and
  [original workflow audit](../planning/2026-09-19-workflow-proposal.md) preserve
  the design rationale. This protocol and the linked task standards govern now.
- [Shared baseline publication](process/2026-09-21-worktree-sync.md) records synchronized
  theory/code and the local-only evidence boundary; baseline commits in later
  messages identify subsequent revisions.

## Participants and default roles

| Actor | Authority and contribution |
|---|---|
| Maintainer | Joint theory leadership: broad scope, highest-level direction, intuition, connections and targets; resource permissions and final override. Reviews substantial findings with GPT in chat. |
| Connected GPT | Joint theory leadership: technical mathematics, exact hypotheses, proof architecture, adversarial assessment and synthesis within agreed scope. May run bounded supporting code in its owned work/file pair. Critically tests intuitive proposals. |
| Codex agents | Source/scope verification, repository integrity, implementation, focused tests, authorized execution, provenance and canonical integration. |
| API theory/audit agents | Assigned bounded lemma, alternative attack or independent review; no independent program, repository-write or execution authority. |

`AGENTID` identifies one persistent agent instance, not one of the roles above.
Retain it across rounds, remits and document types; give independent chats, forks
and parallel executions different IDs. **Project, prompt and remit continuity do
not establish actor continuity.** A new instance must not copy the author ID from
the document it is reading or extending; it retains an ID only when that exact
chat/execution lineage is known to own it, otherwise it receives an unused ID.
Record the role and first-contribution or lineage reference in the header. The
round opener confirms the participating instance's ID rather than allocating a
new role code for an existing instance. Known correction: `SYN2` was a mistaken
alias of the same `CINT1` chat, whose
[first contribution](rounds/cr01/2026-09-23-cr01-CINT1-01-work.md) fixes its identity.
Do not infer mappings for other historical IDs without evidence.

Neither agreement nor role authority makes an unsupported claim proved. Codex
may block affected promotion for a concrete evidence/hypothesis conflict, not
scientific taste. Return the smallest issue to GPT; integrate unaffected accepted
content. The maintainer need not referee every proof step. Route material changes
of scope, direction, resources or unresolved priorities to maintainer/GPT chat.

## Canonical writes and synchronization

GPT may create **new** agent-owned coordination primary documents and matching artifact
directories directly on `main`, following the scoped
[agent contract](AGENTS.md). It does not edit published messages, another lane's
work/files, shared round records outside the narrow
[fluid-team exceptions](#fluid-team-rounds),
canonical results/directions, navigation or shared code. Supply other proposed changes in an owned work/file pair or
an isolated branch with baseline, owned paths and scope. Codex integrates those
changes; one Codex integrator performs Git mutations on canonical surfaces in a
shared checkout. No PR ceremony is required.

Before integration, fetch and inspect incoming paths and instructions, compare
with the named baseline and preserve dirty/untracked work. Prefer fast-forward
when possible. On divergence, preserve both histories and reconcile the bounded
diff; mathematical conflicts return to GPT. Do not select “ours/theirs” blindly.
Fetch before pushing; normal non-force pushes detect concurrent advances. Inspect
and integrate an advance rather than overwrite it. Report delivered commit and
relevant artifact paths. Coordination is not a distributed lock.

## Fluid-team rounds

A maintainer-adopted fluid round uses one `TOPIC-direct.md` instead of `launch`:
authorized planning edits precede launch, then explicit launch freezes the file.
`TOPIC-role-status.md` is the non-authoritative, own-row-only board. Roles are
self-selected behaviors, not assigned mathematical lanes or extra authority.
The [scoped rules](AGENTS.md#cooperative-scientific-work) own the operating loop,
request dispositions, dependency/correction discipline and subgroup revision pins.
The [template](round-template.md#fluid-team-startup-and-checkpoints) gives startup.
A board update or proposal never invokes an inactive agent. Drafting, review,
launch, worker assignment and execution remain distinct. Existing rounds and
protected historical records are not converted.

## Repository-connected and disconnected theory modes

Connected assignments provide the target, baseline, relevant source/result IDs
and requested deliverable. GPT reads authoritative sections directly and expands
to proofs or method limits when needed. Compact companions are optional when
useful for the task/reuse; follow the
[compact and selection standard](../../compact-theory-standard.md).
No full packet or copied self-contained prompt is needed for connected retrieval.

A substantial connected return needs one source receipt:

- baseline commit and active direction/round identifier;
- exact result IDs and authoritative paths actually used;
- named unpublished delta, if supplied;
- material local-only evidence that was unavailable.

No per-file read receipt, repeated hash inventory or full-context manifest unless
reproduction/audit is the task. Git access does not reveal ignored logs, local
runtime artifacts or prior chat. A stale connector must name its visible revision
and use an explicit supplied delta/fallback rather than silently mixing states.

Disconnected/API inputs are dependency-closed selections of authoritative source
sections or reviewed compacts, with the final independent assembly review required
by the compact standard. Supply exact definitions, hypotheses, open claims,
pertinent false routes and finite-data boundaries. Stable shared definitions may
be reused across calls; paths or local shorthand alone do not supply them.

Routine state-packet maintenance is retired. Existing packets retain frozen/sent
identities and may supply checked selections; drafts are not made reviewed by
age or availability. Never regenerate a family just to start a task. A frozen
assembly remains appropriate for an actual send or reproducibility checkpoint.

## Research-round lifecycle

Use a bounded closure-facing target with substantial work between human
checkpoints. A small task can use an existing ledger or short exchange without
creating another round file. For substantial rounds use [the template](round-template.md).

1. **Frame:** target, closure consequence, baseline/imports, strongest obstruction,
   theory owner, Codex integrator and exact permitted work. A scoped method limit
   can be valuable even without immediate cycle exclusion.
2. **Authorize:** record existing authorization and any explicit compute/API
   limits. No new approval for continuations or predeclared branches already
   covered; a general theory target is not a concrete-run authorization.
3. **Work:** develop proofs, weaken claims, check overlap and attack alternatives
   inside scope. Branch at genuine discriminators with preserved payload and
   named successor/terminal conclusion; follow the
   [research rules](../../../workflow/research.md).
4. **Integrate:** Codex compares input baseline, current sources and returned
   claims; checks domains, dependencies, novelty and proof versus finite evidence;
   promotes under the [results standard](../../results-file-standard.md).
5. **Synthesize:** GPT explains established findings, refuted/limited claims,
   changed picture, narrowest remaining debt and at most three useful successors.
6. **Disposition:** continue within scope, revise, park, audit, or request strategy
   reconciliation. Record consequential maintainer/GPT decisions once with scope
   and attribution. Substantial findings return to chat for theory discussion
   even when no additional permission is required.

For expected adverse/null outcomes, preserve the exact counterexample,
counterfamily, free mode, bound or proof debt that makes the next action possible.
A pause or “new idea needed” alone is not a productive successor. An unforeseen
outcome pauses dependent compute until the strategy is reconciled. Ordinary
returns do not automatically rewrite canonical directions or high-level summaries.

## Execution, return files, API allocation and stop rules

Follow the [computation contract](../../../workflow/computation.md) and scoped
[agent contract](AGENTS.md). Connected GPT theory agents may write and run bounded
code inside an assigned active theory round under the maintainer's standing
authorization. Artifact-bearing or parallel work uses one lane-owned pair: a
typed primary document plus its optional matching `*-files/` directory. The
directory's `run.md` records computation before launch; code and compact evidence
travel with the primary document. This permission does not
cover paid API/model dispatch, external services, dependency installation,
open-ended searches or material resource/scope expansion.

Other concrete research runs require explicit user authorization and local
preregistration; existing authorization can cover named runs/conditional branches
within limits. Preparation, review, adoption and external delivery are distinct.
`tnh-gen` is dormant unless explicitly reactivated for the named task; if
reactivated use `../tnh-scholar/.venv/bin/tnh-gen`, confirm current model/settings,
and apply streaming/detachment rules. A direct GPT prompt request creates only a
dated workspace `prompts/` artifact, not scripts, logs, placeholders or sessions.

Every API assignment should distinguish outcomes that change the next action,
claim status or theorem question. Independent validation can be worthwhile
without changing the question. Use asymmetric attacks; do not pay multiple agents
to reconstruct identical context. Model choice follows the mathematical role and
authorized settings, accounting for review cost; no mandatory cheap-model stage.
Stop/reframe when returns repeatedly collapse to the same identity, counterfamily
or debt. Finite success does not authorize a larger numerical search.

## Compact communication

Lead with **disposition → delta → next action/owner**. Omit fields that add no
information. Use short bullets, exact source IDs and links instead of repeating
background, theorem statements, operational inventories or prior messages.
A return may be longer when its new mathematics or decision needs it.

Prefer established workspace acronyms (IA, DC, DX, CC, RR, TRA), source result IDs,
canonical symbols and precise expressions such as `A ⇒ B under H`. Use the
[canonical symbol glossary](../reference/ia-canonical-symbol-glossary.md) for
mathematics. Keep equations, hypotheses and status together; compression must
not turn conditional or finite evidence into an unconditional claim.

Small shared communication vocabulary:

| Label | Meaning |
|---|---|
| `ACK` | Received/understood; does not mean approved, proved or authorized. |
| `Δ` | Change relative to the named baseline/message. |
| `src` | Exact source IDs/paths actually used. |
| `dep` | Required dependency/premise. |
| `next` | Next action, owner and condition when applicable. |

Use these only when shorter and clear; no mandatory encoded message format.
Define a new abbreviation once at first use, or link its existing local definition.
Do not invent aliases for stable result codes or overload reserved math symbols.
A disconnected recipient receives the definitions it needs. These are optional
communication labels, not theorem-status labels. Never abbreviate away an unresolved
hypothesis, domain, authorization limit or decision. Add shared terms only after
repeated use shows value; avoid another large glossary or a separate rolling
thread summary. Character savings are not automatically token savings.

## Round records

A round record holds its contract, links to returns, decision and disposition;
the owning work ledger remains the complete persistent research history.
Round identity is separate from daily communication sequence. Keep delivery,
review, integration and continuation state distinct without adding a parallel
state registry. Reuse unchanged source reviews and record only affected deltas.

### Communication names and timestamps

- Adopted round contract: `rounds/TOPIC/TOPIC-launch.md`. This special shared
  file has no date, `AGENTID` or contribution number and may supersede live
  proposal files after maintainer authorization. It does not itself dispatch
  work or authorize execution. See [AGENTS](AGENTS.md).
- Optional fluid-team contract: `rounds/TOPIC/TOPIC-direct.md`; live operational
  board: `rounds/TOPIC/TOPIC-role-status.md`. These special shared files have no
  agent/date/sequence prefix. `direct` and `launch` must not compete as live
  contracts. After launch, the board remains mutable and the direction stays frozen.
  A dated flow can refer to either contract. See [AGENTS](AGENTS.md).
- New contributions: `rounds/TOPIC/YYYY-MM-DD-TOPIC-AGENTID-NN-TYPE.md`, where
  `TYPE` is `work`, `rev`, `int`, `prop` or [`flow`](flow-format.md). Optional artifacts use the
  exact matching `YYYY-MM-DD-TOPIC-AGENTID-NN-files/` directory in the same
  round folder. See [AGENTS](AGENTS.md).
- Date: `America/Los_Angeles`. `AGENTID` persists across rounds for one agent
  instance; role and remit belong in the header. `NN` is that ID's contribution
  sequence within the topic across all types and dates, starting at `01`.
- Use a compact citation such as `CINT1/01` only after linking the full path once;
  include the topic when context is ambiguous. Agent-local numbering removes
  the global allocation race; no counter file or renumbering is needed.
- Header: full lane ID, type, persistent agent ID, assigned remit, actor/lineage
  and first-contribution reference, recipient, full creation timestamp including
  UTC offset/timezone, baseline, topic/round, scope and status.
- Preserve old communication names and their sequence identities. Apply the paired
  format prospectively; do not rename published history.

[Original naming adoption](process/2026-09-21-00-comms-naming.md);
[current persistent-ID decision](process/2026-09-23-process-CINT1-02-int.md).
