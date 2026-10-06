# IA Result-Namespace Normalization TODO

Added 2026-07-20.

Status: completed and archived 2026-07-28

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

- [x] Retain the stable bare headings in ABC Layer 1 and the closure-gap
  source files while using the already established global aliases `L1-R*`
  and `CG-R*` in inventories, crosswalks, and external references. No source
  heading rewrite is required.
- [x] Preserve the stable legacy family letters `RLL-F*` and `WFE-W*`.
  Status remains an explicit claim attribute rather than an encoded label
  rewrite, so no `RLL-N*` or `WFE-R*` migration is authorized.

The canonical stable-result inventory and provenance crosswalk are the
successor authorities for global result-code normalization.
