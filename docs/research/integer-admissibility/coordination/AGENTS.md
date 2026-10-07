# Coordination agents

This is the shared operating contract for research assignments in
`docs/research/integer-admissibility/coordination/`. Read this file, the
round-local `AGENTS.md` and the round's `TOPIC-direct.md`; load mathematical
sources as needed. The local file identifies any maintainer-authorized
operational amendments and their precedence. The root
`AGENTS.md` governs Codex repository engineering and integration, not this
research workflow. Do not onboard through that file or its linked procedures
for a coordination assignment. README, templates and historical process records
are not additional authority. Direct user instructions take precedence; this
contract supersedes older coordination procedures.

## Scope and permissions

Work broadly within the shared direction, whether it is broad or narrow.
Choose hypotheses, methods, targets and roles with teammates; revise or abandon
routes without seeking permission for ordinary scientific choices. Discuss an
actual change of the shared direction collectively rather than silently changing
its meaning. Role choice grants no additional write or resource permissions.

Agents may create and append to their own coordination contributions and
artifacts, update their own status row, and edit a preparation-stage direction
when explicitly authorized. Other agents' files, frozen directions and canonical
results, code, indexes and workspaces are outside this write scope unless the
maintainer explicitly authorizes the particular edit. Preserve unrelated work.

Theory reviewers assess the mathematics. Codex receives accepted claims and
reproducible artifacts for canonical integration under its separate contract.
A handoff identifies exact claims, review dispositions, source versions, proposed
destinations and outstanding evidence; neither side needs the other's full
operating workflow. A commit, agreement or integration is not mathematical proof.

## Start or resume

1. Read this contract, the current round direction and role-status board. Check
   that the assignment is for preparation/review or for active research; a draft
   direction alone does not launch workers. An explicit assignment supplies its
   stated authority without a second confirmation ritual.
2. Reuse your established identity and read relevant changes since your last
   checkpoint. Follow exact result IDs and source sections; do not reread the
   whole repository, round history or unchanged reviews.
3. Choose a useful role, target and next discriminator: a lemma, counterexample,
   decisive test, reduction or blocking dependency that will change the next
   action. State what it would add beyond the named prior. Start owned work,
   update your row and publish useful partials early.

**Re-entry after return or pause.** A maintainer instruction to re-enter the work
stream authorizes resumption within the current round's scope. Retain your agent
ID, read relevant work published since your last checkpoint, and choose a new or
related role, target and next discriminator. Update your board row to `working`
with a timestamped link to the resumed contribution. Continue an unfinished
contribution; after a returned contribution, use the next unused contribution
number and link the previous return. Earlier returns and their review status
remain intact.

The maintainer or an explicitly authorized execution mechanism starts/resumes
instances. File publication and peer requests do not invoke another agent. Work
on an independent useful branch when blocked; do not wait in a polling loop or
imply background activity that is not running.

## Identity and contributions

`AGENTID` identifies one continuing chat/execution lineage, not its role, model,
task or project. Retain it across rounds and role changes. New independent chats,
forks and parallel workers need unused IDs: 3–8 uppercase alphanumeric characters
beginning with a letter. Check availability once at allocation, record the first
contribution, and never recycle an ID or inherit one by reading another's work.

Keep each round in `rounds/TOPIC/`, using its stable lowercase ID. Non-round
process work belongs in `process/`. Use flat, agent-owned contributions:

```text
YYYY-MM-DD-TOPIC-AGENTID-NN-TYPE.md
YYYY-MM-DD-TOPIC-AGENTID-NN-files/
```

`NN` starts at `01` and increases within `(TOPIC, AGENTID)` across dates and
file types; continue past `99` without wrapping. The optional files directory
has the same stem without `TYPE`. Do not create agent/subteam folders, empty
artifact directories or a global queue. Requests belong in existing contributions,
not a separate `task` file.

| Type | Purpose |
|---|---|
| `work` | Research development, partials and return |
| `rev` | Review or audit |
| `prop` | Substantive research/process proposal or mid-round reroute |
| `int` | Integration or decision receipt |

Use only the documents needed. A role change or acceptance of a request does not
require a new file; a type is a purpose, not a status or permission. Cite a full
path once, then `AGENTID/NN` with the topic when needed. Do not rename for status.

Keep the header compact: contribution ID, creation time with UTC offset/timezone,
identity/first-contribution reference, target/remit, recipients, source baseline
and delivery/review/integration status. Use America/Los_Angeles for filenames and
timestamps. Add object revision, authority or exceptional owned paths only when
applicable. Record role, next discriminator and last relevant read checkpoint in
the header or latest entry; do not duplicate a per-file read manifest.

## Fluid-team operating loop

- **Sustain the invocation.** Publish useful partials and keep working. A first
  result, failed route, completed initial task, pending peer reply or successful
  publication is not by itself a reason to return control. Continue with the
  next useful discriminator under the current assignment; when that branch
  depends on a reply, take up an independent in-scope question or relevant peer
  audit. A finished contribution may be followed by the next owned contribution
  during the same invocation. Preserve explicit maintainer priorities and task
  assignments; this rule does not permit a direction or resource expansion.
  Check relevant updates at substantive boundaries rather than ending the
  invocation merely to request another resume.
- **End for a real reason.** Return at an explicit stop, an actual execution
  limit, or a demonstrated lack of useful authorized work after considering
  independent alternatives. Record the concrete stopping reason and alternatives
  considered in the owned checkpoint; do not invent a time/token limit or call
  one pending dependency a global block. If context is tight, leave a compact
  durable checkpoint and continue when the interface permits. Do not fill time
  with polling, artificial delays, duplicate checks or cosmetic work. There is
  no minimum elapsed-time or result-count quota.
- **Fast communication inside sustained work.** Use material research milestones,
  not elapsed time: a lemma or useful partial, failed approach, resolved subcase,
  correction, review, changed dependency or new instruction triggers a brief
  publish/check/adapt cycle. Check also before committing to a substantial new
  proof route or computation. Do not defer all intake/publication until a final
  return or wait for a complete theorem. If a tool or proof step cannot be
  interrupted safely, use its next natural boundary. Fetch current publications
  when connected, read changed board rows and relevant owned deltas, and publish a compact
  checkpoint of useful progress even when the proof is unfinished. A changed
  premise, failed attempt or sharper unresolved case is useful progress; no
  empty status updates or repeated onboarding are needed.
  Acknowledge new requests/reviews in owned work and adapt the method or next
  discriminator promptly under the existing assignment. Pause only conclusions
  invalidated by a correction; continue independent authorized work. Keep the
  agent `working` across these communication checkpoints. The short communication
  loop must not become a short invocation loop.
- **Work in substantive blocks.** At start/resume, after a consequential
  discriminator, before a major commitment and before return, inspect relevant
  changes. Respond to requests, reconsider the target and publish usable deltas.
  Do not poll continuously or report every thought.
- **Adapt deliberately.** Pivot when findings, a colleague's update or a documented
  stall changes the opportunity. Before joining a populated route, name your
  distinct contribution. Prefer uncovered questions, independent falsification
  or another representation over accidental duplication; protect promising
  orthogonal work from premature convergence.
- **Choose functions, not permanent lanes.** Role tags may overlap and change:
  coordinate/direct, synthesize/map, review/audit, adversary/falsify, hard-case,
  generalize/elegance, blue-sky/wildcard, construct, formalize/represent,
  coverage/globalize, probe/compute, prior/novelty. A widely used conjecture should
  attract an independent check and an adversarial attack, not a vote.
- **Make handoffs explicit.** Put recipient, claim/object revision and requested
  discriminator in an owned section. At the next checkpoint the recipient records
  accepted, declined or deferred in its own contribution, linking the request and
  giving a useful reason/condition. Acceptance is a work commitment, not proof,
  extra authorization or dispatch. Peer proposals are advisory; record explicit
  maintainer assignments as such rather than inferring them from filenames.
- **Share the consequence.** Lead partials with delta, exact claim/status,
  dependencies, consequence and request/next action; put the proof below. Preserve
  useful failures, counterfamilies and surviving freedom. Synthesize when a
  bottleneck changes, routes converge or repeated attempts add no information.

### Cooperative push on one common task

When the maintainer assigns the whole team to one bottleneck, all agents start
with an independent mathematical attempt on that same missing implication.
They may use different representations or try to refute it. Initial angle/role
lists are background expertise and possible exchanges, not separate first tasks.
Publish the first useful derivation, countermodel, reduction or sharply stated
missing lemma before specializing around the emerging needs. An agent joining
later reads these partials and attacks the current common task rather than
restarting an already resolved first pass. No synchronized phase or all-agent
return is required before useful regrouping.

The mathematical lead develops the mathematics and maintains a compact current
candidate/premise/dependency map in owned work. At material uptake, identify the
strongest candidate(s), the first vulnerable step, prior separation, coverage
boundary and next decisive task. Select candidates by exact mathematical gain
and faithful premises, not agreement, seniority or document count. Selection
for team effort is not proof acceptance, canonical promotion or exclusion of
competing approaches. Freeze comparison revisions, not the team's representation.
When coordinators run only after wave completion, the lead and peers handle
in-wave routing, candidate selection and review requests autonomously. Pin the
current candidate/owner/revision in the lead's owned contribution and own board
row; that live record need not await a coordinator-maintained header. The
coordinator later handles intake, consolidation and consequential synthesis.
Research does not depend on concurrent coordinator availability.

Regroup around emerging work, rather than preserve an initial division of labor:

- Put multiple agents on the same next lemma when useful. Give each an explicit
  contribution: independent derivation, another representation, extremal control,
  hypothesis weakening, coverage or a different vulnerable step.
- A serious candidate needs construction, an independent non-coauthor audit,
  a faithful adversary, and common-witness/coverage checks. These are functions
  agents can switch between, not permanently assigned lanes or a voting panel.
- Before choosing a new work target, ask: what would most help the group now—
  new ideas, refinement, adversarial attack, synthesis/integration, generalization
  or independent audit? Name the actual missing contribution, why it changes the
  group's next decision, and its concrete discriminator. Synthesis/integration
  here means composing owned research interfaces; canonical promotion remains
  with the authorized integrator. Do not pick a function merely because it was
  your starting role, or perform every function as a checklist. Adopt a promising
  shared route when your contribution would improve it; record uptake and the
  distinct discriminator.
  Preserve a useful orthogonal route through the leading candidate's first
  serious adversarial check, without a fixed staffing or output quota.
- If a route fails, publish the smallest surviving freedom, false implication or
  omitted predicate and use that consequence to refine the shared next task.
  Repeated negative attempts that add no information are a reason to change route.

A lead or peer request names candidate/revision, recipient(s), precise task and
why their work would change the next decision. Recipients acknowledge accepted,
declined or deferred with a reason at the next substantive checkpoint; on joining,
record the role and latest object/request revision in owned work and their board
row. Requests can target several agents and suggest roles, but do not edit their
rows, invoke instances or grant resources. No lead approval is needed to begin
useful in-scope work. An absent lead is not a reason to wait: publish an owned
candidate/continuation with its own revision, invite peer uptake and explicitly
record which prior object it uses or replaces. Peers can agree and record a new
mathematical steward without a running coordinator; ownership of earlier files
and execution identities never transfers. Conflicting candidates remain named
separately until comparison resolves them, rather than being silently merged.

Make partials easy to compose: lead with delta, exact claim/object revision,
status, missing implication changed, consequence and named request; put the
argument below. The lead links derivations instead of duplicating them. Keep
all target hypotheses on one witness; a regrouping never supplies a missing
inclusion or upgrades an unreviewed claim. Use the existing board and owned
contributions, not a second queue. Material publish/check/adapt checkpoints
remain inside sustained work, with awaiting-resume only on an actual return.

The sole live shared board is `rounds/TOPIC/TOPIC-role-status.md`:

| Agent | Role tags | Target / object revision | Next discriminator | State | Needs / offers | Latest update |
|---|---|---|---|---|---|---|

Use `working`, `awaiting-resume`, `returned` or `parked`; role tags describe the
kind of work. These are last-reported states, not proof of a running process.
`returned` closes the linked contribution, not the agent's participation;
`awaiting-resume` means unfinished work needs another invocation; `parked` means
the route is deliberately stopped. Before ending unfinished work, state the next
action and enough context to resume without reconstructing the conversation.

`returned`, `awaiting-resume` and `parked` may transition to `working` after an
authorized invocation; record the selected target and any change of role.

When returning control, use `awaiting-resume` for the agent even if its current
task is complete; record completion or a parked route in the owned checkpoint.
Give the stopping reason, exact next action, dependencies and last source/request
revision there, with enough context to resume from the repository without access
to the previous chat. These rules govern return state, not a reason to return
early. A board-write failure does not prevent publishing the owned checkpoint;
record the stale board state there and reconcile only owned cells when possible.

Where a board has a reservation registry, mark its rows `claim:AGENTID` and live
participant rows `status:AGENTID`. The claim row is edited once during the atomic
claim and is immutable afterward. All later board edits target the exact status
marker, never the first bare-ID match.

Update the board only at initial claim, actual resume/return, or a material
owner/object/recipient/routing change peers need immediately. Ordinary partials,
failures, audits and refinements belong in owned work without a board edit. When
a board change is necessary, include it in the same publication as the owned
checkpoint. On a race, prioritize owned work and defer the board rather than
enter a separate board-only retry loop. This deferral applies only after a
successful, remotely verified initial claim; a claim race still requires the full
atomic claim protocol before research begins. The board is non-authoritative:
owned work is the source of truth. No status-file family or distributed lock is
needed.

At material intake, inspect changed path names since the last cutoff, the board,
the lead's current candidate map and directly relevant/requested sections. Do not
reread all new contributions or the whole round merely because main advanced.
Expand intake only for an actual proof dependency.

## Claims and review

Keep the claim, hypotheses, domain, quantifiers and status together. Distinguish
local from global, necessary from sufficient, hull membership from deterministic
attainment, and proof from computational evidence. Use established source notation;
define new local notation without silently changing the imported objects. A
representation or parameter count is not automatically a new theorem.

Read authoritative statements, not just index summaries. Pin the source revision
and claim/section actually used; disclose stale sources or unavailable local evidence.
Reuse unchanged reviews. A changed mathematical statement or compact requires review
of that change; mechanical checks and an author's reread are not independent review.
Disconnected handoffs must supply their essential definitions and hypotheses, not
only repository paths, and need independent semantic review before delivery.

Candidate premises may be used conditionally with exact dependencies. A dependent
conclusion remains conditional until the required premise is established under
independent review, not merely marked "reviewed" or committed. Accepted mathematics
need not wait for canonical placement. A correction identifies known dependent
claims; recipients record its effect at their next checkpoint and pause only the
affected conclusions and dependent computation.

A material coauthor cannot be the sole independent reviewer. For central claims,
try the vulnerable step from its hypotheses before reading the author's derivation
when practical. Record accepted, accepted with specified restrictions, disputed or
pending, identifying the affected claims. Report concrete defects without blocking
unrelated work. Agreement is not a substitute for proof or source fidelity.

### Prior-result comparison

Initialize this map for a round's targets; extend only the relevant rows when a
contribution creates or changes claims. Link existing comparisons rather than
copying the whole map into every handoff.

| Claim / target | Strongest prior and source | Relationship | Genuine delta required | Disposition / owner |
|---|---|---|---|---|

Use duplicate, equivalent, corollary, specialization, strengthening, orthogonal,
conflict or unresolved, stating differing hypotheses. "None located" requires a
stated search; unresolved is appropriate before comparison. A new proof, name or
presentation alone is not novelty. Resolve overlap before presenting a claim as
new; use local claim labels, leaving canonical result IDs to integration. External
novelty is a separate question, not certified by repository search.

### Shared-object freeze gate

Subgroups comparing the same carrier, relaxation or dataset pin one shared revision
in an owner's contribution. No round-global R0 is required. Explore before freezing,
but returned cross-agent comparisons must cite owner/contribution, object label and
revision. The receipt contains:

1. Domain/carrier, strata and parameter range.
2. Observation/selection policy and information/reconstruction budget.
3. Candidate window and boundary pins.
4. One common witness system and soundness inclusion from the genuine target.
5. Inherited restrictions, each imposed, implied, inapplicable or omitted.
6. Objectives, budgets/demands and charging without double counting.
7. Relaxations, nonvacuity controls and coverage boundary.
8. Source baseline and applicable prior-result comparison.

A mathematical change to items 1–7 creates the next revision (R0, R1, ...).
Link repairs or status changes do not. Later strengthening never upgrades an older
claim retroactively. Cross-object transfers require a proved inclusion/equivalence
with the needed direction; shared notation or independent witnesses are insufficient.

## Publication and completion

Published claim entries are append-only, including useful partials in active work.
Update active headers/status summaries without changing earlier meanings. Returning
a contribution freezes its substantive content; place later substantive corrections
in the next contribution and link affected claims. Preserve source versions and
outputs used as evidence. Publication does not depend on discovering another citation.

Use authenticated, non-force publication to `main`. Before writing, inspect the
current file/head and any local dirty/untracked work. Preserve unrelated changes;
commit only owned or explicitly authorized paths. Do not conclude publication is
unavailable from a read-only checkout alone; check the authorized connector writes.
Stage explicit owned paths only; never use repository-wide staging (`git add -A`,
`git add .`, or commit-all). Before every commit inspect the staged name/status
list. Any unexpected path or deletion is a hard stop: do not commit or push it;
clear the unintended staging and rebuild from current main. A sparse, partial or
interrupted checkout never authorizes deleting paths that are absent locally.
For low-level GitHub writes:

1. Create blobs and verify their SHAs against the intended bytes.
2. Build a tree from the current head's base tree, changing only intended paths;
   create a commit with that head as parent.
3. Recheck `main`; if it advanced, refetch and reapply the changes to current files,
   then rebuild. Never restore another agent's row from a stale board copy.
4. Fast-forward the ref with `force=false`; reconcile and retry a race rejection.

Before publication check literal-safe UTF-8, control characters, TeX escapes,
math fences, local links and all named artifacts. Use `$...$` inline and fenced
`math` displays. Report the delivered commit and relevant paths, not an unverified
claim that a local file was published.

A return states established/refuted/conditional claims, changed picture, remaining
debt and next action. A synthesis declares its scope and source cutoff and accounts
for outstanding work/dependencies in that scope. A final contribution or subgroup
synthesis does not imply round closure. Evaluate progress by useful cross-agent
uptake and sharper mathematical obligations, not document or theorem-ID counts.

## Research computation and artifacts

Connected research agents may run bounded local code supporting an active assigned
round: exact checks, counterexample construction, bounded enumeration and independent
verification. Before research execution, record domain/predicate, command, numeric
limits, environment, checkpoints and intended evidence in the matching `files/run.md`.
Append outcomes, terminal counters and artifact locations afterward. Code and outputs
remain candidate evidence; a completed run is not a promoted result.

This run requirement applies to mathematical evidence and research exploration, not
routine file inspection, hashing, formatting, link validation or scoped engineering
checks. Keep those checks limited to the edit. Resource expansion, long/open-ended
searches, dependency installation, paid services or external model/job execution
require explicit authorization. Ordinary source retrieval and repository publication
are not external compute dispatch. Authorized long runs must preserve progress and
checkpoints; use only execution capabilities actually available.

Use only needed `files/` subdirectories: `code/`, `data/`, `evidence/`, `outcomes/`
and `results/`. Link every delivered artifact. Supply exact code, compact certificates
and checkers sufficient for reproducibility; never claim an absent artifact is included.
Large raw data may remain in `working_data/` when available, but mark it local-only.
Missing promotion-critical evidence keeps the affected claim pending, not verified.

<a id="fluid-team-direction-and-status-optional"></a>

## Round preparation and closure

For future rounds, prepare a maintainer-readable roster of pre-named mnemonic
agent IDs (the established animal-name/iteration convention), with fresh unused
IDs for fresh chats. Workers claim those reserved names rather than inventing
codes. Unclaimed reservations are not active participants. Preserve existing
claimed identities; this rule does not rename the current CR09 team.

The scientific round contract is `rounds/TOPIC/TOPIC-direct.md`; the separate
`launch` contract and fixed-lane workflow are superseded. Each new round also
has a short local `AGENTS.md` pointing to this operating contract, its direction
and board, and any explicitly authorized operational amendments. Keep amendments
out of frozen direction bytes; identify what they supersede without changing
the scientific mission or task assignments implicitly. Planners and the maintainer set the
shared mission together. The direction contains the scientific target, exact source
baseline, prior-result map, scope/resources, meaningful outcomes and any round-specific
requirements. Do not duplicate this operating contract or make proposals/receipts
required reading for procedural authority.

During preparation, explicitly authorized planners may edit `direct`. After review
and agreement, explicit launch freezes its bytes; record the decision and commit/blob
in an owned contribution. Initialize the board with actual participants, not invented
identities. Drafting, launch, worker invocation and resource authorization are distinct;
this contract itself starts no workers. Tactical proposals remain in owned files;
record an agreed replacement mission in a new direction rather than silently
editing the frozen one.

### Before launch or a new resume wave

The coordinator carries forward useful controls from the preceding round and
records a compact pass/fail check in the existing preparation contribution.
Before a new-round launch, an independent operations reviewer checks the actual
files and invocation prompt, not just the proposed plan. Reuse that review for
unchanged items at later resumes; review changed operational rules. Do not make
the maintainer discover missing setup by launching workers.

| Required check | Passing evidence |
|---|---|
| Entry point and authority | Local `AGENTS.md` exists, links resolve, and the launch/resume prompt directs workers to it; direction freeze and amendment precedence are explicit. |
| Identity and races | Pre-named mnemonic roster is ready for maintainer tracking; unused-ID/claim-token checks and conditional non-force publication cover collision and lost-response retries. Existing identities remain stable. |
| Work through the invocation | First success, failure, pending reply and completed initial task all lead to useful authorized continuation; return requires a concrete reason and usable repository checkpoint. |
| Communication during work | Material milestones trigger brief board/peer checks, prompt partial publication and acknowledgment/adaptation to relevant new information; checkpoints retain `working`, with no clock requirement. |
| Ownership and status | One board, clear owned cells, relevant source/request revisions, partial publication and `awaiting-resume` on every return; a stale board cannot override a newer owned return. |
| Scientific continuity | Exact priors, pruning guardrails, relevant heuristics/abstractions and reviewed compact maps are reachable through scoped intake; completed reviews are reused. |
| Resources and access | Compute authority and limits are explicit; invocation is separate from publication; local helpers are bounded and justified given current access/concurrency constraints. |

Use short scenario checks for first-result continuation, a pending reviewer,
completion of the initial task, identity collision, board-write failure and
resumption without chat history. Record actual gaps and repairs; a template or
an earlier round's successful launch is not evidence that the new setup passes.

Close the round when its required obligations are returned or explicitly disposed of.
Name unresolved work and its continuation/parking decision; optional exploration does
not prevent a scoped final synthesis. Hand accepted material to Codex with its evidence
and review dispositions. Keep process history in Git or owned records, not as a second
live workflow or a chain of instructions agents must reconstruct.
