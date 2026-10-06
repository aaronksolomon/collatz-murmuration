# Computation and run contract

Status: adopted process, 2026-09-21. Read before implementing or running a
research probe or other long-running job. [Root contract](../../AGENTS.md).
Paths in code spans are repository-relative.

## Authorization and operation class

Every concrete research run requires either explicit user authorization with an
owning-workspace preregistration or the standing connected-GPT authorization in
the IA [coordination agent contract](../research/integer-admissibility/coordination/AGENTS.md).
An existing authorization may cover precisely listed runs or conditional branches
with stated limits; do not ask again within that scope. A broad theory target,
compute direction or agent proposal is not otherwise a run authorization.

For connected GPT work, the `run.md` inside the lane's matching `*-files/`
directory is the preregistration and manifest for bounded computation inside the
assigned active theory round. Commit the exact code and compact evidence needed
for review. Long, expensive, scope-expanding or externally connected work still
needs explicit authorization. Codex-run probes and long jobs continue to use the
owning workspace and the launch/preservation rules below.

Distinguish a new search, rerun on a declared domain, fixed regression fixture,
saved-data validation and rendering. Focused tests and saved-data checks within
the user's task may proceed; do not disguise a new search as a test. Rendering
must not call a helper that silently launches a missing-data study. Explicit
model/run authorization and sandbox controls remain separate requirements.

## Run setup and preservation

- Every Codex/local probe must stream data and progress and launch detached from
  the start using `screen`; an attached-only or silently running probe is
  unacceptable. A connected GPT environment may use its platform's equivalent,
  but must still stream progress and persist checkpoints and partial evidence.
- Launch with `screen -dmS NAME /bin/zsh SCRIPT`. Redirect stdout and stderr to
  logs under the owning `working_data/` directory. Record session name, command,
  output/log paths and status-check command in the run's operational manifest;
  the relevant research note links to it rather than copying runtime fields.
- A preregistration specifies the exact mathematical domain, falsification
  predicate, controls, seeds, phases, witness schema, resource ceilings and
  favored/adverse/null routing. The manifest records the command/configuration,
  source revision and relevant dirty delta, interpreter/dependency identity,
  actual status, counters and artifact paths. Preserve exact inputs needed for
  reproduction; avoid repeated inventories unrelated to the run.
- Default durable output is CSV under `working_data/<owner>/`; append-only CSV
  or JSONL checkpoints are acceptable during collection. Additional sorted final
  CSVs do not replace streaming evidence.
- Flush stdout/stderr at least every few seconds with counts/progress; emit a
  heartbeat when there is no substantive output. Choose chunks accordingly.
- Before the next chunk, persist accepted rows, failure witnesses, best/worst
  cases, seed/arguments and attempt/progress counters. Do not keep the only
  usable data in memory until normal exit.
- Ctrl-C, timeout, process failure or `screen -X quit` must leave interpretable
  partial output and logs. Mark partial/failed versus completed/exhaustive
  truthfully, including failures before the first accepted row. Resume support
  is optional; preserving partial evidence is required.
- Non-probe long-running jobs use the same streaming/detachment/logging rules.

## One operational record per run series

Every probe outcome has a compact Markdown operational manifest in the owning
`working_data/` notes folder, cross-linking raw data, checkpoints and logs and
stating exact domain, status and terminal counters. For a multi-run series,
reuse one summary manifest; do not produce a tracked report for each run.
Where status is derived from events/configuration, render it rather than manually
maintaining competing counts. Preserve historical events and source snapshots.

After a completed compute round, update that manifest and append one factual
work-ledger entry with the condensed mathematical outcome, scope and manifest
link. Do not append one ledger entry per run or duplicate an entry when closing
an already recorded round. Keep strategy and proof-route recommendations out
of the factual compute entry.

When an additional intermediate return is useful, put it in
`working_data/<owner>/compute-returns/`: compact mathematical compute statement,
exact statistics, at most two or three material cases, and scope boundary.
Commands, hashes and logs remain in the manifest/provenance. A separate tracked
handoff report requires an explicit request; `prompts/` is for requested external
handoffs, not preregistrations, implementation notes or automatic compute returns.

Save probe PNGs in `working_data/`. Promote only reviewed datasets/summaries to
`data/`; promote findings under the
[results standard](../research/results-file-standard.md), including its strict
empirical/theorem thresholds. Exactness or large sample size is not promotion.
Existing tracked returns are preserved migration candidates, not permission to
delete evidence. Never remove generated-looking files without user approval.

## Availability and cost

Git does not carry ignored `working_data/`. State when raw evidence is local
only or unavailable to the recipient. A theorem relying on an exact certificate
must identify a durable certificate/checker route; do not imply a clean clone
contains missing raw evidence. Preserve existing owner paths and document any
known backup/restore location rather than assuming backup exists.

An artifact-bearing connected return must pass an evidence-completeness check:
every named source manifest, checker, dataset and output exists at the cited path,
or the affected claim is explicitly marked pending transfer and ineligible for
promotion. Prose statistics do not substitute for a missing executable certificate.

For authorized API work, record available usage, context estimates (label words
or characters honestly), preparation/review effort and repeated returns in the
existing manifest. Optimize total useful research cost, including human review;
there is no mandatory cheap-model stage. The coordination protocol owns the
scientific allocation and stop rule. `tnh-gen` remains dormant unless explicitly
reactivated for the named task.

## Compute directions

- A program-level research workspace may use a `compute-directions/` folder
  for sequential cross-workspace computation companions such as
  `<epoch>-CDIR-NN.md`. Keep one active companion per governing strategy
  scope and preserve superseded companions as frozen sequence history.
- A compute direction records the structural question, falsification purpose,
  exact coordinate types, phase dependencies, controls, witness-preservation
  requirements, stop conditions, theory routing, and expected owner of each
  concrete phase. It is finer than a directions file and broader than a
  probe preregistration.
- Each concrete phase must map its terminal dispositions to the governing
  outcome tree: discriminator, preserved witness or certificate, and next node.
  A later phase may be conditional, but the expected adversarial disposition
  must not terminate the program merely because the favored condition failed.
- A compute direction is not authorization to run, a preregistration,
  implementation design, run manifest, compute return, or result. Every
  concrete run still requires explicit user authorization and a workspace-
  local preregistration, with outputs and ledger updates governed by the
  normal probe rules.
- Put exact panels, sample sizes, seeds, commands, resource ceilings,
  streaming intervals, schemas, and launch sessions in the concrete
  preregistration or operational manifest, not in the compute direction.
- Link the active compute companion from the governing program direction and
  program-level navigation only. Do not propagate that link into constituent
  workspace navigation. Route mixed phases through one primary owner and
  cross-link artifacts rather than duplicating raw output or ledger entries.
