# IA Canonical Family Drafts

Date opened: 2026-07-26

Status: all nine live canonical families converted and comparison-audited;
integration into the final canonical presentation remains deferred

This directory is the contained theorem-drafting layer for the live Integer Admissibility consolidation. Each live family receives its own results file so its definitions, imports, dependency order, proofs, and exact open boundary can stabilize without enlarging or prematurely reorganizing `ia-canonical-results.md`.

Every family results file must follow [`results-file-standard.md`](../../../results-file-standard.md), use [`ia-canonical-symbol-glossary.md`](../../ia-canonical-symbol-glossary.md), and contain only theoretically proved, imported proved, or exact computer-assisted proved results. Conjectures remain in [`ia-canonical-conjectures.md`](../../ia-canonical-conjectures.md). Construction history, source mappings, and promotion decisions remain in the consolidation work ledger and provenance files.

The planned files, in dependency order, are:

1. [`ia-r1-cyclic-transfer-and-obstruction-results.md`](./ia-r1-cyclic-transfer-and-obstruction-results.md) — converted and comparison-audited
2. [`ia-r2-legal-transfer-boundary-and-green-results.md`](./ia-r2-legal-transfer-boundary-and-green-results.md) — converted and comparison-audited
3. [`ia-r3-integral-repayment-and-sheets-results.md`](./ia-r3-integral-repayment-and-sheets-results.md) — converted and comparison-audited
4. [`ia-r4-positive-circuits-and-pin-descent-results.md`](./ia-r4-positive-circuits-and-pin-descent-results.md) — converted and comparison-audited
5. [`ia-r5-low-height-span-and-localization-results.md`](./ia-r5-low-height-span-and-localization-results.md) — converted and comparison-audited
6. [`ia-r6-chord-resonance-and-prime-depth-results.md`](./ia-r6-chord-resonance-and-prime-depth-results.md) — converted and comparison-audited
7. [`ia-r7-direct-row-floor-bounds-results.md`](./ia-r7-direct-row-floor-bounds-results.md) — converted and comparison-audited
8. [`ia-r8-boundary-complexity-and-exclusion-results.md`](./ia-r8-boundary-complexity-and-exclusion-results.md) — converted and comparison-audited
9. [`ia-r9-external-cycle-length-bound-results.md`](./ia-r9-external-cycle-length-bound-results.md) — converted and comparison-audited

All nine filenames use the accepted family namespaces. Bare `IA-Rk` names the family; every addressed result uses a decimal code, with `.0` reserved for the core, foundational first, or standalone result.

Integration is deferred. A later explicit pass may keep these as the canonical modular presentation, assemble a compact index, or merge selected families into `ia-canonical-results.md`; no such outcome is assumed by this directory structure.
