# Release Program

> **Reading edition.** Use the [versioned citation](edition-note.md) and [paper index](../../papers/README.md). Planning notes below describe earlier stages. [Evidence and availability](availability.md)

Status: active cross-project release coordination

This folder coordinates the outward release of the Collatz boundary work. It
does not replace the manuscript submission gate, the integer-admissibility
research directions, or the future Lean repository's own development notes.

Start with:

- [Release strategy](./release-strategy.md) — governing sequence, gates, and
  immediate Zenodo path.
- [Artifact register](./artifact-register.md) — exact public identities and
  synchronization state.
- [Zenodo metadata](./zenodo-metadata.md) — paste-ready baseline for the first
  deposit, with unresolved author fields clearly marked.

Add further documents only when a separate durable control surface is needed.
Likely successors are a theorem-formalization matrix and a private outreach
register. Do not turn this folder into a second research queue.

## Manuscript versioning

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
