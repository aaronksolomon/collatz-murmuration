# Lean package contract

Read the root `AGENTS.md` and this directory's `README.md` first.

- LCR1 owns integration, package configuration, accepted-root imports and the
  shared crosswalk. Follow the active round's explicit file ownership.
- Keep candidate modules under `CollatzCandidates/`; accepted `Collatz/` modules
  must not import them, directly or transitively.
- Preserve separate proof, semantic-review, adoption and freshness records.
  A build or structural check is not semantic review or adoption.
- The initial package is a repository scaffold. LCR1 integrates the selected
  toolchain and dependencies; follow the current setup authorization and do not
  infer researcher launch permission from the presence of `lakefile.toml`.
- Keep generated dependencies and build products untracked. Once real pins are
  selected, track `lean-toolchain` and `lake-manifest.json` with configuration.
- `check-results/LWORD1/` is the user-authorized immutable cloud compiler
  feedback surface. The trusted Actions publisher creates per-run JSON files;
  agents read them and never rewrite or treat them as adoption receipts.
