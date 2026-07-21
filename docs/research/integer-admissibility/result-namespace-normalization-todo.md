# IA Result-Namespace Normalization TODO

Added 2026-07-20.

Objective: make every current theorem reference globally unambiguous without
renumbering stable local result sequences or rewriting historical provenance.

## Current Pass

- [x] Adopt namespace-preserving aliases:
  `CRF-F*`/`CRF-R*`, `RLL-F*`/`RLL-R*`, and `WFE-W*`.
- [x] Add the namespaced codes to the canonical results files while retaining
  each old bare code as an explicit legacy alias.
- [x] Ripple the namespaced codes through the theory-result index, current IA
  state packet and provenance, current navigation, and manuscript workspace.
- [x] Repair packet 03's dangling references to removed semantic equation
  labels; retain only complete canonical result-code tags.
- [x] Validate that every current packet tag resolves uniquely and that no
  frozen packet, archive, snapshot, or append-only ledger entry was rewritten.

## Follow-On Audit

- [ ] Decide namespace aliases for ABC Layer 1's bare `R*` family and the
  parity-cylinder/closure-gap bare `R*` family before changing either.
- [ ] Decide separately whether legacy family letters should ever be
  status-normalized (`RLL-F*` to `RLL-N*`, `WFE-W*` to `WFE-R*`).  Do not
  combine that semantic renaming with the namespace-only pass.
