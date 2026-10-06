# Research workflow audit and proposal

Date: 2026-09-19. Status: **proposal for maintainer review; not adopted policy**.
Scope: repository processes, with IA and the current DC/MCC campaign as the
operating examples. Includes local agents, maintainer-mediated GPT handoffs,
and task-authorized `tnh-gen` campaigns.

This audit recommends changes to process, not to the mathematical program.
Existing instructions and task-specific permissions continue to govern.
Only this proposal was created. Existing dirty work, research records, source
code, data, directions and handoff payloads were preserved.

## 1. Recommended decision

**Keep the mathematical safeguards; reduce the work required to apply them.**
The largest recurring costs are repeated context loading, disagreement among
status summaries, manual assembly of external context, and repeated operational
bookkeeping. The recent layout migration and compact-theory policy already
provide much of the needed foundation. Another broad reorganization would have
lower immediate value than making that foundation easy to use.

Recommended order:

1. Repair the onboarding route and consolidate normative process ownership.
   Make `AGENTS.md` a short mandatory contract and task router.
2. Standardize one handoff-and-return contract for both manual and automated
   theory work, built on the adopted compact-theory workflow.
3. Make current administrative status and exact handoff dependencies explicit;
   derive summaries and detect stale exports mechanically.
4. Reuse a small amount of run, checkpoint and manifest infrastructure across
   future probes. Keep mathematical predicates and branching in their owners.
5. Pilot explicit campaign authorization with resource and scope boundaries,
   so the maintainer reviews consequential choices instead of every routine
   continuation.

Adopt items 1–3 first, using one forthcoming DC handoff/return as the pilot.
Items 4–5 should follow only when their concrete implementation and permission
boundaries are reviewed. No new external submission or research computation
is requested by this proposal.

### Measured baseline

These are local working-tree observations, including in-progress user work.
Words are whitespace-delimited counts, **not model tokens**. Sizes measure
logical file bytes, not Git history, allocated disk space, or necessary context.

| Measure | Observation | Consequence |
|---|---:|---|
| Root `AGENTS.md` | 626 lines; 5,368 words | Every agent pays a large process-loading cost. |
| AGENTS + results standard + compact standard + packet rules | 11,816 words | An agent following all linked theory rules can load considerable repeated process before mathematics. |
| AGENTS + IA navigation + stable direction pointer + IA17 | 10,451 words | A naive program-onboarding path is expensive even before a local theorem task. |
| Theory result index | 10,969 lines; 56,855 words; 487,653 bytes | Useful as a searchable catalog; unsuitable as a default context attachment. |
| Nonignored Markdown paths inventoried | 1,483 repository-wide; 1,173 under IA | Filename search alone produces a large mixed current/historical surface. |
| IA Markdown path classes | 474 under `archive/` or `snapshots/`; 699 elsewhere | The latter includes drafts and old directions; it is not a count of active documents. |
| IA navigation READMEs inspected | 57; 17,091 words combined | Navigation needs distinct local and program responsibilities. |
| Files under `working_data/` | 54,388; 35,860,972,528 bytes, excluding `__pycache__` | Local reproducibility and discoverability are substantive systems concerns. |
| Flat `tools/` surface | 717 Python files and 134 zsh files | Reusable infrastructure is difficult to distinguish from historical per-run scripts. |
| Prepared MCC `joint-03` input | 298,512 bytes; recorded estimate 105,481 input tokens | A concrete context-cost example; the manifest already says a newly selected revision is required. |

The last payload was not submitted by the recorded attempted dispatch. Its
earlier readiness check predates the newly adopted selection policy. This is
evidence for implementing that policy, not a claim that the old payload is
currently approved or that all its mathematics is redundant.

## 2. Findings and evidence

**F01 — Onboarding points to competing or missing entry points.**
[Root README](../../../../README.md), lines 81–107, contains nine unresolved
path-shaped backtick references, including pre-migration IA locations.
[Research README](../../README.md) is 501 lines and repeats extensive research
status. [Thread map](../../thread-map.md), lines 8–58, still advertises
Direction 07 as the current active synthesis.
[Direction index](../directions/README.md), lines 3–8, says 16.5; the
[stable pointer](../directions/integer-admissibility-directions.md) selects 17.
An agent can obey the advertised reading route and begin from obsolete context.
Retained historical mathematics is not the problem; current labels are.

**F02 — Global rules contain specialist procedures and duplicate contracts.**
[AGENTS](../../../../AGENTS.md), lines 204–271, repeats streaming, manifests,
detachment and partial-run requirements across three sections. Handoff
self-containment and document-type rules recur there and in the
[results standard](../../results-file-standard.md),
[compact standard](../../compact-theory-standard.md), and
[packet rules](../state-packets/reference/packet-build-rules.md).
The policies are largely sound, but each additional normative copy creates
another place to read and synchronize.

**F03 — Some operative instructions disagree, beyond ordinary repetition.**
[Reference instructions](../../references/README.md), lines 15–17, require a
workspace-root `sources.md`, conflicting with directory-only workspace roots
and the implemented `references/` placement.
[Working-data README](../../../../working_data/README.md), lines 13–15, makes
manifests sound optional for expensive runs, while AGENTS requires them for
every probe outcome. The
[CTF prompt standard](../descent-completion/cap-tower-first-return/prompts/README.md),
lines 37–56 and 107–109, requires every new probe/preflight and complete tables;
current packet rules select only task-relevant evidence. Its permission for
small local calculations also needs an explicit distinction between symbolic
reasoning and numerical execution. AGENTS additionally places probe PNGs in
`working_data/` at line 227 and research plot PNGs beside documents at lines
617–623 without a clear promotion discriminator.

**F04 — Administrative status is copied into too many documents.**
[Packet rules §9](../state-packets/reference/packet-build-rules.md#9-current-build-boundary)
describes revision-02 drafts; program
[packet navigation](../state-packets/navigation/README.md), line 19, describes
revision 03; local
[DC navigation](../descent-completion/state-packets/navigation/README.md)
identifies DC-04 and SH-02. Some older dependency pins are intentional and
must stay pinned. Mutable build status does not belong inside normative rules.
Similarly, IA navigation labels DC-01 as local directions while DC navigation
advertises the user-authorized DC-02. A program's adopted selection and a
workspace's latest local revision need distinct labels.

**F05 — The context gap appears in received mathematics, not just file access.**
The [MCC return audit](../descent-completion/relative-response/archive/audits/RR-MCC-return-audit.md),
lines 8–19, preserves a received excerpt but records missing prior conversation
and external verification attachments. Reported external panel counts were
correctly treated as unreproduced. Its claim-disposition and symbol tables
then distinguish existing imports, qualified claims, new mathematics and open
proposals. This is excellent integration work, but its structure should be
the normal handoff/return interface rather than reconstructed after receipt.

**F06 — Relevance, novelty and exact input identity need to travel together.**
[DC work Entry 5](../descent-completion/work/DC-work-01.md#entry-5--minimality-return-and-factor-bound-overlap)
records an external derivation of already available DX bounds. The
[campaign manifest](../../../../working_data/descent-completion/mcc-barrier/notes/barrier-summary.md),
lines 538–599, records the large prepared input, its exact identity, an
approval-review rejection before dispatch, and the later compact-policy
change. Supplying ever more source text does not by itself prevent rediscovery
or make a return comparable to the live repository.

**F07 — The new compact-theory workflow should be implemented, not replaced.**
The [2026-09-19 standard](../../compact-theory-standard.md) already requires
exact source statements, explicit partial coverage, independent review and
affected-export invalidation. No `*-compact.md` companions were found under
`docs/research/` during this audit. That is an adoption-stage observation,
not evidence that historical sources violate a retroactive requirement.
The next task should establish a useful narrow companion and prove the full
selection/return loop, rather than convert the entire library.

**F08 — Compute recoverability is strong; operational reuse is weak.**
Recent [barrier](../../../../tools/probe_mcc_barrier.py),
[prefix](../../../../tools/probe_mcc_prefix.py),
[endpoint](../../../../tools/probe_mcc_endpoints.py),
[pinned-head](../../../../tools/probe_mcc_pinned.py), and
[entropy](../../../../tools/probe_mcc_entropy.py) tools independently implement
writers, progress/checkpoints and completion handling. Five sampled collector
summaries total about 16.02 seconds of collector time. The encompassing
campaign has 39 Markdown notes totaling 318,640 bytes, including its 599-line
operational summary.
Many notes contain necessary mathematical review; these figures do **not**
measure avoidable overhead or all campaign work. They do show why administrative
cost matters even when a particular collector is short.

**F09 — Mutable operational status can disagree with appended history.**
[Entropy execution note](../../../../working_data/descent-completion/mcc-barrier/notes/entropy-execution.md)
starts prepared/unrun and later records completion.
[Prefix execution note](../../../../working_data/descent-completion/mcc-barrier/notes/prefix-execution.md)
starts with an unlaunched renderer and later records its completion.
The solution is a small current-status view derived from events, while retaining
the events. It is not rewriting chronological research entries.

**F10 — Layout preservation is mature; semantic navigation checks are narrow.**
[Existing layout tooling](../../../../tools/ia_layout.py), lines 116–139,
checks selected IA Markdown file targets, strips fragments, skips protected
history and prompts, and does not examine root README backtick paths or
agreement among current-state labels. The
[layout registry](IA-layout.json) already preserves 57 workspace roots,
1,473 exact moves, 66 directory moves and 1,086 protected-file identities.
Extend that investment. Replacing it or flattening the directory structure
would add migration risk without resolving current-state ambiguity.

**F11 — Local persistence and portable reproducibility are different promises.**
`working_data/` is intentionally ignored; tracked ledgers point to evidence
there. The [September migration](2026-09-09-IA-reorg.md) explicitly preserves
local operational records and keeps theorem-critical certificates tracked.
An off-machine backup and restore policy was not established by this audit.
That does not prove backups are absent. A clean clone should distinguish
understandable tracked mathematics, locally available evidence, and evidence
requiring restoration, rather than silently implying equal availability.

**F12 — Engineering and release entry points lag their own source records.**
The [module map](../../../module-boundaries.md) puts browser/visualization
dependencies behind extras, while [pyproject](../../../../pyproject.toml)
includes Selenium and webdriver-manager in default dependencies.
119 of 134 zsh files in `tools/` contain the absolute repository path.
Root README says there is no release process; the
[release strategy](../../../release/release-strategy.md), lines 26–38, uses an
old manuscript path and says no Zenodo identity is recorded, while the
[artifact register](../../../release/artifact-register.md) records a reserved
DOI. These are local-document findings; external publication status was not
queried. Release work should load its own rules only when needed.

**F13 — Notebook and explainer actions need clear, lightweight boundaries.**
[Explainer implementation guidance](../../../explanations/impl-note.md),
lines 59–61, prescribes clearing figure outputs before commit, while
[notebook modernization](../../../notebook-import-modernization.md), lines
53–59, preserves outputs unless a cleanup pass is explicit. Clarify this scoped
exception prospectively. The
[V5 boundary explorer](../../../explanations/ia-v5-boundary-explorer/README.md),
lines 25–31, usefully excludes research-ledger and preregistration overhead
from an explanation artifact. Meanwhile,
[`collect_study`](../../../../collatz/mcc_experiments.py), lines 469–487,
loads matching saved data or prepares and launches a new study. That behavior
may be intentionally authorized; separating inspect/reuse, prepare and launch
would make missing or stale data distinct from a request for new computation.

## 3. Proposed process architecture

### One owner for each fact

Keep the present purpose-specific workspace folders. Clarify the authority of
each layer and make copies either explicit versioned exports or generated views.

| Fact or action | Authoritative home | Update trigger |
|---|---|---|
| Mandatory agent behavior and task routing | Short root `AGENTS.md` | Explicit process revision |
| Detailed mathematical publication contract | Existing results/compact/packet standards, with normative duplication removed | Contract revision |
| Current program priorities and debts | Active IA direction | Accepted strategy reconciliation |
| Local program direction | Owning workspace direction | Accepted local strategy change |
| Theorem statement, domain and proof | Owning results/proof source | Verified claim change |
| Minimal exported theorem interface | Reviewed compact companion | Covered source change |
| Exact reusable theory assembly | Versioned packet and dependency record | Reviewed assembly revision/adoption |
| Historical reasoning, failed routes and theory proposals | Append-only owning work ledger | Substantial theory push or completed compute round |
| Discovery by result ID | Existing result index, eventually with generated compact lookup | Result promotion/change |
| Run configuration, progress and outputs | Owning `working_data/` campaign record | Run lifecycle event |
| Handoff inputs, review, submission and return identity | Existing workspace provenance/operational record | Handoff lifecycle event |
| External literature imports and attribution | Existing workspace `references/sources.md` and citations in relying results | Verified source/claim intake or revision |
| Manuscript version and date | Existing `release/release.json` | Governed manuscript release change |

**Administrative freshness must not imply strategic adoption.** A workspace
may have newer reviewed mathematics or a newer local direction than the last
program reconciliation. Show both facts with their distinct roles. Keep IA
debts only in IA directions; do not put them in another registry or propagate
them into constituent workspaces.

For literature intake, reuse the existing source register: exact claim locator,
inspected version/date, stable bibliographic identity, local translation and
logical-import versus comparison role. Relying results retain their citations
and hypotheses. Historical citation repairs use appended ledger entries.

### Short root instructions, task-specific reading

Target roughly 100–140 lines and at most 1,200 words for root instructions.
Retain the rules an agent must know before choosing a task: authority routing,
dirty-work preservation, focused tests, research authorization, evidence/status
boundaries, one-way IA governance, frozen history, output placement, and the
current default external-handoff policy. Route specialist details through a
small task table.

| Task | Additional process reading | Initial research context |
|---|---|---|
| Fix library/tool code | Module boundaries; compute contract if it executes research | Named source/tool and affected tests |
| Maintain notebook/explainer | Notebook modernization and explicitly applicable local design rules | Named notebook, source mathematics, saved data and affected helpers |
| Import external literature | Existing references/source-register rules | Exact relied claim, inspected source version and local notation translation |
| Ingest theory return | Results/compact rules; return checklist | Exact sent input, returned claims, selected current sources |
| Prepare theory handoff | Compact/packet selection rules | Target, relevant statements/definitions and pertinent limitations |
| Run authorized computation | Compute/run contract | Owning preregistration and governing branch |
| Reconcile strategy | Direction/continuity rules | Current direction and relevant new ledger entries |
| Build/publish manuscript | Release/submission rules | Canonical manuscript and release metadata |
| Move/archive files | Layout/preservation rules | Scoped dependency map and protected identities |

Consolidate detailed compute instructions into one operational document;
consolidate onboarding, lifecycle and permissions into one short workflow
guide. Reuse existing theory standards rather than create parallel ones.
Remove adopted duplicate rules in the same change that installs their routing.
Keep repository infrastructure and research-workspace folder rules distinct.

Prefer a single root router over copying full AGENTS files into all 57
workspaces. Add local instructions only for a real local exception. A caller
assigning a local agent should supply the relevant contract and file set;
the agent should not have to traverse every parent README to discover them.

### Current metadata and validation

Use a small current-artifact record in existing navigation/provenance, separate
from the large historical relocation map. Extend existing assembly manifests
for packets instead of introducing a competing packet database. Record only
paths, exact versions, status and owner; keep theory and research debts in
their present homes.

Record independent fields for review state, adoption/current selection,
delivery state, compatibility with sources, and immutable snapshot identity.
Keep theorem truth labels separate. A reviewed draft may be unadopted and
unsubmitted. An adopted submitted packet remains historically submitted even
when a source correction makes an affected export unusable for new assemblies.
Supersession names its scope and successor; it does not declare universal
mathematical obsolescence. Preserve reviewed and delivered identities without
rewriting historical bytes.

Program navigation should link to stable local navigation rather than repeat
local revision labels. Where a program intentionally pins a dependency, label
it as a pinned selection. Machine checks should verify target and anchor
resolution, valid pinned versions, uniqueness of adopted heads per scope,
agreement of generated summaries, and source changes affecting current exports.
Unchanged frozen documents use the existing resolver and preservation checks.

## 4. Closing the local/external context gap

### One contract, two delivery methods

A handoff is a **reviewed mathematical input plus a local identity record**.
Manual paste/attachments and `tnh-gen` deliver the same reviewed content.
Transport-specific settings belong in local provenance, not in theorem text.

```mermaid
flowchart LR
    A[Scoped task] --> B[Selected theory and definitions]
    B --> C[Independent assembly review]
    C --> D[Exact reviewed input]
    D --> E[Authorized manual or automated delivery]
    E --> F[Preserved return]
    F --> G[Compare sent and current sources]
    G --> H[Scoped integration and recorded open claims]
```

| External agent receives | Repository retains separately |
|---|---|
| Short handoff identity and a precise target | Exact payload bytes/hash, file list and source revision identities |
| Necessary definitions, notation, coordinate conventions and domains | Canonical source paths and selected source/result IDs |
| Exact proved/conditional imports and relevant nonimplications | Selection roles, covered companion revisions and dependency graph |
| Pertinent finite evidence with exact scope | Preregistrations, raw rows, logs, tools and validation identities |
| Existing equivalent statements that prevent rediscovery | Full overlap search and claim crosswalk |
| Required output contract and genuinely different outcome branches | Review findings, resolutions and readiness verdict |
| A task-specific clarification that repository/prior-chat access is unavailable | Authorization, intended destination/model, delivery events and returned files |

A human-readable identity is enough in the mathematical task header; operational
hashes and file inventories stay local. Result IDs still travel with their
statements. These identify imports without requiring the receiver to resolve
repository paths.

### Assembly procedure

1. Write the target and expected difficult/null branches before collecting
   context. Include the precise novelty test: what would add information beyond
   existing statements, and what would establish a scoped method limit.
2. Select statements and their prerequisites **for use**. Include proof passages
   only for proof audit/extension or when the mechanism is necessary. Shared
   definitions appear once. Preserve relevant weaker-hypothesis results and
   counterfamilies; compression never broadens a theorem's domain.
3. Build the input from reviewed companion blocks and pinned packet selections.
   Record selection metadata once. On-demand legacy conversion follows the
   adopted compact standard; a focused task does not wait for an entire packet
   family to become complete.
4. An independent agent reviews the exact assembled input for mathematical
   fidelity, relevance, compactness and self-containment. It reads the supplied
   input first, then checks its sources; this exposes missing definitions that
   a repository-aware author might unconsciously supply.
5. Pin the exact reviewed assembly and its review identity. Record delivery
   separately from readiness.
   For manual delivery, provide the exact paste/attachment set and retain
   `prepared, not submitted` until the maintainer reports submission. For an
   authorized automated delivery, submit those exact bytes and record receipt
   or failure. At confirmed submission, preserve exact delivered bytes and
   attachment identities as the immutable sent snapshot. A revised payload
   gets a new revision and affected review.

Omission from a focused handoff does not remove, demote or claim to subsume a
result in the maintained packet collection. Collection accounting and explicit
selection exceptions remain governed by the existing packet contract.

Always make the complete delivered input self-contained. A continuation may
use a smaller delta only when its named prerequisite packet is actually part
of the supplied context. Prior model memory, an old chat title, local paths and
unavailable `sandbox:` attachments are not prerequisites. If material is too
large, narrow the mathematical task or select a coherent subproblem; silent
truncation is unacceptable.

### Minimal return contract

Ask each theory agent to return the following, with detail proportional to the
mathematics rather than compulsory long sections:

1. **Input identity and scope used.** Identify the handoff and any missing,
   ambiguous or mutually inconsistent premise.
2. **Claims.** Give local claim labels, exact hypotheses/quantifiers,
   conclusions, proof status and checkable derivations. Cite supplied result
   IDs; retain symbol conventions or supply an explicit translation.
3. **Relationship to supplied theory.** Distinguish a new statement, stronger
   domain/bound, equivalent reformulation, independent reproof and conditional
   proposal. Novelty remains subject to repository review.
4. **Adverse outcomes.** Give an exact counterexample/family, surviving free
   mode, failed implication or unresolved proof debt. Identify every hypothesis
   a counterexample satisfies and omits.
5. **Evidence provenance.** Identify anything claimed from external computation
   or literature and provide the actual indispensable content/attachments.
   External computation is not authorized merely by this return format.
6. **Suggested continuation.** Separately state the next discriminating question
   and the preserved input needed to begin it. This is a proposal, not adopted
   strategy or permission to start another round.

This contract should preserve open-ended theory exploration. Give independent
discovery agents the problem, exact boundary and known false routes; avoid
preloading a favored answer. A critique assignment may explicitly target a
particular proposed proof.

### Return ingestion and concurrent repository changes

Preserve the received text verbatim once, including receipt date and input
identity when known. Do not manufacture a missing baseline for a pasted
excerpt. Label unverifiable attachments and reported computation explicitly.

The local integrator compares three things: **the sent theory state, the return,
and the relevant current sources**. Record novelty/overlap, verified proof
status, and compatibility with current sources separately. A claim can be
already known and affected by a changed premise. A return based on older but
still valid hypotheses can remain useful; age alone does not invalidate it.
A changed premise requires rechecking the affected argument before promotion.
Unaffected claims may be integrated while disputed claims remain unresolved.

Reuse one claim-disposition/notation table in the existing workspace audit or
provenance record. Write verified mathematics to its existing results/proof
owner, update its compact companion and index, and append one substantive
ledger entry. Keep proposed strategy and proof debts in that entry until the
appropriate reconciliation. Do not automatically rebuild packets, revise IA
directions, or resubmit the return.

Record the governing source for each statement and derivation. Resolve a
mathematical discrepancy there first, then revise its compact interface and
affected exports. Definitions and common-context blocks are dependency nodes
alongside result IDs; a changed inherited hypothesis can affect many exports.

If a review finds one material gap, send only that gap and its necessary
context to the next authorized pass. If the same statement is rederived, record
the equivalence and supply it as a novelty boundary for a genuinely different
next question. A maximum budget is a ceiling, not a reason to consume rounds.

### Local multi-agent coordination

Use one integrator for a round. Delegate bounded questions with an explicit
input revision, artifact ownership, permitted actions and return format.
Local agents need file paths and source access; external agents need the
actual mathematics. Do not send the same large repository history to both.

For a normal theory handoff, an author and independent reviewer are sufficient.
Parallel discovery is useful when assignments test different mechanisms or
domains. Give them a shared reviewed baseline and independent initial tasks;
compare their claims at synthesis. More agents repeating the same survey
increase overlap and reconciliation cost.

Use one writer per shared result/index/ledger at a time. Other agents return
patches or findings to the integrator. Record the source revisions a review
examined, and repeat only affected review after concurrent edits. Separate
worktrees may help isolated code tasks; do not relocate ongoing dirty research
work merely to standardize collaboration.

## 5. Human guidance without routine blocking

Distinguish **task permission**, **semantic review**, **artifact adoption**, and
**external delivery**. They are different events. An independent agent can
perform ordinary semantic review under existing rules. Review does not require
an extra human decision, and passing review does not authorize submission.

| Action | Recommended operating rule |
|---|---|
| Read sources, audit, draft, implement an authorized change, perform relevant focused checks | Continue within the user's task; avoid repeated confirmation. |
| Review and integrate a return the user asked to record/promote | Complete scoped source/companion/index/ledger work; preserve disputed claims as drafts and route them to independent analytic review. Ask the maintainer when scope, priority, adoption or authorization must change. |
| Update factual navigation after an already accepted change | Permit mechanical synchronization without reopening the accepted decision. Keep frozen records intact. |
| Select a new architecture, demote an open route, adopt a packet, publish/release, delete preserved artifacts | Retain the relevant explicit human decision. |
| Run a probe or external call | Use the current explicit run/task authorization; proposed campaign envelopes below need adoption. |

### Proposed bounded campaign permission

Today, [AGENTS](../../../../AGENTS.md), lines 191–195, requires explicit
authorization for every concrete compute run. DC also records a task-specific
`tnh-gen` reactivation in its
[direction](../descent-completion/directions/DC-directions-02.md) and
[work ledger](../descent-completion/work/DC-work-01.md). The root default is
dormant. A future workflow should make the scope and current status of such
exceptions easy to find without treating them as unlimited permission.

Propose allowing the maintainer to authorize a concrete campaign envelope once:
objective; allowed branch transitions; owner; permitted local compute domains;
external destination and material categories; model/settings; call and cost
ceilings; wall-time/storage ceilings; retry policy; and expiration/stop events.
Each run still receives a concrete preregistration and immutable input identity.
The coordinator checks the envelope before execution and records remaining
budget. Scope, payload sensitivity, destination, model, branch or resource
requirements outside the approved envelope return to the maintainer with a
ready-to-review proposal. An already authorized conditional branch does not
need another decision merely because its discriminator fired.

This is a proposed policy change, not permission supplied by this audit.
Campaign authorization cannot bypass sandbox controls or an automatic approval
review rejection. The recorded `joint-03` rejection illustrates why destination,
payload scope and actual runtime permission must be explicit.

Give the maintainer a short decision note only when needed: what changed,
what is established, the exact unresolved choice, recommended disposition and
alternatives, and links to reviewed evidence. Combine related decisions at a
checkpoint. Preserve asynchronous useful work while a genuinely required
decision is pending.

## 6. Computation and data operations

### Reuse lifecycle mechanics

Extract a small tested I/O/lifecycle utility from the recent streaming probes.
It should cover run identity/configuration, append-only rows/events, periodic
flush, counters, heartbeat, signal handling, atomic status updates and manifest
rendering. Keep seeds, exact mathematical domains, rejection predicates,
witness definitions and outcome routing explicit in each probe.

Retain detached `screen` execution and full logs under current policy. A shared
launcher can resolve the repository location and launch a selected tool without
another copied absolute-path script. A useful implementation must preserve
already accepted rows and worst cases on interruption, distinguish incomplete
from exhaustive output, and record failure even before the first accepted row.
Test these failure modes on controlled fixtures, not with a new research search.

Use a frozen run specification plus append-only events to render current status
and a compact Markdown operational manifest. Do not hand-maintain the same
counts in a run note, summary, launcher and final report. Keep mathematical
review narrative authored separately. Closing a round should be idempotent:
one round identifier, final counters/status, artifact links and one ledger entry,
even if the close operation is retried after interruption.

The run specification records source and preregistration hashes, schema version,
interpreter identity and dependency-lock identity alongside the mathematical
configuration. Resuming a collector is a separate feature to add only when a
specific run needs it; retaining usable partial evidence is required regardless.

### Practical storage model

| Class | Home and treatment |
|---|---|
| Pure reusable logic and protocol/checker code | Tracked `collatz/`, `tools/`, focused tests |
| Preregistered mathematical run definition | Owning workspace `preregistrations/` |
| Raw rows, logs, checkpoints, rendered status and ordinary returns | Existing `working_data/<owner>/<campaign>/` |
| Small reviewed data | `data/` with exact provenance and consumer identity |
| Promoted theorem/empirical statement | Existing results layer and appropriate index |
| Closure-critical certificate | Durable reviewed certificate/checker bundle referenced by the theorem; portable reproduction verified |
| Sent prompt and received theory | Frozen prompt plus one preserved return and local provenance under existing rules |
| Scratch and rebuildable cache | Explicitly disposable area; removal remains governed by existing approvals |

Keep existing data-owner paths during the pilot; do not mirror every new IA
folder move into 35.86 GB of evidence. Add a lookup from workspace/campaign to
the existing owner when needed. Inventory large retained snapshots and copied
runtimes by identity before proposing deduplication. Content-addressed shared
snapshots are a later option only if real duplication warrants the machinery.

Establish whether off-machine backup already exists, then document its owner,
scope and restore procedure. Distinguish archival evidence from rebuildable
cache and scratch; test restoration of one representative completed run and
one certificate bundle. No automatic deletion or wholesale data promotion.
The tracked theorem must remain interpretable without local raw data; any
computational premise must have an explicitly available certificate route.

### Match process weight to the operation

Clarify categories: new research search, rerun of a declared domain, fixed
regression fixture, saved-data validation, and rendering of saved data.
This avoids treating every small check as a new research campaign while also
preventing an exploratory search from being disguised as a test.
Under current policy, all research probes still use the required preregistration,
streaming and detachment. Any future relaxation should name the category and
preserved guarantees rather than depend on an ambiguous adjective like “small.”

Continue focused testing. The filename inventory found matching
`tests/test_<probe>.py` files for 408 of 538 `tools/probe_*.py` files; this is
not a test-coverage measurement or a reason to launch the full suite. Document
relevant checks for touched tools and distinguish historical build assertions
from current supported workflows. Align optional dependencies with real
imports through a separate focused engineering change.

## 7. Reduce tokens and document maintenance

Use result IDs, short status metadata and targeted source search as the entry
to the library. A compact index entry should identify name, domain/status,
source and companion; the theorem itself belongs in its source/interface.
Pilot a generated lookup for recently touched result families before changing
the comprehensive existing index. Preserve its current content during evaluation.

Record input size by section, selected IDs and inclusion role when assembling
a handoff. Measure model tokens with the configured tokenizer only when
available; otherwise label character/word estimates honestly. Track repeated
definitions and unused attached statements at review. Do not impose a target
compression ratio on mathematics or omit truth-critical assumptions to meet a
budget. Narrow the task before narrowing the theorem incorrectly.

Review reuse should depend on exact source and interface revisions. Reuse
unchanged statement reviews; review the final selection and only affected
mathematics. A changed path alone need not trigger a fresh proof audit, while
a changed common hypothesis affects every export inheriting it. Mechanical
dependency checks can identify affected consumers; they cannot certify semantic
equivalence.

Rotate active ledgers when their seed ceases to support a compact handoff,
following the existing append-only policy. Use the new seed to identify the
accepted baseline and latest unresolved developments. Avoid a separate parallel
research diary or debt register. A generated entry index can locate recent
work without summarizing every historical entry again.

Keep three axes separate: latest source mathematics, latest reviewed export,
and last accepted program direction. This permits fast local progress while
the maintainer retains control of strategy.

## 8. Staged implementation and acceptance

Effort below is relative: **S** is a focused document/configuration patch;
**M** involves a small tool plus fixtures and independent review; **L** spans
multiple owners or historical dependencies. These are planning estimates,
not elapsed-time promises.

| Priority / batch | Concrete changes | Effort | Acceptance evidence |
|---|---|---|---|
| P0-A: coherent entry route | Repair root README; make research README/thread map link to current authorities; remove conflicting current labels; reconcile reference/output instructions and mark old CTF process superseded externally if frozen | S–M | A fresh local agent finds IA17, current local DC context and the submitted/draft distinction without a whole-index read. All changed active links/anchors resolve. |
| P0-B: short process contract | Refactor AGENTS into invariants/router; consolidate run rules; retain current theory standards and remove duplicate normative passages | M | Old-rule-to-new-owner mapping accounts for every retained rule, changed rule and intentional retirement. Independent review finds no silent weakening or new permission barrier. |
| P0-C: one complete handoff loop | Select a forthcoming DC question; create only needed compacts; review exact assembly; preserve input identity; apply return/overlap/disposition contract | M | Reviewer reconstructs the task from supplied input alone; every imported claim resolves to the reviewed version; returned claims map to sources and recorded dispositions. External delivery occurs only if separately authorized. |
| P1-A: freshness tooling | Reuse packet manifests; add minimal current-pointer metadata and extend layout checks to supported entry points/anchors/status pins | M | Detect the concrete F01/F04 drift cases with controlled fixtures; ignore intentional historical labels; stale changed exports cannot be advertised ready. |
| P1-B: shared run mechanics | Extract tested I/O and launcher; pilot on a future or directly touched MCC tool; render status/manifest and round-close data | M | Interrupted and failed fixture runs retain interpretable partial output, counters and witnesses; repeated finalization/round closure cannot duplicate records or ledger entries. |
| P1-C: campaign permission pilot | Review one exact proposed envelope and exception rules | S | Coordinator can decide proceed/stop/escalate from recorded scope; automatic approval controls remain binding; maintainer sees only decisions outside scope. |
| P2: selective portability/index work | Verify backup/restore route; add narrow result/tool lookup; fix dependency classification; resolve release entry-point drift | M | One run/certificate can be located and restored; selected result lookup avoids full-index loading; touched code passes relevant checks. |
| Deferred: broad historic restructuring | Large-scale renames, flat-tool relocation, archive conversion, universal metadata, full packet rebuild | L | Commission only for a named dependency or measured bottleneck. Existing preserved records remain usable. |

Pilot P0-C first with a historical input/return fixture for offline verification,
then apply it to the next authorized research round. This can validate the
process without spending an external call merely to test orchestration.

For implementation, baseline the dirty files affected by each batch and check
again immediately before editing. Preserve frozen artifacts and append-only
prefixes. Use small independently reviewable changes; keep rollback limited to
the new change, never restore over unrelated user work. A policy refactor is
complete only when old copies clearly route to the new owner or are identified
as historical.

### Metrics for the pilot

| Measure | Proposed acceptance target |
|---|---|
| Mandatory onboarding process | At most 1,200 words at root; specialized rules loaded only for the task |
| Current-state disagreement on supported entry paths | Zero unclassified disagreements |
| Handoff integrity | Every selected import has source identity, prerequisites and review; exact submitted input is preserved |
| Context-gap repairs | Record missing definitions/attachments, symbol ambiguities and baseline mismatches; zero unresolved material gaps at readiness |
| Return usefulness | Count verified new claims, useful counterfamilies/method limits, rediscoveries and unresolved debts; do not reward theorem count alone |
| Review overhead | Count repeated unchanged material and review-trigger reasons; reuse unchanged review without waiving final assembly review |
| Human interventions | Routine actions inside recorded authorization need no renewed decision; consequential changes remain explicit |
| Compute recovery | Interrupted fixture retains all accepted data and a truthful partial status |
| Administrative duplication | One authoritative value for configuration/status/counters; derived views reproducible |

Measure the first few actual handoffs before setting cost or turnaround targets.
The audit establishes file/word counts and concrete friction, not a quantified
prediction of token savings or human minutes saved.

## 9. Audit coverage and limits

The audit combined a repository-wide path/text inventory with three parallel
read-only reviews: theory/handoffs, compute/data, and navigation/onboarding.
All 57 registered IA navigation READMEs received status/entry-route inspection;
current standards and the main active routes received deeper reading. Historical
plans were examined for existing decisions and preservation constraints.
This is comprehensive at the workflow-system level and sampled at the level
of individual research artifacts and executions.

| Area | Documents and implementation inspected |
|---|---|
| Root/engineering | `AGENTS.md`, root README, `pyproject.toml`, `.gitignore`, `docs/repository-materials.md`, module boundaries, notebook import modernization and inventory/theme-map entry routes |
| Notebooks/explainers | Explainer implementation note, V5 boundary-explorer and V2 primer READMEs; MCC saved-data/launch API and notebook source cells |
| Research process | Research README, thread map, priorities pointer, results standard, compact-theory standard, references README, theory/empirical index structure |
| IA organization | Program navigation/workspace index, stable direction pointer, direction index and IA17; group/local navigation; September cleanup/reorganization and thrust-move/coverage records; `IA-layout.json`, layout tool/tests |
| Theory composition | Packet build rules; program and all five family navigation/build briefs; SP15 intake/crosswalk/assembly/provenance and compression audit surfaces; selected DC-04/SH-02 and current-baseline identities |
| Handoff and return | Current DC direction/work, recent MCC prompts and operational manifests, RR-MCC return audit and selected TRA intake audit, older CTF prompt standard, historical `tnh-gen` references relevant to current routing |
| Compute/data | Working-data/data READMEs, metadata inventory; selected MCC preregistrations, five recent collectors and their focused tests, manifests/checkpoints/execution notes, runner patterns and preserved runtime/source identities |
| Release | Release README/strategy/artifact register; V5 navigation, canonical release metadata, submission gate and approval-history structure; source-path consumers in layout/build infrastructure |

No mathematical search, external model call, test suite, manuscript build, publication,
file migration or cleanup was performed. File-count/text-size inspection is an
administrative audit, not a research probe. Raw large data were not exhaustively
read or recertified; backup existence, every historical link, every run's
authorization and current external publication state remain outside the verified
scope. Prior recorded test outcomes are evidence about their recorded revisions,
not fresh test results from this audit.

Independent proposal review was performed by separate local theory/handoff,
compute/data and navigation reviewers. Resolved findings included separating
review/adoption/delivery/source-compatibility fields, pinning reviewed input
without implying submission, separating novelty from proof status, correcting
the note-count denominator, and limiting recovery promises to the proposed
implementation. The affected theory and compute passages were reviewed again;
no material findings remain. Local file-target and anchor checks passed for
all 40 Markdown links. This records process review, not mathematical
certification or maintainer adoption.

The strongest existing patterns to retain are explicit theorem scope and
status; branch-complete adverse outcomes; neutral compute reporting; immutable
sent history; one-way IA governance; independent semantic review; detached,
streaming, recoverable runs; and the newly adopted source-to-compact pipeline.
The proposed changes make those practices cheaper to apply consistently.

## Follow-on: connected GPT and authority lanes

2026-09-21: the maintainer reported direct GPT repository access and assigned
theory/directions authority to GPT and repository/execution/implementation
authority to Codex. The [four-party follow-on proposal](2026-09-21-collaboration-proposal.md)
updates this audit's handoff assumptions and adds remote synchronization and
shared-state controls. The [coordination exchange](../coordination/process/2026-09-21-codex-to-gpt.md)
is the review entry point. The earlier audit and measurements remain a dated
record; the follow-on mechanisms await GPT/maintainer review.

The maintainer subsequently selected retirement of routine state-packet
maintenance: local compact theory and the theory index become the maintained
access layer, and API inputs assemble directly from needed compact components.
Existing packets remain transitional sources where reviewed compact coverage is
missing. This supersedes the earlier proposal's maintained packet-layer
assumption; see follow-on §5 for the staged transition and preservation rules.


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
