# IA Canonical Family Drafts

Date opened: 2026-07-26

Status: all nine live canonical families converted and comparison-audited;
retained as deterministic inputs to the integrated canonical presentation

This directory is the contained theorem layer for the live Integer Admissibility consolidation. Each live family has its own results file so its definitions, imports, dependency order, proofs, and exact open boundary remain independently auditable. [`tools/build_ia_canonical_results.py`](../../../../../tools/build_ia_canonical_results.py) deterministically integrates these files into [`ia-canonical-results.md`](../../ia-canonical-results.md).

Every family results file must follow [`results-file-standard.md`](../../../results-file-standard.md), use [`ia-canonical-symbol-glossary.md`](../../ia-canonical-symbol-glossary.md), and contain only theoretically proved, imported proved, or exact computer-assisted proved results. Historical conjecture dispositions remain frozen in [Direction 05](../../directions/ia-directions-05.md#8-active-and-discarded-conjecture-dispositions), while current strategy is selected by the stable [IA directions pointer](../../integer-admissibility-directions.md). Construction history, source mappings, and promotion decisions remain in the consolidation work ledger and provenance files.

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

The nine-family integration was completed on 2026-07-27. These files remain side-by-side comparison and build inputs; their source-map sections stay here while the theorem-facing integration keeps provenance in its dedicated companion.
