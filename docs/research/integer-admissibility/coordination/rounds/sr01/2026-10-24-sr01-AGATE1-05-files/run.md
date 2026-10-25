# AGATE1/05 — Bounded repair-language run record

Date: 2026-10-24 America/Los_Angeles. Author: AGATE1.
Authority: explicit maintainer resume, SR01 17:09 discovery board and sr01-direct-02.md. Status: **completed scoped test; original preregistration retained below**. This is one test of a structurally specified repair class, not a full minimum census or sequential head-ban campaign.

## Exact mathematical question

On (n,u)=(10456,6597), let f_t=floor(t log_2(3)), computed by bit_length(3^t)-1. The full height-one first-hit language H1 has p_0=0 and strictly increasing odd positions with max(0,f_t-1)<=p_t<=f_t. Every full word has first positive coefficient crossing only at n and has numerical minimum equal to its canonical root. It includes all legal runs of one-place advances, not only independent adjacent swaps.

Does **any ordinary integer target** in this language retain native admission through physical boundary64? A rejection certificate for all H1 candidates is a scoped structural result: actual targets in the full-first-hit branch must leave the height-one layer. It neither excludes the five late first-hit c=m strata nor all deeper repairs nor the five nonzero canonical-root strata.

## Fixed domain and acceptance predicates

Compute only the row's f array, D=2^n-3^u, F_u=sum(3^(u-1-t)*2^f_t), the exact H1 root bound F_u/(2D)<=m<=F_u/D and their intersection with the reviewed 605<=m<=960407 and m=7 or11 mod12. Integer rounding is exact.

Build the binary prefix tree only through depth20, enforcing the H1 odd-position slots and next-odd deadline, and intersect each node's exact dyadic entrance progression with that root interval and native residues. The progression is calculated by affine lifting; do not loop over every integer in the ambient interval. Since 2^20>960407, a surviving depth20 cylinder contains at most one root. Save every such root, its prefix and exact endpoint. Then follow ONLY these declared roots, stopping at their first H1 grammar violation or at boundary64, whichever comes first. No extra start, depth, row or repair layer is selected.

For a one at physical position j with a previous ones, require max(0,f_a-1)<=j<=f_a. For a zero, require j<f_a while an odd input remains. Violating the lower slot means a positional advance of at least2; violating the upper/deadline means a positive coefficient crossing. Retain these mechanisms separately. A positive crossing before485 is already incompatible with any target minimum by the shared determinant-two lemma, but no broader elimination is inferred for starts not in this declared tree.

## Work ceilings and preservation

Python standard library only; one producer process,30 seconds,256MiB; at most40000 prefix-tree nodes,16384 admitted depth20 roots, and44 additional actual transitions per root (720896 ceiling). Fixed scalar work is at most6597 numerator updates. Output target4MiB; stream/flush one root record as soon as finished and progress every256 roots. Stop on a ceiling or arithmetic mismatch, preserving partials. No package install, external service, random sample, Lean, full-carrier loop or full rational-profile generation.

Producer command: `python -u repair_language.py --out NEW_EMPTY_DIRECTORY`.
Outputs: summary.json, roots.jsonl, run.log. Save exact code and input/source pins in the matching directory; output files use exclusive creation.

A separate **same-author** verifier may check the identical fixed scope by enumerating the at-most8192 binary displacement assignments for the first14 odd positions (f_13=20, f_14-1>=20), rejecting non-strict lists, directly inverting each length20 affine cylinder, and comparing the complete admitted-root set. It may replay at most64 native transitions per admitted root and check every reported first failure. This different implementation is author validation, NOT noncoauthor review. Limits30 seconds,256MiB and16384 roots; write a fresh receipt, preserve producer outputs unchanged.

## Declared outcomes

EXCLUDED-H1: all admitted seeds violate the specified grammar by64. Preserve a complete class-coverage certificate, maximal first-failure depth and causes. Conclude only that an integer full-first-hit target must leave this repair layer. No width-two or larger-row follow-up is automatically authorized.

SURVIVING-LOCAL: one or more seeds still obey H1 at64. Preserve all survivors and their exact local history; do not call them full words, rational extrema or cycles. Identify the untested suffix/return attachment without deepening the run by default.

EMPTY-CYLINDER: there are no depth20 admitted roots. Preserve the cylinder-cover proof, not an alleged full trajectory experiment.

INVALID/PARTIAL: a boundary convention, source identity, branch recurrence, count or operation ceiling fails. Retain the failure and do not use an incomplete list as coverage. Correct only the specific defect with a new recorded outcome before any rerun in the same domain.

The symbolic 2^3857 rational accommodation family is proved analytically in AGATE1/05 and is NOT enumerated by this run. Full-target exclusion and independent acceptance remain separate obligations.

## First execution failure and recorded repair, before rerun

The first producer visited2481 prefix-tree nodes and wrote/flushed298 complete native-root records (103025 bytes), but failed **after** that loop while computing the records hash with `Path.read_bytes()`, raising MemoryError under its256MiB address-space limit. No summary.json or successful receipt was produced. Preserve original executed source as repair_language_failed.py and all producer-run records/log/failure.json. The run is not claimed successful merely because its records were flushed.

A read-only diagnostic found298 parseable records and no local survivors; those are provisional until the coverage/recurrence checks pass. No new roots or deeper trajectories were selected by the diagnostic. The next same-domain producer will use a streaming8192-byte hash rather than whole-file reading, retain the same30-second/256MiB and node/root/transition ceilings, and write into NEW producer-run-repaired. If that repair does not resolve the resource issue, preserve it and diagnose rather than enlarging the scientific domain. No claim of independent review attaches to either run. Duplicate work across attempts will be disclosed in the final counters.

## Successful result and different-implementation author validation

The repaired producer completed with status EXCLUDED_H1 in approximately0.012 seconds. Its298 root-record bytes exactly match the flushed first-attempt records. The bound arithmetic gives479990<=m<=959978; the tree visits2481 nodes and admits298 native roots at depth20. The producer executes972 further native transitions, stopping every root at its first H1 failure. All first failures occur by boundary39.

The separate author validator used8192 odd-slot assignments, obtaining972 legal distinct20-bit words, the identical298 native roots, and the identical complete first-failure list. Its status is PASS_ALTERNATE_AUTHOR_VALIDATION; it replayed6932 transitions including the first20 per root. It does not import the producer's grammar/tree implementation. This is a different implementation by the same author, not independent noncoauthor review.

Counts:218 missed first-hit deadlines and80 advances of at least two positions. The80 leave H1 but are not thereby excluded from the full target. Their last escape is at boundary35. The final deadline failure is m=730343 at source38/boundary39, with24 prior odds, source750412 and endpoint375206. The full first-failure histogram is in h1-receipt.json and the reproducible compact records.

## Self-contained public replay and second resource failure

For durable repository-only reproduction, verify_h1.py reconstructs the entire declared class and certificate without local-only input files. Its first published version, blob e5f793ac923fa594d08e769ed0943e05ff2ea848, failed before native trajectory work while building the cap array under RLIMIT_AS=256MiB. The runtime reserved approximately417024KiB of virtual address space while resident usage was only about95760KiB. A virtual-address-space limit below inherited reservations is not a valid implementation of the intended256MiB resident-memory ceiling.

Before retrying, the local execution continuation recorded replacement by peak-resident-memory checks at phase boundaries and bounded loops, retaining256MiB RSS and the30-second alarm. The exact scientific domain, height interval, slot assignments, seeds and horizon did not change. The failed source is preserved as verify_h1_failed.py and in Git history. No additional producer rerun was selected.

The corrected self-contained replay, Git blob992b2fe654324520a0501e4441cf58349d897737, passed with6932 native transitions in approximately0.065 seconds and peak resident usage96692KiB. It writes a fresh receipt and optionally every compact witness. The printed receipt explicitly says independent_noncoauthor_review=false. The local source bytes were checked against that exact Git blob.

## Total work, scope, and evidence identities

| Execution | Actual native transitions |
|---|---:|
| First producer, later hash failure |972|
| Repaired producer |972|
| Alternate author validator |6932|
| Initial public replay, allocation failure |0|
| Corrected public replay |6932|
| **Total across all attempts** |**15808**|

There are298 distinct admitted integer starts across these attempts; no other actual integer roots were iterated. No full rational profiles or exponential repair family were generated. The original source-byte arithmetic, grammar lifts,8192 slot assignments and logging/hash work are not misreported as native trajectory transitions. All attempts were within the same preregistered class/horizon; the memory-limit implementation change and duplicate work remain explicit.

| Artifact | SHA-256 |
|---|---|
| repaired producer repair_language.py |a0d9789c03da77a9272496cdfbee2e01288330deeaadf03d5a23d2851a4b1dc9|
| alternate author checker verify_repair_language.py |41097f7f1b12f25afeac77b1d44c46efbb25d88133ab36c3691f8faa0ffa1cfa|
| public self-contained verify_h1.py |3d2f05c9afed8e393f31d9d58451a2a9750d147b3ce07c3c3f73f56763140d99|
| full producer roots.jsonl |c435c81de8b111142e5198ccea0b429e85c777c558a37391e758699a543b4864|
| compact public h1-witnesses.jsonl |f5d2b88c5ce4e2deac1f63f65de15c73e6b2f351dfdca0cec30e761bb08b30a1|

Repository artifacts include this run record, h1-receipt.json and the complete self-contained verifier. The full producer outputs, both failed source versions, alternate checker, successful receipts and exact record files are preserved in the downloadable execution bundle, not falsely asserted to be separate GitHub files. verify_h1.py regenerates the complete compact proof from the fixed definitions without that bundle.

Reproduction, selecting new paths:

```text
python -u verify_h1.py --output NEW_RECEIPT.json --records NEW_WITNESSES.jsonl
```

Later analytic deductions Z5–Z7 and the exact five-term reference comparison require no extra execution and authorize no automatic wider/deeper run. Z6's final analytic proof uses the five-term comparison rather than this finite H1 certificate; Z4 and the stronger full-first-hit depth bound retain this explicit finite evidence dependency.

## Publication/accountability note

One board checkpoint accidentally shortened part of QUARTZ1's unchanged historical status text while replacing the whole board. Commit124480f71379348e30eb477176a29e91746fd5e9 restored that unrelated row exactly; no identity/token, peer proof or scientific status was changed. Future board updates use a fresh SHA and preserve all other rows. This is a publication correction, not research evidence or an independent review.
