# Coordination agent contract

These instructions apply inside this directory. Read the root `AGENTS.md` and
this file; use `README.md` for the collaboration protocol and research lifecycle.

## One named round, one folder

Create each named research round under its stable lowercase ID:

```text
rounds/TOPIC/
```

Keep all communications, work files and artifact directories for that round in
this folder. Do not create per-agent or per-date subfolders, and do not split a
round across multiple folders. Non-round workflow and shared-baseline records
belong in `process/`.

## Opening a round

The agent that creates a named round owns its opening specification. Before
dispatching parallel lanes, create the round folder and the opening work file,
identify the governing direction/result sources, and initialize a compact
claim-to-prior-result map for every declared target or expected contribution.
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

## One lane, two parallel paths

Every new coordination contribution uses a work file inside its round folder:

```text
rounds/TOPIC/YYYY-MM-DD-TOPIC-CODE-NN-work.md
```

If it has supporting artifacts, use the exact same stem with `files`:

```text
rounds/TOPIC/YYYY-MM-DD-TOPIC-CODE-NN-files/
```

Example:

```text
rounds/ar03/2026-09-22-ar03-FOX1-01-work.md
rounds/ar03/2026-09-22-ar03-FOX1-01-files/
```

- `TOPIC` is the round's stable compact slug, preferably one established ID such
  as `ar03` or `ce02`; it must match the containing round folder and must not be
  renamed between agents.
- `CODE` is a self-selected or maintainer presented agent identifier: round-stable 3–5 character uppercase alphanumeric codename beginning with a letter, such as `FOX1`, `JJ2`, or `CDX1`. Check active files before claiming it. Record it in the round contract when one exists.
- `NN` is that codename's two-digit contribution number within the topic, starting
  at `01` and increasing across dates. Continue `100` without wrapping.
- Cite a lane compactly as `FOX1/01` after its full path has been linked once.
  Thus `JJ2/01 refutes FOX1/01 §3` is unambiguous inside the named topic.

The work file is always present. The files directory is optional. This is one
scheme, not a choice between message and bundle types. Existing communications
retain their published names.

## Work file lifecycle

Start the work file with: full lane ID, created timestamp with UTC offset/timezone,
owner/codename, recipients, baseline commit, topic/round, scope, owned paths and
status `active`. Lead with disposition, mathematical delta, scope boundary and
next owner. An opening-round work file must also contain the initialized
claim-to-prior-result map specified above before lane dispatch.

Append useful partial results while active so other agents can inspect and cite
them. Label hypotheses, failed attempts, partial coverage and unverified
computation. Each lane writes only its own work file and files directory; read
other lanes freely and cite them by full path or compact lane ID. Before every
push, fetch and integrate concurrent advances without force.

When complete, append a final synthesis and set status `returned`. After another
lane cites the returned work, treat it as published. Put a correction in the next
increment instead of rewriting its meaning. A synthesis must include every
declared lane or explicitly list lanes still pending; do not call it final while a
declared lane remains active.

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
| `outcomes/` | Compact run-outcome summaries when the work file cannot represent several runs cleanly |
| `results/` | Candidate statements or proofs awaiting canonical integration |

Do not create empty directories or placeholders. Link every used artifact from
the work file. Large raw streams remain outside Git under the owning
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
