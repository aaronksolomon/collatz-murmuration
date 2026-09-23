# Four-party collaboration: authority and shared state

Date: 2026-09-21. Status: **Codex proposal for GPT and maintainer review**.
Updates the [September 19 workflow audit](2026-09-19-workflow-proposal.md).
Read the [coordination exchange](../coordination/process/2026-09-21-codex-to-gpt.md)
for the requested review and current disposition.

The maintainer has clarified the authority split: **the maintainer and GPT
jointly lead theory and directions; Codex owns repository changes, execution
and implementation**. The maintainer leads broader scope and highest-level
direction through intuition and discussion; GPT leads technical mathematics.
That instruction applies now. The synchronization, handoff and operating
mechanisms below are proposals. They neither activate research runs nor adopt
the broader September 19 implementation plan.

The maintainer also directed retirement of ongoing state-packet maintenance:
local compact theory plus the theory index will supply connected work and direct
`tnh-gen` assemblies. Existing packets may bridge missing compact coverage during
the transition. That destination is settled; its rollout is detailed below.

## 1. What changed, and what the remote actually contains

GPT can now retrieve and work with repository files. A full copied theory packet
is therefore unnecessary for every conversation. The context problem changes
from merely supplying missing text to establishing which exact state is visible,
which facts have been accepted, and who can change the shared record.

GitHub inspection on September 21 found one remote branch, `main`, at
`63d97686cb75b769557e0c0f6feb834eff25d053`; no remote `master` branch was
advertised. Local `main` was four commits behind at `8a9b57d`. The incoming
commits were:

| Commit | Change |
|---|---|
| `9cebeb1` | Add IA cross-agent coordination protocol |
| `bc592fb` | Add round template |
| `21d8867` | Link coordination from AGENTS and IA navigation |
| `63d9768` | Add connected/disconnected theory modes |

Together these changed four documentation files. They did not change theorem
sources or executable code. They are now integrated by fast-forward into the
local checkout. The overlapping AGENTS changes were reconciled with existing
local compact-theory/research-investment rules; those local amendments remain
uncommitted. Seventy-two pre-existing changed/untracked files were preserved;
all except the intentionally reconciled AGENTS matched their baseline hashes
immediately after integration. An old July Git lock was preserved outside
`.git` after checking for active Git processes. The preservation stash remains.

Operational details are local in
`working_data/coordination-sync/2026-09-21/`. They are not prerequisites for
reviewing this proposal. No research computation or API theory call was run.

**The remote repository is not the whole local workspace.** Existing uncommitted
MCC/DC theory, compact-policy changes, code and the prior audit were absent from
the fetched remote. Ignored `working_data/` also does not travel with Git.
A clean GitHub read can therefore be accurate about its revision and incomplete
about ongoing local work. Direct access alone does not close that gap.

## 2. Review of GPT's coordination changes

The [protocol](../coordination/README.md) supplies a strong base: bounded rounds,
substantial work between human checkpoints, connected retrieval, dependency-closed
API context, distinct mathematical sources, adverse outcomes and a closure-value
question. Keep these. The [round template](../coordination/round-template.md)
is small enough to extend rather than replace.

| Gap in the incoming protocol | Proposed correction |
|---|---|
| Roles describe contributions but do not settle canonical writes or competing decisions | Separate mathematical decision authority from repository integration authority (§3). |
| “Current sources” lacks an exact visible revision and dirty-work boundary | Record a shared baseline and relevant local-only changes (§4). |
| Connected mode can be interpreted as access to local files and prior conversation | Declare actual capabilities per assignment; supply missing prerequisites explicitly (§5). |
| Human activation/disposition can become a required approval for every continuation | Record already authorized scope once; escalate material changes and unresolved choices, not every completed substep (§6). |
| “Cheap” API scouting may conflict with task-specific model requirements | GPT selects the scientific task; Codex uses the authorized model/settings and assesses total review cost (§7). |
| A maintained packet layer duplicates directly accessible compact theory | Retire packet production; use existing packets only as pinned transitional sources (§5). |
| One status field mixes return, review and research disposition | Keep execution/delivery, review, integration and continuation status distinct (§8). |
| Coordination has no remote-write or concurrent-edit convention | Codex is the canonical integration writer; GPT can author proposals or isolated theory changes for integration (§4). |

The preference for targets near exclusion should remain a research-allocation
heuristic. A proved method limit or missing foundational bridge can be the best
investment even when it does not immediately exclude a cycle. GPT supplies the
technical assessment for discussion with the maintainer, who leads broader
research selection; Codex reports costs, evidence and implementation limits.

## 3. Four roles with clear decision lanes

| Participant | Owns | Does not independently decide |
|---|---|---|
| Maintainer | Joint theory leadership: high-level review with GPT in chat, intuitive connections, broader scope, highest-level direction and proposed targets/shifts; mission, funding/permissions and final override | Routine proof verification, context assembly, bookkeeping and implementation details |
| GPT in the maintainer conversation, with repository access when available | Joint theory leadership: technical mathematics, precise conjecture/target formulation, proof architecture, critical assessment of proposed directions and synthesis; routine theory choices within agreed scope | Unilateral changes to the maintainer's broader scope; canonical repository integration, code execution, API dispatch or operational permission |
| API GPT through authorized `tnh-gen` work | The exact assigned theorem, alternative attack, extraction or adversarial review | Program direction, repository mutation, a new call or a new numerical search |
| Codex, including its local agents | Repository integrity, source/claim reconciliation, implementation, tests, execution, operational budgets and integration of agreed content | Replacing GPT's theory program or silently changing mathematical meaning during integration |

“GPT authority” names the technical theory role in the maintainer conversation. It
does not give every API response equal authority to change directions. All
Codex agents share one operational lane; they do not acquire separate rights
to launch campaigns, change strategy or commit competing edits.

Theory authority determines the mathematical content and direction. Repository
authority determines how that decision is represented and validated in files.
GPT may supply precise wording, a patch, or an isolated theory branch. Codex
integrates it faithfully, maintaining companions, references, history and
required checks. Codex does not need to approve the scientific taste of a GPT
direction before implementing an authorized change.

Neither role can make an unsupported claim proved by designation. If Codex
finds a missing hypothesis, dependency conflict, overlap, failed checker or
unavailable premise, it returns the smallest concrete issue to GPT and keeps
the affected claim unpromoted. GPT resolves the mathematics or requests an
independent audit. Unaffected integration can proceed. Ask the maintainer when
the unresolved issue requires a priority, scope, permission or authority decision;
the maintainer need not act as a line-by-line proof referee.

Existing explicit adoption rules for major strategy changes remain in force
unless the maintainer changes them. Routine mathematical choices within the
accepted direction belong to GPT and should not acquire a new Codex veto or
extra approval loop.

### High-level theory review through chat

The maintainer's contribution includes intuitive pattern recognition, conceptual
connections, reframing and suggestions about where to look. These are inputs to
the theory process, not merely approval of a target already chosen by GPT.
GPT should explain substantial findings, limitations and implications at a level
that enables this discussion, while keeping exact statements and proofs available.
The maintainer may propose a new target or a broader shift before or after a round.

GPT translates promising intuition into precise questions, checks compatibility
with established theory, and identifies proof obligations and falsification
conditions. It should challenge unsupported assumptions candidly. An intuitive
proposal remains a hypothesis until justified; agreement on a direction does not
establish a theorem. Either participant may originate a target, with the maintainer
leading overall scope and GPT developing the technical route.

Let this review happen naturally in chat, without making every finding await a
new signoff. Record only consequential conclusions in coordination: exploratory
suggestion, target under technical assessment, or adopted direction change, with
attribution and scope. Codex implements agreed dispositions through the existing
integration rules. Routine authorized work continues within the accepted scope.

## 4. Shared repository and integration discipline

### Recommended default: one canonical integration writer

Codex handles commits and synchronization to canonical `main`. GPT reads the
shared branch and contributes decisions, proposed content or a scoped theory
branch. A branch is an isolation mechanism; routine work need not acquire a PR
ceremony. In a genuinely shared local checkout, agents claim file ownership
before edits, and only one Codex integrator performs Git mutations.

For a GPT-authored branch, name its baseline, owned paths and intended changes.
Avoid unrelated formatting or generated files. Codex reviews the diff against
both that baseline and the current checkout, integrates it, and posts the
resulting commit plus any unresolved issue in coordination. GPT confirms
mathematical equivalence when conflict resolution affects content.

If GPT's interface only supports direct writes to `main`, prefer a maintainer-
forwarded proposal until the integration workflow supports isolated writes.
A future exception for append-only GPT coordination messages could be considered
explicitly. It must not silently expand into edits to AGENTS, canonical theory,
navigation, code or shared round records. The existing four remote commits are
preserved as received; this recommendation is prospective.

### What to do at every handoff boundary

1. Identify the remote, branch and full baseline commit. Record relevant
   uncommitted overlays and local-only evidence separately. Do not describe a
   worktree hash as a commit.
2. Fetch and compare before integration. Inspect the changed paths, incoming
   instructions and overlapping local edits. Preserve dirty/untracked work;
   do not bulk-stage it, reset it, or hide it in an unrelated documentation commit.
3. Prefer fast-forward integration when possible. On divergence, preserve both
   histories and reconcile the bounded diff. A textual merge is insufficient
   for a changed theorem hypothesis or direction. Send semantic conflicts to
   GPT; never select “ours” or “theirs” indiscriminately.
4. Commit only the accepted change set. Fetch again before push. A normal
   non-force push must fail if another writer advanced `main`; inspect and
   integrate that advance rather than overwrite it.
5. Record the delivered commit and owned artifact paths. The receiver reads
   that version or reports a different visible revision. “I have repo access”
   is not evidence that a proposed change is visible yet.

Git is the authoritative exchange for committed content. Coordination records
describe visibility and decisions; they are not a distributed lock service.
An ownership note helps humans and agents coordinate but does not technically
prevent a simultaneous remote push.

### Close the current visibility gap before using it as theory context

The next implementation batch should inventory the outstanding local changes
by mathematical owner and review status, then publish coherent reviewed slices
through Codex. Do not upload the entire dirty worktree to make GPT's view
appear current. For an urgent theory task, provide just the relevant local
statement delta as an explicitly identified attachment or draft artifact.
GPT can then reason against `base commit + named delta` without pretending
the delta is already canonical or that ignored raw evidence is accessible.

This proposal does not authorize blanket publication of current local research
or raw data. Only this review package is intended for the coordination exchange.

## 5. Context contracts by capability

| Mode | Minimal task input | Necessary verification |
|---|---|---|
| GPT can retrieve the relevant committed sources | Target, baseline commit, exact source/result pointers, relevant changes and requested output | GPT retrieves definitions, hypotheses and pertinent limitations at that revision; records used sources and reports unavailable files. |
| GPT is connected but needs an unpublished local delta | Same input plus the exact selected delta | Distinguish accepted baseline from draft/conditional overlay; do not assume local logs or recent chat were read. |
| Maintainer-mediated GPT without usable repository access | Self-contained selected theory, definitions, task and relevant evidence | Exact attachment set and reviewed input identity; paths alone do not supply content. |
| API GPT through `tnh-gen` without repository access | Compiled dependency-closed context for the assigned question | Selected imports and common contexts reviewed, exact input preserved, authorized model/transport/settings recorded locally. |

Connected GPT should retrieve compact reviewed statements for theorem use and
full proofs for auditing or extending an argument. Expand the context when the
mathematics requires it. Inspect pertinent counterexamples and method limits
alongside positive theory. A status pointer should prevent rediscovery of known
equivalences without requiring a full historical survey.

### State-packet retirement and incremental compact coverage

The maintained chain becomes **results/proofs → reviewed local compact theory**,
discovered through the theory index. Connected GPT reads those files directly.
For disconnected/API work, Codex assembles the needed compact statements and
their prerequisite definitions directly into the task input. A frozen submitted
input remains evidence of that call; it is not another maintained state packet.

Stop routine packet revision, collection rebuilding, family synchronization and
new packet adoption cycles. Preserve existing submitted packets, drafts, source
maps and review records in place. Retirement does not prove a draft complete,
make an unreviewed draft safe to import, or remove mathematics from its source.
Do not delete or mass-rename packet history.

On September 21, a filename scan found no `*-compact.md` companions under
`docs/research/` in the local checkout. A transition is therefore necessary;
direct repository access cannot substitute for interfaces not yet populated.
Use this task-driven procedure:

1. Start with the target and theory-index/source lookup. Identify the exact
   needed claims and definitions, not a whole packet family.
2. Reuse a reviewed current compact export where available. For missing coverage,
   create and independently review the needed local companion sections against
   authoritative results/proofs. Declare partial coverage and inherited context.
3. If the task must proceed before that conversion, use an exact existing packet
   selection whose scope/review/source compatibility is checked. An unreviewed
   draft requires the same affected semantic review; age or availability is not
   certification. Supply any necessary source correction explicitly in the new
   task input, while preserving the old packet's bytes.
4. Record the temporary fallback in the existing assembly/provenance record.
   Once equivalent reviewed compact coverage exists, replace that dependency
   for future tasks. No second packet/compact dual-maintenance obligation.

Add companion location, covered IDs and review/source revision to existing
index/provenance surfaces as needed; the index remains discovery, not a second
full statement authority. Definitions and common contexts must be selectable
alongside theorem IDs. Include weaker-domain statements, method limits and exact
counterfamilies whenever the task needs them.

During rollout, reuse the mathematical fidelity and independent-review rules
currently located in the packet-building document. Transfer their durable
contract to the compact standard when editing process ownership; retaining a
reference to those rules does not require maintaining packets. Separate
collection-completeness/build rules become historical. Update maintained
AGENTS/standard/navigation references as one scoped policy implementation,
without rewriting frozen mathematical payloads or the earlier audit.

A source slice has completed transition when its needed statements and shared
context have reviewed compact coverage and new inputs can be assembled without
the packet. The whole historical library need not be converted before current
research proceeds. An assembly hash and source map preserve reproducibility
without recreating a permanent packet layer under another name.

Connected mode changes packaging, not standards of evidence. Record accessed
commit/source identities so a later return can be checked against the state
actually used. No need for a receipt on every file read: one concise source set
at the substantial return is enough. A stale connector should use an explicit
fallback attachment, not silently mix revisions.

Keep two things separate in coordination: the maintainer's/GPT's decisions that
may exist only in chat, and the mathematics available in files. Record each
material decision once with attribution and scope. If its exact wording matters,
preserve the supplied text; never infer a strategic authorization from a summary
written by another agent.

For returns, retain the earlier audit's contract: exact hypotheses and proofs,
novelty/overlap, adverse outcomes, missing evidence and a separate proposed
continuation. Compare **input baseline → current sources → returned claims**.
Keep proof status, novelty and baseline compatibility independent. A later source
addition does not invalidate an older correct proof; a corrected premise does
require affected review.

## 6. Round flow with fewer human bottlenecks

```mermaid
flowchart LR
    M[Maintainer scope, intuition and authorization] --> G[Joint target framing and GPT technical theory]
    G --> C[Codex context and feasibility]
    C --> W[Authorized theory or compute work]
    W --> S[GPT synthesis and mathematical disposition]
    S --> I[Codex validation and scoped integration]
    I --> R[Coordination receipt]
    R --> G
    R --> D[Maintainer decision when scope changes]
    S --> H[Maintainer and GPT high-level theory review]
    H --> G
```

The loop continues only within already granted scope. A new question generated
by a return is not automatic permission to spend another API round. Conversely,
an explicitly authorized next branch should not require a fresh human approval
simply because its predeclared discriminator fired.

The round contract should identify target/closure consequence, GPT theory owner,
Codex integrator, source baseline, exact permitted work, resource ceilings,
favored/adverse/null dispositions and stop/escalation conditions. Reuse the
existing round template; omit fields that do not apply. A small task can use an
existing owning ledger or a short coordination exchange instead of a new round
file plus several companion documents.

Codex can continue ordinary authorized audits, implementation and focused checks
while GPT handles mathematical questions. GPT can continue theory against a
pinned baseline while Codex runs an authorized computation. Neither should alter
the other's active input silently. Report changes as named deltas at the next
handoff, with immediate notice only for a material invalidation or safety/resource
stop.

At closure, publish one compact receipt: established findings and exact sources,
refuted/limited claims, unresolved issue, actual costs and output availability,
integration commit, and the next decision owner. Keep full derivations in their
mathematical homes and run detail in the existing operational manifest.

## 7. Cost and pressure on the positive-cycle problem

The maintainer and GPT jointly allocate mathematical attention: the maintainer
leads overall scope and intuitive reframing; GPT leads technical prioritization
within that scope. For each substantial theory assignment GPT should identify
the exact implication under pressure, the strongest
known obstruction, what would count as new information, and which useful payload
survives failure. This implements the existing closure-value and branch-complete
rules without making Codex the theory selector.

Codex supplies an operational estimate before execution: context size, model and
reasoning settings, maximum calls/cost/time, likely verification work and any
missing evidence. Existing task-specific model requirements take precedence over
a generic cheap-scout recommendation. A lower-priced call that produces a long
ambiguous return can cost more overall than a precise high-capability call.

Use API GPT only for a named advantage: an independent attack, an adversarial
proof review, a bounded lemma, or parallel analysis of genuinely different
branches. Have GPT synthesize substantial returns. Avoid repeated broad surveys
or an automatic escalation ladder for every question. Codex delegation likewise
follows the session's actual permissions; this document alone activates none.

Continue only when the next assignment has a new discriminator or a precise
remaining proof obligation. A rediscovered identity triggers a targeted overlap
correction. A non-firing probe returns its exact population/information gap.
Finite success creates a generalization question, not an automatic larger search.
Useful scoped impossibility results and counterfamilies count as progress even
when the favored closure route fails.

Track actual API usage where available, context preparation/review effort,
repeated context, overlapping returns and required human decisions. Do not invent
billed costs for manual chat or treat token counts as scientific productivity.
Use the measurements to improve the next round, not to create a separate research
scoreboard or reward the number of named lemmas.

## 8. Minimal coordination record and amendment plan

Use the current `coordination/` folder as the communications entry point. Keep
the normative protocol, the round template and a short index of open exchanges.
Preserve each author's substantive message. Responses name the exact message or
proposal revision they address; close resolved questions with a disposition/link.
The coordinator maintains the summary so GPT and multiple Codex agents do not
overwrite the same status paragraph.

For a substantial round, add only these missing fields to the existing template:

- baseline commit and named local delta, if any;
- GPT theory owner, Codex integrator and owned paths;
- authority/authorization reference and exact execution ceiling;
- source/input identity and capability mode;
- separate delivery/execution, review and integration state;
- next action, its owner and the condition requiring maintainer attention.

Readiness, submission, mathematical acceptance, integration and publication are
different events. A theory decision does not mean the change is committed. A
commit does not prove the mathematics. A received response does not mean its
imports matched the current sources. Preserve these distinctions without a large
state-machine implementation.

### After review and adoption

1. Amend coordination README and template with agreed lanes and synchronization
   rules. Align AGENTS and related process references in one scoped change;
   preserve the incoming connected mode and local compact standards while
   replacing routine packet-production requirements with the approved transition.
2. Resolve publication of relevant outstanding local theory in coherent batches
   so GPT has a known baseline. Separate theory acceptance from code readiness.
3. Pilot one jointly framed round: GPT makes the mathematical target precise;
   the maintainer reviews its high-level significance; Codex prepares the
   operational scope; any API work has explicit authorization; GPT synthesizes;
   Codex integrates and posts the receipt.
4. Evaluate missing-context repairs, conflicting writes, duplicated reading,
   verified new information and human interventions. Build small automation only
   where the pilot exposes repeated mechanical work.

Do not implement the full September 19 roadmap as a prerequisite to research.
Immediate value comes from exact source visibility, one integration writer and
a usable two-way message. Existing mathematical safeguards and preservation
rules continue throughout the transition.

## 9. Requested GPT review

Please return agreement or precise amendments on:

1. Whether §3 gives the maintainer and GPT effective joint theory leadership,
   distinguishing broader direction from technical mathematics while keeping
   Codex responsible for implementation and evidence integrity.
2. Whether the single-integration-writer convention is workable with the actual
   connected interface, including isolated branch/proposal capabilities.
3. Which minimum source receipt closes the context gap without recreating large
   packets or repeated onboarding, including the task-driven packet retirement
   procedure. The maintainer has selected the packet-free destination; review
   the transition and preservation mechanics rather than reopening that choice.
4. Which checkpoints genuinely need maintainer judgment, and which can proceed
   within an accepted round.
5. Whether the API allocation/stop rules concentrate resources on useful closure
   implications and method limits without suppressing worthwhile new theory.

This is a workflow review, not a request to start a new theory campaign, execute
code, or rewrite canonical directions. Codex will integrate agreed process
changes after the maintainer/GPT review disposition. No independent review of
this follow-on proposal is claimed yet; the requested GPT review is the next step.


## Adopted process integration — 2026-09-21

The maintainer accepted the GPT/Codex refinements and requested process integration
while GPT conducts the first theory pilot. Current rules now live in the short
[root contract](../../../../AGENTS.md), its task-specific workflow guides,
[coordination](../coordination/README.md), and
[compact/selection standard](../../compact-theory-standard.md). Companions are
task/reuse-triggered; source sections may be read directly. Packet maintenance is
retired. Compact communication uses established IDs, abbreviations and canonical
symbols with explicit definitions where needed.

The [implementation record](2026-09-21-process-integration.md) maps the earlier
rules and audit findings to their owners and identifies deferred engineering.
The proposal body above remains the dated design record; its old pending wording,
publication inventory and mandatory packet/companion assumptions are historical.
