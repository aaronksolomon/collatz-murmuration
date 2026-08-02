# Repository Materials

Use this guide when deciding where a file belongs and how much process it needs.
The goal is to keep reusable code, exploratory work, reference material, generated
output, and archives visibly separate.

## Library Code

Library code is reusable behavior that other files should import.

- Put importable Python modules in `collatz/`.
- Put regression coverage in `tests/`.
- Put small maintenance commands in `tools/` when they are scripts rather than
  reusable package APIs.
- Keep library modules free of notebook display dependencies, import-time
  prints, heavyweight optional imports, and hidden file writes.
- Move stable formulas and helpers out of notebooks before treating them as a
  source of truth.

## Experiments

Experiments are active explorations whose value is in the question, computation,
or result, not in being a stable API.

- Put exploratory notebooks in `notebooks/`.
- Keep notebooks focused on setup, computation, result, and next question.
- Prefer importing reusable helpers from `collatz/` instead of copying support
  code into notebook cells.
- Add purpose/status notes to retained notebooks before moving, stripping, or
  rewriting them.
- Convert durable examples, formulas, and assertions into docs, package modules,
  or tests when they become stable.

## References

References are written context, external source material, or notes that explain
why an experiment or implementation exists.

- Put project notes and companion material in `docs/`.
- Put active research writeups in `docs/research/`.
- Keep the project-wide research chronology in
  [`project-research-history.md`](./project-research-history.md).
- Keep its first-person context and AI-use history in
  [`personal-research-history.md`](./personal-research-history.md).
- Keep PDFs local and untracked unless a specific file is approved for version
  control.
- Use references to summarize context and decisions; do not make them the only
  place reusable code behavior is defined.

## Generated Artifacts

Generated artifacts are outputs that can be recreated from code, notebooks, or
tools.

- Treat notebook checkpoints, caches, logs, temporary HTML, build output,
  rendered plots, and scratch files as generated unless reviewed otherwise.
- Keep scratch outputs in ignored locations such as `tmp/` when they are useful
  during analysis but not part of the research record.
- Do not commit generated files unless they are intentionally curated evidence
  or documentation.
- Do not remove generated-looking files from the repository without first
  confirming they are not preserving useful results.

## Archived Material

Archived material is retained for history, comparison, or possible future
extraction, but is not the active implementation path.

- Use `archive/` for broad repository snapshots and preserved old states.
- Use `docs/research/archive/` for older research notes retained for context.
- Use `notebooks/archive/` only after useful code, examples, and test cases have
  been inventoried.
- Avoid editing archived material except for narrow indexing, provenance, or
  link maintenance.
- When reviving archived logic, copy the stable behavior into `collatz/`,
  `tests/`, or current docs rather than making new work depend on archive paths.

## Triage Rule

When a file does not clearly fit one category, preserve it in place, record the
uncertainty in the relevant inventory or note, and postpone moves or cleanup
until its reusable code, research value, and generated status are understood.
