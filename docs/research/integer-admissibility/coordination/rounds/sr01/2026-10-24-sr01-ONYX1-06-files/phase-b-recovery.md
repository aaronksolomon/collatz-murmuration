# Phase B output-limit stop and saved-frontier recovery

ONYX1, 2026-10-24. This is a failure/recovery receipt supporting the existing run.md, not a new target or expanded experiment.

The first Phase B run stopped at its conservative uncompressed-output guard after39056 complete records and4128849 bytes, at boundary39. This is not a completed geometry-ablation result. The exact source SHA-256 is `e5ecd5819efc430f5f967ff4da42408d7b534ddb197689b517fec4f7c11f25f3`. Source, original partial records and traceback are preserved in failed-phase-b (possibly losslessly compressed in the final bundle).

Reading the saved forest identifies exactly318 nonempty unprocessed children:233 at depth39 and85 at depth40. Each is already a singleton, since these powers of two exceed68052. There are319 additional empty children, discharged by progression counting without a native update. Thus continuing ONLY this saved frontier through the original boundary64 requires at most8183 more processed nodes, giving at most47239 cumulative nodes including the failed attempt—below the original60000-node ceiling. No root is added or extended beyond the original horizon, and no completed prefix is re-generated.

The recovery will preserve the failed forest as an immutable prefix. It will record at most one nonempty child per remaining singleton (the other residue lift is empty), store successful proof records with gzip compression, and explicitly count both tested lifts and actual affine updates. All counter ceilings apply cumulatively to failed and resumed work. The original4MiB successful-output budget is retained; compressing the saved failed record preserves its exact original bytes without enlarging this budget. No claim about a complete result is made before the resumed leaf accounting succeeds.

Command: python -u resume_expansion.py. Inputs: exact saved failed source and expansion-tree.jsonl. Outputs: expansion-continuation.jsonl.gz, expansion-kernel.json, expansion-resume.log. Same original interval605..68052, native residues, depth64, six differences and30-second/256MiB limits. Any second failure remains a terminal unresolved ablation; no larger resource allowance is selected.

Correction to run.md Phase A descriptive environment line: the exact producer receipt says Python **3.13.5**, not3.11.8. Its summary elapsed value is0.466856491 seconds;0.482335 is the final log timestamp after hashing/writing. Producer-reported peak RSS is129156KiB and the outer shell peak is132868KiB. These reporting corrections do not change executed code, counts or mathematical predicates.
