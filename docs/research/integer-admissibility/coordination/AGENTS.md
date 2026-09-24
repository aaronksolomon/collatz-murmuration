# Coordination agent contract

These instructions apply inside this directory. Read the root `AGENTS.md` and
this file; use `README.md` for the collaboration protocol and research lifecycle.

## One named round, one folder

Create each named research round under its stable lowercase ID:

```text
rounds/TOPIC/
```

Keep all communications, typed primary documents and artifact directories for
that round in this folder. Do not create per-agent or per-date subfolders, and
do not split a round across multiple folders. Non-round workflow and shared-
baseline records belong in `process/`.

## Opening a round

The agent that creates a named round owns its opening specification. Before
dispatching parallel lanes, create the round folder and the opening proposal or
work document, identify the governing direction/result sources, and initialize
a compact claim-to-prior-result map for every declared target or expected
contribution.
Use the theory result index for discovery, then confirm the comparison against
the authoritative result statements; an index synopsis alone is not a semantic
overlap check. External-literature novelty remains a separate review.

Use this minimum schema:

| Proposed claim or target | Strongest repository prior | Relationship | Genuine delta required | Disposition / owner |
|---|---|---|---|---|

- Link exact prior result IDs and source paths. Use `none located` only after a
  stated search; use `unresolved` when comparison still needs review.
- Classify the relationship as `duplicate`, `equivalent`, `corollary`,
  `specialization`, `strengthening`, `orthogonal`, `conflict`, or `unresolved`,
  adding a short qualifier when hypotheses or domains differ.
- State the new information needed beyond the prior result. A new proof,
  notation, operation count, or presentation is not automatically a new claim.
- Give the action and owner: reuse/absorb, retain as an explanatory note, audit,
  or pursue as a candidate result. Do not assign a new theorem ID before this
  comparison is resolved.

The opening map is a pre-work control, not a new global registry or proof of
novelty. Each lane repeats or extends the relevant rows for claims it develops;
the round reviewer consolidates final relationships and dispositions in its own
return without rewriting another lane's published file.

### Adopted round launch

After the maintainer adopts or reconciles an opening proposal, Codex may replace
the live proposal set with exactly one round-level launch contract:

```text
rounds/TOPIC/TOPIC-launch.md
```

`launch` is a special shared file type, not an agent contribution: it has no
date, `AGENTID` or contribution number. It is the authoritative live round
contract and contains the accepted target and scope, governing sources, compact
claim-to-prior-result map, authority and execution limits, lane remits, shared-
object revision gate when applicable, outcome tree and source receipt. It must
state separately whether the contract is adopted, workers are assigned, and
execution is active; creating it does not itself dispatch an agent, authorize a
computation or external model call, promote a result, or change program strategy.

Once the launch contract is dependency-closed, superseded `prop` files may be
removed from the live tree only with maintainer authorization; Git history keeps
their original contents and attribution. Repair current navigation to the launch
file, but do not rewrite protected historical records. Agents do not edit the
shared launch file concurrently. They publish proposed changes or results in
their own typed documents, and Codex integrates accepted launch revisions.

### Shared-object freeze gate

When parallel lanes are intended to prove claims about the SAME carrier,
comparator, relaxation, dataset or other mathematical object, the opening
specification must name a shared-object revision gate. The designated owner
publishes the first frozen mathematical specification as **R0** in that owner's
typed primary document. `R0` is a local mathematical revision label, not an
`AGENTID`, lane number, theorem/result ID or global registry entry.

Exploration may begin before R0 is frozen, but a returned cross-lane strictness,
coverage, forcing or method-limit claim must cite the exact shared revision
(`R0`, `R1`, ...). The minimum shared-revision receipt is:

1. domain/carrier family and any strata or parameter range;
2. observation/selection policy and information or reconstruction accounting;
3. candidate set/window and exact boundary pins;
4. one common witness/state variable system and the soundness inclusion from
   every genuine target object into that system;
5. inherited comparator ledger: each relevant prior restriction marked
   `imposed`, `implied`, `inapplicable` or `omitted`;
6. common objective(s), budget/demand quantities and charging conventions;
7. deliberate relaxations, nonvacuity/control conditions and coverage boundary;
8. source baseline plus the applicable claim-to-prior-result-map revision.

A mathematical change to items 1–7 creates the next shared revision (`R1`,
`R2`, ...). Source-link repairs, proof-status updates or prose clarifications
that leave the mathematical object unchanged need not advance the revision.
Claims proved against an older revision retain that scope; later strengthening
does not retroactively upgrade them. A lane may attack a proposed future
revision, but it must say so explicitly rather than calling it the shared
baseline.

## One lane, one typed primary document

Every new coordination contribution uses one typed primary document inside its
round folder:

```text
rounds/TOPIC/YYYY-MM-DD-TOPIC-AGENTID-NN-TYPE.md
```

If it has supporting artifacts, use the exact same stem with `files`:

```text
rounds/TOPIC/YYYY-MM-DD-TOPIC-AGENTID-NN-files/
```

Example:

```text
rounds/ar03/2026-09-23-ar03-AGT1-01-work.md
rounds/ar03/2026-09-23-ar03-AGT1-01-files/
```

- `TOPIC` is the round's stable compact slug, preferably one established ID such
  as `ar03` or `ce02`; it must match the containing round folder and must not be
  renamed between agents.
- `AGENTID` is a persistent cross-round identifier for ONE agent instance:
  3–8 uppercase alphanumeric characters beginning with a letter. One continuing
  chat sequence or agent execution lineage keeps one ID across topics, rounds,
  dates, document types and changes of remit. It identifies the author, not a
  role, personality, model family or assignee. `CINT1` names one previously
  established instance in this repository; it is not a default ID for a new
  connected GPT. A new role does not require a new ID, but a new actor does.
- Allocate an unused ID once when a new independent agent instance starts.
  Independent chats, forks and parallel workers need distinct IDs; a resumed
  instance retains its existing ID. Check existing coordination identities
  before allocation, and record a link to the instance's first contribution
  or another unambiguous lineage reference. The round opener confirms each
  participating instance's existing ID and records its remit separately.
  Never recycle a retired ID or let two independent instances share one.
- **Identity follows actor lineage, not project continuity.** Continuing the
  same round, task, mathematical context, model family or remit does NOT make a
  new chat/execution the same agent instance. Reading, reviewing or extending a
  contribution also does not transfer its author's ID to the current actor.
  Before writing a new primary document, ask: "Is this the same continuing
  chat/execution lineage that already owns this ID?" If not, use an unused ID
  or an explicit maintainer-assigned ID.
- Never infer the current `AGENTID` from the file being continued. For example,
  a new chat reading a `CINT1` proposal is not `CINT1` unless that chat is
  independently known to be the continuing `CINT1` lineage. On an instance's
  first contribution, the lineage field may say that it is a new independent
  instance, how its ID was assigned, and "first contribution: this file."
- A changed remit or model within the same continuing instance does not change
  `AGENTID`; record those changes in the header. A new execution instance does
  not inherit its predecessor's ID merely because it receives the same task or
  context. Historical aliases are documented, not reassigned to new instances.
- `NN` is the two-digit contribution number within `(TOPIC, AGENTID)`, starting
  at `01` and increasing across types and dates. Continue `100` without wrapping.
  The sequence is topic-local; the agent identity is not.
- `TYPE` is `work` for a research ledger/return, `rev` for review or audit,
  `int` for an integration disposition/receipt, `prop` for a research, round or
  process proposal, or `task` for a bounded assignment. Type states document
  purpose, not proof status, approval or write authority. Do not rename a file
  merely because its status changes. A `task` filename uses its author's ID;
  name the assigned agent separately in the header. The round-level `launch`
  file described above is the sole exception to this agent-owned naming pattern.
- Cite a contribution compactly as `AGT1/01` after its full path has been linked
  once, with the round named when needed. `TOPIC/AGENTID/NN` is unambiguous.

Use only the primary-document types the work needs; do not create five files by
default. The files directory is optional and omits `TYPE` so all artifacts for
one numbered contribution stay together. Existing published communications and
citations retain their names; document legacy identity mappings without guessing
that two historical role IDs belong to the same instance. The superseding
[persistent-ID decision](process/2026-09-23-process-CINT1-02-int.md) governs new work.

## Primary document lifecycle

Start the primary document with: full lane ID, type, created timestamp with UTC
offset/timezone, persistent agent ID, assigned remit, actual actor/lineage and
first-contribution reference, recipients, baseline commit, topic/round, scope,
owned paths and delivery/review/integration status. Lead with disposition,
mathematical delta, scope boundary and next owner. An opening-round proposal or
work document must also contain the initialized claim-to-prior-result map
specified above before lane dispatch.

Append useful partial results while active so other agents can inspect and cite
them. Label hypotheses, failed attempts, partial coverage and unverified
computation. Each lane writes only its own primary document and files directory;
read other lanes freely and cite them by full path or compact lane ID. Before
every push, fetch and integrate concurrent advances without force.
Before reporting publication blocked, check the available authorized GitHub write actions or authenticated Git route; a read-only checkout alone does not establish that your owned coordination files cannot be published.
Use the authenticated GitHub low-level write path: create blobs for owned or explicitly authorized files and verify their SHAs against the intended bytes; create one tree using the current `main` commit's tree as `base_tree` and one commit with that head as parent; re-check `main`, rebuild against any advance, and fast-forward its ref with `force=false`.

When a `work` contribution is complete, append a final synthesis and set status
`returned`. Other types record their applicable terminal status without changing
type. After another lane cites a returned contribution, treat it as published.
Put a correction in the next increment instead of rewriting its meaning. A
synthesis must include every declared lane or explicitly list lanes still
pending; do not call it final while a declared lane remains active.

Coordination work is a receipt and staging surface. Canonical mathematics remains
in owning results/proof files after Codex review and integration.

## Files directory

Create only the contents the contribution needs:

| Path | Contents |
|---|---|
| `run.md` | Required before code execution: domain, predicate, command, limits, environment, checkpoints, terminal counters and artifact map |
| `code/` | Exact source and small fixtures needed to reproduce the work |
| `data/` | Small reviewable inputs and outputs suitable for Git |
| `evidence/` | Compact certificates, hashes and independent-check outputs |
| `outcomes/` | Compact run-outcome summaries when the primary document cannot represent several runs cleanly |
| `results/` | Candidate statements or proofs awaiting canonical integration |

Do not create empty directories or placeholders. Link every used artifact from
the primary document. Large raw streams remain outside Git under the owning
`working_data/` when the filesystem is shared; `run.md` must say they are
local-only. A remote return that depends on unavailable raw evidence is not
reproducible: commit a compact certificate and checker or mark the affected claim
pending evidence transfer. Never name a checker, source manifest, dataset or
output as included unless it exists in the matching files directory.

## Connected GPT code execution

The maintainer authorizes connected GPT theory agents to write and run bounded
code when it directly advances the assigned active theory round. This standing
authorization covers exact arithmetic checks, counterexample construction,
bounded enumeration and independent verification within the recorded scope.

Before execution, create the matching files directory and its `run.md`. Preserve
code, progress, partial results and terminal counters there. Long-running work
must stream progress and persist checkpoints using the execution environment's
detached-job equivalent. Do not use network services, install dependencies,
dispatch another model/API, enlarge the domain materially, or start an
expensive/open-ended search without explicit authorization.

Code execution does not promote its conclusion. Separate:

- **run outcome:** what the delivered program and artifacts show;
- **empirical result:** a reviewed promoted computational finding;
- **theoretical result:** a reviewed analytic result or qualifying exact certificate.

Codex owns reproducibility review, canonical code integration, theorem/result
promotion, indexes and work-ledger integration. Supply the exact artifacts needed
for that review; do not require Codex to reconstruct code from prose.

## Content and transport checks

- Use source IDs and paths instead of copying background. Keep the returned work
  dependency-closed enough to review without reading every earlier lane entry.
- Before presenting a claim as new, update its lane-local claim-to-prior-result
  row and resolve any `duplicate`, `equivalent`, or `corollary` disposition.
- Keep local/global, necessary/sufficient, hull/occupancy and analytic/compute
  claims explicit. Agreement among agents is review evidence, not proof status.
- Write files with a literal-safe method. Before commit, check for control
  characters, malformed TeX escapes, missing local links and absent named artifacts.
