# Coordination agent contract

These instructions apply inside this directory. Read the root `AGENTS.md` and
this file; use `README.md` for the collaboration protocol and research lifecycle.

## Choose the lightest return form

- A decision, correction or short analytic return with no supporting artifacts
  may be one communication file using the README naming convention.
- Work that runs code, creates data/evidence, develops several candidate results,
  or has parallel partial returns uses one agent-owned directory under `returns/`.
- Coordination material is a receipt and staging surface. Canonical mathematics
  remains in owning results/proof files after Codex review and integration.

## Return bundle

Name a bundle `returns/YYYY-MM-DD-NN-LANE-topic/`. `NN` is the next visible daily
sequence when the bundle is created. `LANE` is a short stable owner label such as
`gpt`, `sol`, `head`, `tail`, or `codex`. The full directory name is the return ID.
If concurrent agents choose the same `NN`, the lane keeps IDs distinct; cite the
full ID and do not rename a published bundle merely to repair ordering.

Create only the components the work needs:

| Path | Contents |
|---|---|
| `return.md` | Required compact disposition, delta, scope, sources, evidence map, and next owner |
| `work.md` | Optional append-only partial findings visible during active parallel work |
| `run.md` | Required before code execution: domain, predicate, command, limits, environment, checkpoints, terminal counters, and artifact map |
| `code/` | Exact source and small fixtures needed to reproduce the work |
| `data/` | Small reviewable inputs and outputs suitable for Git |
| `evidence/` | Compact certificates, hashes, and independent-check outputs |
| `outcomes/` | Compact run-outcome summaries when one `return.md` cannot represent several runs cleanly |
| `results/` | Candidate statements or proofs awaiting canonical integration |

Do not create empty directories or placeholders. Large raw streams remain outside
Git under the owning `working_data/` when the filesystem is shared; `run.md` must
say they are local-only. A remote return that depends on unavailable raw evidence
is not reproducible: commit a compact certificate and checker or mark the affected
claim pending evidence transfer. Never name a checker, source manifest, dataset or
output as included unless it exists in the bundle.

## Partial and parallel work

- At bundle creation, record owner, baseline commit, round/target, exact assigned
  scope, status `active`, and owned paths in `return.md`.
- Commit useful partial results to `work.md`, `results/`, `code/`, `data/`, or
  `evidence/` as they become stable enough for another agent to inspect. Label
  hypotheses, failed attempts, partial coverage and unverified computation.
- Each lane writes only its own bundle. Read other active bundles freely and link
  imported claims by full return ID and commit. Do not edit another lane's files.
- Before each push, fetch and integrate concurrent advances without force. A
  duplicate sequence number is acceptable only when the lane-qualified IDs differ.
- On completion, make `return.md` the compact final synthesis and set status
  `returned`. After another agent has cited it, treat it as published; append a
  correction file or new bundle instead of rewriting its meaning.

## Connected GPT code execution

The maintainer authorizes connected GPT theory agents to write and run bounded
code when it directly advances the assigned active theory round. This standing
authorization covers exact arithmetic checks, counterexample construction,
bounded enumeration and independent verification within the recorded scope.

Before execution, create `run.md` with the exact domain, success/failure predicate,
resource limit, command and expected artifacts. Preserve code, progress, partial
results and terminal counters. Long-running work must stream progress and persist
checkpoints using the execution environment's detached-job equivalent. Do not use
network services, install dependencies, dispatch another model/API, enlarge the
domain materially, or start an expensive/open-ended search without explicit
authorization.

Code execution does not promote its conclusion. Separate:

- **run outcome:** what the delivered program and artifacts show;
- **empirical result:** a reviewed promoted computational finding;
- **theoretical result:** a reviewed analytic result or qualifying exact certificate.

Codex owns reproducibility review, canonical code integration, theorem/result
promotion, indexes and work-ledger integration. Supply the exact artifacts needed
for that review; do not require Codex to reconstruct code from prose.

## Content and transport checks

- Lead with disposition, mathematical delta, scope boundary and next owner.
- Use source IDs and paths instead of copying background. Keep the final return
  dependency-closed enough to review without reading every partial update.
- Keep local/global, necessary/sufficient, hull/occupancy, and analytic/compute
  claims explicit. Agreement among agents is review evidence, not proof status.
- Write files with a literal-safe method. Before commit, check for control
  characters, malformed TeX escapes, missing local links and absent named artifacts.
- A final synthesis must include late returns or explicitly list them as pending;
  do not call a review combined/final while a declared lane remains active.
