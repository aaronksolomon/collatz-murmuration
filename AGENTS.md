# AGENTS.md

> **Reading edition.** Treat historical assignments and permissions as inactive. Verify current maintainer authorization and the required sources before resuming work. [Evidence and availability](docs/release/availability.md)

Project contract for agents. Read this first, then load only the task-specific
rules below. Linked rules are authoritative within their scope; user instructions
and existing task authorization take precedence. Paths are repository-relative.

## Public content

Treat every file and commit as public, including while this repository is private. Work only in the maintainer-authorized repository `aaronksolomon/collatz-murmuration`. The old repository is archived. Use a fresh clone after a history change and verify the remote, current main and assignment before writing.

Use repository-relative paths, original exposition and bibliographic links. Exclude local paths, personal contacts, credentials, account identifiers, private conversations, session links and logs. Do not upload outside text, papers, screenshots, figures, code or data. Never restore withheld material. Check the staged diff, attachments, generated outputs, approved public author and committer identities, and the final commit message including automatic trailers before pushing. Keep research attribution without session links. Withhold anything uncertain and flag it privately. Pass this rule on in every assignment, review and handoff.

**Research results only** (the maintainer, 2026-12-31). Save the mathematics, the evidence for it, and the coordination record needed to follow who did what. Nothing about a person, a machine, an account or a conversation belongs here, however harmless it looks. [What to leave out, what to write instead, and the check to run before each write](docs/workflow/public-record.md).

**The archive.** You may read the archived `Collatz_Project` for context; you work and write here. Name an archive document by its repository-relative path, never by a link, and copy or quote nothing from a document that is absent here. If such a document would help the research, [flag it](docs/workflow/public-record.md#a-useful-document-that-is-only-in-the-archive) for the maintainer to consider.

## Start with the task

- Treat dirty/untracked work as user work. Inspect status before editing;
  preserve unrelated changes and commit only the intended paths.
- Search by result ID or named path before reading large indexes, ledgers or
  navigation trees. Do not load the whole theory index as onboarding context.
- For IA program selection, use the [stable direction pointer](docs/research/integer-admissibility/directions/integer-admissibility-directions.md).
  For local work, read the owning direction and only the source statements and
  latest relevant entries. Local progress does not automatically change IA strategy.
- `TODO.md` is obsolete. No global TODO, research queue or duplicate debt register.
  [Priorities](docs/research/priorities.md) remains a one-line direction-folder pointer.

## Authority and collaboration

- The maintainer and GPT jointly lead theory: the maintainer leads broad scope,
  intuition and highest-level direction; GPT leads technical mathematics.
  Codex owns repository integration, implementation, tests and execution.
- GPT may create new coordination work files and matching artifact directories
  directly on `main`, following the scoped
  [coordination instructions](docs/research/integer-admissibility/coordination/AGENTS.md).
  Codex integrates all other canonical surfaces unless explicitly authorized
  otherwise. Published messages and shared round records are not a second
  concurrent editing channel; the scoped fluid-team rules permit only
  authorized prelaunch `direct` edits and each agent's own `role-status` row.
- Use the [coordination protocol](docs/research/integer-admissibility/coordination/README.md)
  for cross-agent work. Record consequential decisions and exact source baselines;
  do not copy every conversational turn. Fetch/inspect before integration and push;
  preserve concurrent work and reconcile conflicts. No force-push without explicit
  user approval.
- Do not invoke, request approval for or retry the GitHub connector tools
  `create_tree` / `github_create_tree` or `create_branch` / `github_create_branch`,
  including namespaced variants; their user-prompt flows hang. Make authorized direct
  repository writes through local Git or the established direct GitHub API route,
  following the coordination contract's ownership, atomic publication and race rules.
- A fresh assigned researcher's first commit is an ID-only claim in its reserved
  board row, with a fresh immutable token and no work file or status report.
  Verify that claim before full theory intake and research; publish work afterward
  under the coordination contract. Existing verified claims retain their tokens.
- Continue within existing authorization. Ask for a decision when scope, direction,
  resource commitment or an unresolved scientific choice changes. A proposed
  research round is not permission to run computations or external models.
- Connected GPT theory agents have standing permission to write and run bounded
  code that directly supports an assigned active theory round, using an owned
  coordination work/file pair and its run record. Long, expensive or scope-expanding
  searches still require explicit authorization. Other concrete research runs need
  explicit user authorization and a local preregistration. Already authorized
  runs/branches within their recorded limits need no repeated confirmation.
  `tnh-gen` is dormant unless explicitly reactivated for the named task. Preparing
  a handoff never authorizes submission or execution.
- For a reasoning-model `tnh-gen` theory/audit call, explicitly set both model and
  reasoning effort and **use `--no-max-tokens-limit`; do not pass `--max-tokens`**.
  The provider's completion allowance includes hidden reasoning tokens, so a fixed
  cap can be consumed before answer text is emitted (`EMPTY_CONTENT_WITH_TOKENS`).
  Use this call shape:

  ```bash
  ../tnh-scholar/.venv/bin/tnh-gen \
    --config RUN_CONFIG --prompt-dir PROMPT_CATALOG run \
    --prompt PROMPT_KEY --input-file INPUT \
    --model MODEL --reasoning EFFORT --no-max-tokens-limit \
    --output-file OUTPUT --status-file STATUS_JSONL
  ```

  Model-max mode makes `tnh-gen` preflight the model's full possible output cost.
  Set an authorized run-local `max_dollars` high enough for that conservative
  estimate; do not alter the shared/user configuration. Record the resolved model,
  effort, model maximum and preflight ceiling in the preregistration and manifest.
  An empty-content response is a failed run and supplies no mathematical evidence.
- Connected GPT code and evidence remain candidate work until Codex reviews the
  delivered artifacts and reproduces or independently verifies promotion-critical
  claims. API/disconnected theory agents do not run numerical searches or data
  generation unless their assignment explicitly authorizes it. Keep research
  subagent prompts open-ended unless a specific critique requires a proposed route.

## Evidence and preservation

- Research should serve the assigned explanatory question and guiding intuition,
  challenged rather than assumed. Do not substitute a convenient threshold,
  classification or publishable lemma for the unresolved phenomenon. At direction
  checkpoints distinguish what a result explains from which proxy it improves;
  simple decisive discoveries are welcome. Follow the
  [discovery alignment standard](docs/workflow/research.md#discovery-alignment).
- Results/proofs own mathematics; work ledgers own chronology; directions own
  research selection; indexes provide discovery. A commit or model agreement is
  not proof. Keep claim status, novelty, review, delivery and adoption distinct.
- Use authoritative source sections directly. Create compact companions only
  when a task or reuse warrants them; update covered exports or mark them stale
  when sources change. Routine state-packet production/maintenance is retired.
  Preserve old packets as checked, scoped fallback sources, not a mandatory layer.
- Changed compact statements and assembled disconnected theory inputs require
  independent semantic review. Reuse unchanged reviews; mechanical checks and
  author rereads are not substitutes. No bulk historical conversion is required.
- Preserve frozen/sent artifacts, snapshots and prior ledger entries. Append
  corrections; do not rewrite history or ADR decisions. Do not remove generated-
  looking files or use destructive Git operations without explicit user approval.
- Do not move or rewrite notebooks until reusable code and test cases are
  inventoried. Preserve existing outputs unless cleanup is explicitly authorized.
- Keep PDFs untracked unless the user approves a specific file.
- IA governance is one-way: program directions may select local results;
  constituent workspaces do not mirror active IA epochs, debts or priorities.
  Major direction changes and strategy reconciliation remain user-initiated.

## Engineering and checks

- Python 3.12; `uv`; root `collatz/` package and `tests/`. Use absolute imports,
  typed small functions, and focused tests alongside behavior-preserving rewrites.
- Pure math/data modules must not depend on notebook/display/plotting packages.
  No import-time prints, side effects or heavyweight optional imports. Replace
  library `assert` validation with explicit exceptions when touching that code.
- Notebooks are concise research artifacts importing reusable library logic.
- `uv sync --dev` sets up development. Run only affected test files, e.g.
  `uv run pytest tests/test_probe_<name>.py -v`. **Never run the full suite unless
  the user explicitly asks.** Scope lint/format to touched files; the baseline
  command is `uv run ruff check tests tools collatz/cycles.py` (or `ruff format`).
- Use lightweight direct-to-main integration; no PR ceremony unless requested.
  Research `x.y` milestone labels are independent of Python and manuscript versions.

## File destinations

| Material | Home |
|---|---|
| Persistent raw outputs, logs, ordinary compute returns | `working_data/<owner>/` (ignored; unavailable through Git) |
| Small reviewed datasets/summaries | `data/` |
| Disposable scratch | `tmp/` |
| Research statements, ledgers, directions | Owning purpose-specific research folders |
| Cross-agent decisions/returns | IA `coordination/`; each lane uses one `*-work.md` plus its optional matching `*-files/` directory |

Research workspace roots are directory-only containers; navigation goes in
`navigation/`, ledgers in `work/`, plans in `planning/`. Infrastructure roots keep
required configuration files. Preserve existing history; no bulk migration.

## Load only the relevant contract

| Task | Required additional reading |
|---|---|
| Any write | [Public record](docs/workflow/public-record.md) |
| Create/move files; math notation; notebook/figure changes | [Artifact rules](docs/workflow/artifacts.md); [notebook migration](docs/notebook-import-modernization.md) when applicable |
| Library/tool changes | [Module boundaries](docs/module-boundaries.md); compute contract if implementing research execution |
| Theory intake, promotion, work ledgers or strategy | [Research rules](docs/workflow/research.md); [results standard](docs/research/results-file-standard.md) for statements/promotion |
| Compact export or theory handoff | [Compact/selection standard](docs/research/compact-theory-standard.md); coordination for connected/disconnected mode |
| Implement/run probes or long jobs | [Computation contract](docs/workflow/computation.md): streaming, detachment, preservation and one manifest |
| Cross-agent round or remote integration | [Coordination](docs/research/integer-admissibility/coordination/README.md) |
| External literature | [Reference rules](docs/research/references/README.md); workspace `references/sources.md` |
| Manuscript build/release | [Release rules](docs/release/README.md), canonical `release/release.json` and workspace submission gate |

Do not read every linked guide by default. Specialist rules apply when the task
reaches that activity, not merely because the files exist.
