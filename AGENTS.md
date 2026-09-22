# AGENTS.md

Project guidance for code agents working in this repository.

---

## Orientation

- `TODO.md` is obsolete and must not be used as a queue.
- Treat the dirty worktree as user work unless proven otherwise.
- Maintainer clarification (2026-09-21): the maintainer and GPT jointly lead
  theory/directions: the maintainer leads broader scope and intuitive framing;
  GPT leads technical mathematics. Codex owns repository integration and execution.
- Routine state-packet production and maintenance are retired. Use reviewed local
  compact theory and the theory index; assemble disconnected/API inputs directly
  from needed compact components. Existing packets remain preserved, scoped
  fallback sources while compact coverage is populated on demand. This supersedes
  packet-production requirements below; source fidelity and independent review
  still apply. See the IA coordination protocol for the transition.

---

## Project Direction

Modernize toward a `uv`-managed Python project:

- Root `collatz/` package + root `tests/` layout.
- Stable reusable logic → importable modules with focused tests.
- Notebooks remain research artifacts; no copied library code; keep them concise and reproducible.
- Use `x.y` version labels only as research milestone references.
- Single-contributor; lightweight direct-to-main; no PR ceremony unless asked.

---

## Coding Rules

- Python 3.12. Absolute imports. Typed, small functions.
- Keep pure math/data modules independent of notebook, plotting, and display deps.
- No import-time prints, side effects, or heavyweight optional imports.
- Replace library `assert` validation with explicit exceptions when touching that code.
- Add tests before or alongside behavior-preserving rewrites.

---

## Commands

```bash
uv sync --dev
uv run pytest                          # full suite — user-initiated only (see below)
uv run ruff check tests tools collatz/cycles.py
uv run ruff format tests tools collatz/cycles.py
```

**Do NOT run the full test suite unless the user explicitly asks.** For a new or modified tool run only its test file:

```bash
uv run pytest tests/test_probe_<name>.py -v
```

---

## Workflow Rules

**Manuscript release versioning**

- Treat `docs/research/integer-admissibility/manuscript-v5/release/release.json` as the
  canonical manuscript version and release date. Keep the manuscript version
  independent of the Python package version in `pyproject.toml`.
- Typographic corrections and genuinely minor editorial fixes may retain the
  current manuscript version. Any substantive change to a theorem or
  hypothesis, proof structure, claimed scope, mathematical interpretation,
  abstract, manuscript organization, or content-bearing figure requires a
  manuscript version bump and a new release date before rebuilding or
  publishing release artifacts.
- Use a minor-version bump for a backward-compatible substantive manuscript
  revision and reserve a major-version bump for a replacement of the paper's
  central claims or architecture. Use a patch-version bump only when a dated
  public release needs a corrected but mathematically unchanged replacement.
- The manuscript build must read this metadata and place the version and date
  on the PDF title page. Public distribution and repository synchronization
  are governed by the distribution repository's own instructions.

**Files & outputs**

| Location | Purpose |
|---|---|
| `working_data/` | Persistent local research outputs (untracked); default for probe CSVs, logs, plots, reports |
| `data/` | Small reviewed datasets/summaries tracked with the repo |
| `tmp/` | Disposable scratch only |

- Research workspace roots are directory-only containers: save all files in
  purpose-specific subdirectories, including navigation in `navigation/`,
  work ledgers in `work/`, and cleanup plans in `planning/`. This applies to
  the IA program root and constituent workspace roots, including nested
  workspaces; document folders such as `results/`, `directions/`, and
  `planning/` are leaf containers and may hold files. Do not create root-level
  README or pointer-file exceptions. Apply prospectively; migrate existing
  files through a reviewed path/dependency plan, preserving frozen records.
  Repository infrastructure roots retain their required configuration files.
- Routine compute reports and intermediate returns belong under the owning
  `working_data/` directory. The tracked work ledger preserves the condensed
  mathematical outcome and scope, with a link to the operational manifest.
  Do not create or extend tracked per-run compute reports by default. Reviewed
  promoted empirical findings, exceptional theorem-level certificates, and
  explicitly requested tracked handoff reports retain their existing rules.
- Keep new filenames compact for navigation and editor usability:
  - target at most 40 characters before the extension;
  - use at most six hyphen-separated semantic units;
  - prefer established workspace acronyms such as `IA`, `AOP`, `D1`, and
    `DIR` over spelling out repeated context;
  - prefer short sequence labels such as `01`, `02`, and `03` to dates;
  - include a date only when chronology is part of the artifact's identity,
    such as a snapshot, event record, or dated audit;
  - exception: every file created under a research workspace's `prompts/`
    folder must begin with an ISO date prefix, `YYYY-MM-DD-`; prompt chronology
    is part of the artifact identity, and the date prefix does not count toward
    the six-semantic-unit target;
  - encode only the core identity in the filename; put full scope and detail
    in the containing `README.md` and the file introduction;
  - exceed the 40-character target only when an established required suffix
    or genuinely distinguishing information cannot be represented safely
    within it.
- Apply this naming rule prospectively and when directly touching or replacing
  a recent artifact. Do not bulk-rename historical files solely for
  conformance.
- Do not move or rewrite notebooks until their reusable code and test cases have been inventoried.
- Do not remove generated-looking files without user approval.
- Keep PDFs untracked unless the user explicitly approves a specific file.
- A research workspace's `prompts/` folder is reserved for external-agent
  handoff artifacts explicitly requested by the user. Do not place automatic
  compute reports, probe preregistrations, run manifests, or implementation
  notes there.
- Store probe preregistrations in the workspace's `preregistrations/` folder.
  When a compact intermediate compute return is useful in addition to the
  required manifest and work-ledger entry, store it under the owning
  `working_data/<workspace>/compute-returns/` folder. Existing tracked returns
  are migration candidates, not authorization to delete historical evidence.

**Branch-complete research strategy**

- Research investment includes AI reasoning tokens and rounds, human attention,
  verification, documentation, and bounded numerical computation. Prioritize
  structural theorems, elegant reductions, adversarial constructions and
  precisely scoped method limits. Extending numerical bounds or excluded row
  ranges is not an independent goal unless explicitly commissioned by the user.
  Finite cases calibrate mechanisms, falsify claims, expose missing hypotheses,
  or discharge named obligations in a general proof. After finite success,
  identify the obstruction to generalization before commissioning another round.
- Treat research directions and compute companions as compact outcome trees,
  not as linear statements of the favored route. At every genuine decision
  node, include the favored or closure outcome and the expected adversarial or
  worst-complexity outcome. Include a null, non-firing, underpowered, or
  model-invalid outcome when it is materially distinct.
- For every recorded branch, state the exact discriminator, the durable payload
  preserved from that outcome, and its named successor node or explicit
  terminal conclusion. Useful payloads include a minimal counterexample,
  counterfamily, surviving free mode, capacity or entropy lower bound,
  unsatisfied core, or exact theorem debt.
- A pause, stop condition, or theory gate is not by itself a productive
  successor. It is complete only when the branch either establishes a stated
  terminal conclusion about the problem or method class, or exports a precise
  theory question and enough preserved structure to begin the next node without
  inventing a new strategy after seeing the outcome. “A new idea is needed” is
  not a branch disposition.
- Design the expected worst case first whenever maintained heuristics predict
  survival, high complexity, or immediate failure of the hoped-for condition.
  In that setting, fast failure is a successful branch discrimination only if
  its witness has a predeclared route into the next analytic or computational
  question.
- Before activating a new direction or compute companion, perform a compact
  branch-completeness audit: What happens if the first probe fails maximally?
  What happens if its statistic is vacuous, reconstructive, or non-firing?
  What happens if the adversary realizes the nominal threshold immediately?
  For each reasonably expected outcome, what can be proved or computed next
  without post hoc strategy design?
- Keep the tree selective rather than exhaustive. Branch only where an outcome
  changes the mathematical claim, preserved evidence, or next action; use
  stable node identifiers and conditional gates so that the active route is
  auditable.
- Do not launch a probe whose reasonably expected terminal dispositions lack
  branches in its governing strategy. If a genuinely unforeseen outcome
  occurs, preserve it, pause downstream phases, and reconcile the strategy
  before further compute rather than silently extending a linear plan.

**Compute directions**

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

**Probe outputs**

- Default probe output: durable `working_data/*.csv` per run.
- Probe data must stream to disk during the run, not only at normal completion.
  Stopping a probe early must not lose accepted samples, current worst cases,
  counters, or enough metadata to interpret the partial run.
- Long or sampled probes should write append-only row records as they are
  accepted, preferably CSV or JSONL, and flush periodically.  If final sorted
  CSV output is useful, write it in addition to the streaming checkpoint file.
- For multi-run probe series: maintain one compact
  `working_data/*summary*.md` (not separate per-run notes) as an operational
  manifest cross-linking CSVs, logs, checkpoints, commands, exact domains,
  and terminal counters. Avoid extended narrative interpretation there.
- After every completed compute round, update the durable `working_data/`
  manifest and add one compact factual work-ledger entry. If a separate
  intermediate return is needed, put it in the owning
  `working_data/<workspace>/compute-returns/` folder and follow the established
  APS format: compact mathematical compute
  statement, exact statistics, selected interesting cases if any, and scope
  boundary. Keep operational provenance in the manifest or a separate
  provenance companion. Include no proof-route choice or strategic
  recommendation. Create a file under `prompts/` only when the user explicitly
  requests an external-agent handoff.
- For plots: save PNGs under `working_data/`; link from the relevant research note.

**Research terminology**

- A completed computation has a **probe outcome**, whether positive, negative,
  null, partial, or inconclusive. Do not call an unpromoted probe outcome a
  research result.
- An unpromoted outcome is **supporting evidence** and remains in
  `working_data/` plus the active work ledger.
- **Empirical result** is reserved for a computational finding promoted to a
  workspace empirical-results file or consolidated program-level compute
  report and the empirical result index.
- **Theoretical result** is reserved for an analytic/symbolic theorem or an
  exceptional closure-critical or landmark exact certificate promoted to a
  standard results file and the theory result index.
- Apply this vocabulary prospectively. Do not rename legacy artifact files or
  rewrite append-only historical entries solely to replace the word “result.”

**Probes**

Every probe in this repo must be built to stream output — silently running probes are never acceptable.

- Output (progress, counts, intermediate results) must flush to stdout/stderr at least every few seconds. A periodic heartbeat line (e.g. `[heartbeat] elapsed=42s`) is acceptable when there is genuinely no real output to report, but silence is not.
- Probe data files must also be updated during execution.  At minimum,
  accepted samples/rows, failure witnesses, best/worst-so-far records, random
  seed, command arguments, and attempt/progress counters must be durable on
  disk before the next chunk begins.
- Early termination by `screen -X quit`, Ctrl-C, timeout, or process failure
  must leave a usable partial output plus enough log context to summarize what
  was searched.  Do not build probes that keep all records only in memory until
  final exit.
- Chunk sizes and progress intervals must be chosen so that a reader watching the log can confirm the probe is alive and making progress within a few seconds of any given moment.
- Every probe must be designed to run detached from the start using `screen`. Probes that require an attached terminal are not acceptable.
- Launch pattern: `screen -dmS NAME /bin/zsh SCRIPT`; record session name, command, output path, log paths, and status-check command in the relevant research note.
- Redirect both stdout and stderr to `working_data/*.log` so the full run is auditable after detachment.
- All probe outcomes must have a compact `.md` operational manifest inside
  `working_data/` under the appropriate notes folder. It must cross-link the
  raw `.csv` outputs and logs and state exact domain, status, and counters;
  reserve mathematical synthesis for the compute return, work ledger, or a
  separately requested interpretation artifact.

**Long-running jobs**

- For non-probe long-running jobs: same streaming and detachment rules apply.
- Launch detached with `screen -dmS NAME /bin/zsh SCRIPT`; record session name, command, output path, log paths, and status-check command in the relevant research note.

**Subagent prompts (math/proof/research)**

Keep prompts naive and open-ended by default. Do not preload a subagent with the current favored proof route, expected answer, or suspected obstruction unless the task explicitly requires critique of that specific route.

- Theory agents must not run computations, numerical searches, or data
  generation unless the user explicitly asks them to do so. They may propose
  a precise computation and its intended falsification target; Codex must
  implement and rerun accepted probes reproducibly inside the repository.

**Compact theory and focused prompts**

- Maintain the pipeline: results/proofs → compact theory companions → theory
  packets → focused prompts. Follow `docs/research/compact-theory-standard.md`
  and the existing packet-building rules it imports. Results remain authoritative;
  companions are maintained statement interfaces, not separate theorem authorities.
- When creating or materially revising a theoretical result, maintain its
  companion `results/<stem>-compact.md` alongside `<stem>-results.md` (or use
  the established source stem). Preserve source IDs, statuses, exact domains,
  quantifiers, hypotheses, definitions and reusable conclusions. Declare covered
  IDs explicitly during incremental adoption. Convert older theory when needed
  for a handoff; do not bulk-rewrite historical or frozen artifacts.
- Compact companions omit derivations by default. Use precise canonical
  notation and reusable mathematical abstractions, not opaque abbreviations
  solely to shorten text. Results/proofs retain the full argument and useful
  mathematical explanation. Update and review a covered companion whenever its
  source claim changes; mark stale exports unusable as current until reconciled.
- Build both user-submitted and `tnh-gen` prompts from a tailored target and
  pertinent packet selections. Supply prerequisites for interpreting and using
  each statement; do not automatically attach all lemmas used to prove it.
  Include each shared definition once. Include a derivation only when the task
  needs its mechanism, requests its audit/extension, or otherwise cannot use
  the statement correctly; select the needed passage only.
- Every prompt inclusion must serve the target, define a used object, supply a
  necessary premise, or prevent a specific known false route. Recency, adjacency,
  finite success and available context capacity do not justify inclusion.
  Preserve pertinent method limits alongside positive theory. Questions belong
  in the task; the selected theory body remains mathematical.
- Require independent review of new/changed compact statements against their
  authoritative sources, and of the final assembled prompt for correctness,
  relevance, compactness and self-containment. Use a separate reviewer agent or
  an identified independent human reviewer. Author rereads and mechanical checks
  do not count as independent review. Review does not authorize external model
  calls, new research rounds or numerical searches.
- Reuse a concise workspace review/provenance record for exact source/assembly
  revisions, covered/selected IDs, inclusion roles, findings, resolutions and
  verdicts. Keep it outside the mathematical payload. Resolve material findings
  before marking an artifact ready; otherwise label it draft/stale. Changes to
  mathematics or selection require affected review again, not review of unchanged
  unrelated content. Unavailable independent review is not a silent waiver.
- Prompt omissions are task selection, not removal or demotion from the packet
  collection. Preserve frozen/sent artifacts and create a new handoff revision
  when selection changes. Revision does not broaden submission authorization.

**Theory handoff modes (current)**

- Follow the program-level collaboration protocol at
  `docs/research/integer-admissibility/coordination/README.md` for substantial
  cross-agent IA rounds.
- When the active theory interface has authenticated repository access, use
  **connected-repository mode** by default. A task prompt may identify the
  closure-facing question, relevant direction node or source, and requested
  deliverable; the theory agent retrieves exact current repository sources
  itself. Do not assemble a full self-contained state packet merely to repeat
  material the connected agent can read directly.
- Use a frozen packet or compiled context in connected mode when the task
  specifically requires a reproducible checkpoint, independent review against
  fixed bytes, a public handoff, or an audit of a historical state.
- For an external/API theory agent without repository access, use
  **disconnected mode**. Codex prepares a dated prompt under the relevant
  research workspace's `prompts/` subfolder when the user explicitly requests
  a handoff. The supplied context must be self-contained and dependency-closed:
  current symbols and problem, exact proved imports with hypotheses, open
  claims, known false routes, finite-data scope, and any relevant compact
  theory-handoff compute report.
- Prefer a compact task-specific module/dependency assembly over an omnibus
  packet when it can be validated mechanically. Pin exact packet/module or
  source identities when reproducibility matters.
- For disconnected handoffs, select pertinent reviewed packet modules or
  statements and their prerequisites. Attach a whole packet only when its
  entire scope is pertinent and final prompt review confirms that choice.
  Preserve source packets and identify selections in provenance.
- “Prepare,” “draft,” or “package” means create or update handoff artifacts
  only. “Run,” “execute,” or “launch” means actually start a model or process,
  or execute a shell command, and requires an explicit user request.
- Do not attach operational provenance or raw-artifact inventories unless the
  task is a reproduction or audit. Do not create runner scripts, process logs,
  output placeholders, or detached sessions for a direct prompt handoff.

**`tnh-gen` (deprecated)**

- The `tnh-gen` workflow is dormant. Do not invoke it or create `tnh-gen`
  launch artifacts unless the user explicitly reactivates it for the named
  task.
- If reactivated, use `../tnh-scholar/.venv/bin/tnh-gen`, confirm the
  then-current prompt and model settings, and follow the repository's
  long-running-job rules.

**Theory-agent / Codex coordination**

- Treat the theory agent (typically an external GPT theory pass) as the source
  of algebraic interpretation, theorem proposals, and possible program
  reorientation.  Codex supplies repository context, verifies claim scope,
  preserves provenance, runs neutral computation, and keeps the document stack
  synchronized.  The user controls adoption of major research-direction
  changes.
- Codex may surface possible consequences, falsification targets, and concise
  candidate next steps, but should not substitute its own theoretical program
  for a stronger theory-agent synthesis. Unless the user explicitly asks
  Codex to lead theory selection, route competing proof architectures and
  research-direction choices back through the theory agent; integrate and
  verify the returned mathematics rather than over-weighting Codex-originated
  strategic suggestions.
- Repository proof scope is an evidence boundary, not a research boundary.
  Existing theorems may only be invoked under their proved hypotheses, while
  theory work may freely propose stronger statements or replacement
  architectures with new proof debts made explicit.
- Context requirements depend on the declared handoff mode above.
  Repository-connected theory agents retrieve authoritative current sources
  directly and should not rely on prior chat as the mathematical record.
  Disconnected/API handoffs must be self-contained and dependency-closed.
  Raw paths, commands, hashes, logs, implementation details, and audit history
  belong in separate provenance unless the theory task concerns
  reproducibility.
- Keep computation agnostic.  A probe answers a stated structural question and
  reports exact definitions, domain, outputs, and counterexamples; its report
  must not choose the next proof route or infer program architecture.  Codex
  updates directions only from an explicit user/theory synthesis or when the
  user asks Codex to evaluate strategy.
- Do not append one research-ledger entry per run.  Preserve raw rows and one
  factual multi-run summary under `working_data/`, then add one compact work
  entry when the computation round is complete.
- Record each substantial theory-agent push as its own sequential work-ledger
  entry when it has historical or practical value.  Preserve the mathematical
  content compactly, label proved/conditional/conjectural claims, and preserve
  its proposed research directions in the active work ledger. The active work
  ledger is the single complete persistent research record for later
  handoffs; it must not require reconstruction of unrecorded strategy from
  chat or from a directions file. Keep research recommendations out of
  results files. Do not put interpretive questions into a factual compute
  entry.
- Do not update a canonical directions file merely because a theory-agent push
  proposes a promising route.  Record the route and its proof debts in the
  active work ledger first.  Promote it into current directions only after it
  has been explicitly reviewed and accepted as established program direction
  by the user or by a later requested synthesis.
- Preserve every open research direction across reorganizations and strategy revisions unless its closure or demotion is explicitly recorded with the supporting outcome or decision.
- Treat strategy reconciliation as a separate, user-initiated operation.
  Between explicit reconciliation points, record theory work in the designated
  work ledger, results file, and any directly required proof or result-index
  entry only.  Do not ripple ordinary theory pushes into canonical directions,
  state packets, READMEs/navigation, or other high-level summaries. A request
  to record or promote results does not itself authorize a strategy/document-
  stack reconciliation.
- After a theory return, check notation, hypotheses, dependencies, and overlap
  with existing results before promotion. Put established analytic or symbolic
  mathematics in the relevant results file, proof derivations in proof files,
  and every new named theoretical result in
  `docs/research/theory-result-index.md`. Put exceptional exact computational
  certificates in the theoretical results stack only when they discharge a
  named necessary obligation in an active closure proof or establish a novel,
  major standalone bound or exhaustive exclusion. Put other durable,
  program-shaping computational findings in a workspace empirical-results file
  or one consolidated program-level compute report and in
  `docs/research/empirical-result-index.md`; keep supporting computations only
  in `working_data/` and the active work ledger. Update program strategy and
  program-level navigation only during an explicit reconciliation pass.
- For a major program reset, first preserve a compact dated snapshot of the
  received synthesis and claim statuses. Then update the program direction
  and its stable program-level pointer without rewriting earlier append-only
  work entries, archived strategy documents, or constituent workspaces.

**Git**

- Do not use destructive git operations without explicit user approval.

---

## Documentation

- Do not maintain a global TODO or global research queue. Track a concrete
  implementation task locally only when the user requests a persistent plan.
- Keep `docs/research/priorities.md` as the single-line pointer to the IA
  directions folder while IA remains the active research program; do not add
  epochs, debts, summaries, or queues to it.
- `docs/` for notes, references, and archived design material.
- When a research workspace uses external literature, create a folder-local `sources.md` following `docs/research/references/README.md`.
- Do not retroactively edit ADR original decisions — append addendums only.

**Research document types**

- **Compact theory companions** are maintained alongside results under
  `docs/research/compact-theory-standard.md`. They retain source IDs and truth
  conditions, omit proofs by default, and supply reusable packet modules. They
  create no independent result promotion, strategy or empirical narrative.
- **Theory state packets and theory deltas** are pure-theory handoff layers. They
  contain only exact definitions, hypotheses, and proved, conditional, or
  materially falsified mathematical statements needed for theorem use. They
  do not contain open interfaces, research debts, priorities, routes, broad
  landscape interpretation, or empirical observations. Open interfaces and
  program perspective belong in directions; eligible empirical findings belong
  in separate empirical packets. State-packet and delta numbering is independent of
  direction epochs. Write formula-first and omit discussion unless a minimal
  truth-critical scope or nonimplication note is not evident from the formulas.
  Apply this boundary prospectively; do not rewrite frozen or explicitly
  preserved packets merely to conform.
- **Composable packets** must account losslessly for results across explicit versioned dependencies; only results proved superseded, inaccurate, or unreachable throughout their retained scope may be removed entirely from working packet content. Accurate results of limited or demoted methods remain explicit or in mathematically faithful compact summaries.
- Keep each workspace's primary packet presentation intact; Shared Foundations may additionally select definitions alone or foundational results from any workspace, with exact source/version, prerequisite and duplicate tracking.
- **Empirical state packets** are separate optional handoff layers for promoted, persistent, still-relevant empirical findings. Exclude routine probe outcomes and findings obsolete, superseded, or retained solely for closed routes; state exact domains and non-extrapolation boundaries.
- **Work files** are collaborative, append-only ledgers.  Begin with a seed
  context/intro section, then add sequentially numbered entries at EOF; do not
  rewrite earlier entries to reconcile later work.  When a ledger becomes too
  large or its seed no longer gives a compact current handoff, close it with a
  final handoff entry and a status link to a successor such as `*-work-02.md`.
  Start the successor with a compact seed importing the current results and
  directions rather than restating the old ledger; restart entry numbering at
  1 and keep the predecessor as non-active provenance.
- **Results files** distill work ledgers into compact, polished, standalone
  analytic or symbolic mathematical statements with enough
  problem-space/layer/domain context to be read alone. Include clear
  derivations or proof steps and label every claim by status. Write new or
  revised theoretical results formula-first: express domains, quantifiers,
  hypotheses, implications, equivalences, and bounds symbolically, and retain
  only prose needed for truth, scope, or a nontrivial proof step. Give every
  named result a stable result code and every reusable displayed conclusion a
  matching result/equation tag. Put hypotheses shared by multiple results in a
  top-level `## Common Result Context`—including sign regimes such as $D<0$ or
  $D>0$, parameter domains, gcd branches, positivity, and integrality—and state
  only exceptions locally. This common context plus the tagged statements must
  be sufficient for direct state-packet import. Introduce every
  result or named subresult whose principal conclusion is quantitative with the
  literal label `**Bound Result.**`. Computational
  results belong here only at the exceptional theorem threshold: an exact
  certificate must either discharge a named necessary finite obligation in an
  active closure route or establish a genuinely novel and major standalone
  bound or exhaustive exclusion. Large runs, exactness, or absence of observed
  counterexamples do not suffice. Central open conjectures may be included
  when clearly labeled; retain falsified or discarded analytic results when
  they materially clarify the surviving problem or prevent reuse of a failed
  route. Supporting computation must not be narrated in the statement or
  derivation; cite it only in a literal `**Compute Support.**` block giving the
  certified obligation/domain and durable certificate or report references.
  Retain useful mathematical explanation in a literal `**Discussion.**` block;
  strategy and chronology belong elsewhere. The compact companion supplies the
  minimal statement interface, so do not sacrifice proof checkability to reduce
  a future prompt's size. Apply these rules prospectively
  to new or materially revised results; do not rewrite existing results files
  solely for conformance.
  Before creating a research workspace or its results file, read
  `docs/research/results-file-standard.md`.  State at the top of every new
  results file that it follows that standard, including its stable-label,
  status, scope, derivation, and reusable-named-subresult rules.
- **Theory-handoff compute reports** contain only the exact computed domain and
  predicate, exact values in mathematical notation, relevant statistics, at
  most two or three material cases, and the minimum non-obvious interpretation
  or non-extrapolation boundary. They omit commands, paths, hashes, logs,
  implementation narrative, audit history, and strategy. Put that material in
  a separate provenance companion. Prefer one consolidated report for a
  handoff or program checkpoint even when the raw runs have different
  workspace owners; do not split the mathematical report merely to mirror run
  provenance.
- **Empirical-results files** contain reviewed computational findings that
  future theory agents are expected to need as durable structural constraints.
  Use the theory-handoff compute-report body standard: exact domain, predicate,
  values, essential statistics, up to three material cases, and only critical
  non-obvious interpretation. Keep method, arithmetic model, tools, commands,
  raw artifacts, hashes, and reproduction details in a separate provenance
  companion. Routine probes, exploratory panels, per-run observations,
  generic no-counterexample searches, and computations that merely motivated
  the next step remain in `working_data/` summaries and the active work ledger.
  Do not create one empirical-results entry per run. Exceptional theorem-level
  exact certificates belong in the standard results file instead; all other
  computations below the durable empirical threshold receive no result or
  index entry.
- **Proof files** formalize established results with numbered proof steps and
  explicit markers for imported theorems/lemmas/results and unresolved debts.
- **Proof-sequence files** may serve as intermediate skeletons that assemble
  established results in proof order before the full numbered derivations are
  written; label them as intermediate rather than formal proofs.
- **Directions files** are the current forward-looking synthesis for a research
  program, layer, or domain.  Keep them standalone enough to orient new work;
  distinguish imported proved results from conjectural routes, state interfaces
  and priorities, preserve the higher-level landscape interpretation, include
  the active outcome tree and its worst-complexity branches, and link the
  governing work/results/proof files. Directions are the authoritative home of
  open interfaces and program perspective; state packets do not mirror them. A
  linear work order is sufficient only where each predecessor leaves a single
  justified continuation. Date and label the file's status, and archive
  superseded directions rather than leaving multiple files marked current. A
  workspace without sequential direction epochs may update its current file in
  place for minor clarifications only.
- For a fast-moving local research workspace, keep its established directions
  filename as a stable pointer and place sequential active epochs such as
  `directions/<workspace>-directions-01.md` under a local `directions/`
  subfolder.  A material strategy change creates the next numbered file and
  freezes the predecessor.  Keep completed computation programs and other
  superseded strategy out of the active epoch; preserve pre-sequential material
  in one clearly historical local directions file when needed.
- For fast-moving IA strategy, keep `directions/integer-admissibility-directions.md` as a
  stable pointer to sequential files under `integer-admissibility/directions/`.
  Maintain one active epoch with its debts embedded; freeze superseded epochs,
  and reconcile broader research summaries only at an explicit checkpoint.
  Use an integer epoch `N` for a new strategic architecture and a decimal
  successor `N.k` for a theorem-driven replacement that preserves the same
  architecture while materially changing its active debts, order, or compute
  boundary.  Each decimal successor receives its own directions file and
  freezes its predecessor; compute companions inherit the governing epoch
  label but retain their independent sequential `CDIR-NN` number.
- IA governance is one-way. Program-level IA directions may select and cite
  theorem or work artifacts from constituent research workspaces. Constituent
  workspace READMEs, local directions, work ledgers, results, proofs, and state
  packets must not point back to, mirror, or track the active IA epoch, IA debt
  identifiers, IA priorities, or IA compute gate. An IA epoch change therefore
  updates the IA direction stack and program-level pointers, not workspace
  files. Workspace conclusions flow upward during explicit reconciliation;
  the IA program controls which workspaces are active, not vice versa. Frozen
  historical documents may retain IA links that identify their original
  governing provenance; do not rewrite them just to apply this rule
  retroactively.
- Do not recreate `integer-admissibility/ia-current-debt-matrix.md` or another
  compatibility debt register. Current debts live only in the active IA
  direction; retired debt documents remain frozen under `archive/`.

---

## Math Notation (`docs/research/`)

Research notes use `$...$` inline and fenced ` ```math ``` ` display blocks.
For project-wide Collatz notation and reserved symbols, read
`docs/research/integer-admissibility/reference/ia-canonical-symbol-glossary.md` before
introducing new central symbols. `docs/research/symbol-glossary.md` is the
frozen reference for pre-canonical documents and is not maintained.

| Item | Correct | Wrong |
|---|---|---|
| Greek | `$\rho$`, `$\rho_k(b)$` | bare `rho` |
| Min/max operators | `$\min_k \rho_k(b)$` | `min_k rho_k(b)` |
| Min/max quantities | `$\rho_{\min}$`, `$x_{\min}$` | |
| Multi-letter subscripts | `$Q_{\text{odd}}$`, `$b_{\text{AB}}$` | `$Q_{odd}$` |
| Exponentiation | `$2^n - 3^u$` | `2**n` |
| Sums | `$\sum_i b_i$` | `sum_i b_i` |

Code references (function names, module paths, file paths) use backtick spans, not math. The script `tools/repair_math.py` automates fixes on `docs/research/*.md`.

---

## Notebooks & Plots

- Cells should follow the mathematical argument: definitions → computations → tables → plots → conclusions.
- Move display formatting, table construction, and plotting scaffolding into `collatz.display_utils` / `collatz.plot_utils`.
- Use Bokeh for interactive or multi-series plots; match the existing dark cycle plot style.
- Use colorblind-safe encodings: combine a perceptually ordered palette with line dashes, marker differences, or direct labels — do not rely on red/green alone.

---

## Diagrams (`docs/research/`)

- **No ASCII art.**
- Flowcharts / decision trees / state machines → Mermaid (` ```mermaid ``` ` block).
- Data plots → Bokeh PNG:
  - Always place the legend outside the plot area.
  - Instantiate a **fresh Chrome driver per figure** (reuse causes session crashes after rendering errors).
  - Store PNGs in a subdirectory named after the markdown file, e.g. `docs/research/d1_d3_explainer/fig01_xxx.png`.
  - Embed with a relative path: `![caption](d1_d3_explainer/fig01_xxx.png)`.
  - Every set of Bokeh research plots must have a companion standalone script in `tools/generate_*.py`; it must print each saved file path.
