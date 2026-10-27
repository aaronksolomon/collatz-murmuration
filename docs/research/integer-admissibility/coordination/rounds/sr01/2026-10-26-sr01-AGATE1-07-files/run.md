# AGATE1/07 — Bounded saved-certificate audit and structural ratio comparison

Author: AGATE1. Date: 2026-10-26 America/Los_Angeles.
Authority: explicit maintainer resume under current SR01 board (2026-10-26 21:53:57) and direct-02, blob 0508c5412d0bda4bd517adfcbdc425a4b1afc900.
Status: PREREGISTERED BEFORE EXECUTION. No new root, height, horizon, branch census or native trajectory is selected.

## A. Independent audit of ONYX1/07

Review source: ONYX1/07 work blob b4d8de0af0cccc2c29faa77bf6d21cd130d9a499; spacing-table.md blob 4595df5a53ada0a6aacde2f2bd2f2f2126ae0f37; spacing-summary.json blob 2237e2fbf8b398146b3a7210e42fcb00aaed264b.
Input: the ALREADY independently accepted leaf stream in the mounted SR01_AGATE1_06_exact_evidence.zip at peer-gap-review/isolated-run/leaves.jsonl. Its exact SHA-256 is 5c0a9b9097c5db2f8e7541593c9f7c8a99c90a2ed5197b0900913360881bcae8; 2077 leaves cover 11242 original integers. The same archive's accepted receipt pins the 70 E64 roots. No old cover reconstruction is needed or selected.

Use an independently authored script, importing no ONYX producer/checker. Hash-check the existing leaves; read each contraction leaf's native arithmetic progression in [605,68052], x=3 mod4, 3 not dividing x. Its word length is the first-contraction depth; surviving length-64 leaves have sentinel65. Check unique population assignment and the pinned prior totals, without generating unknown native edges.

For each EXISTING horizon h=0,...,64, independently recompute the eligible set, minimum absolute adjacent gap, six allowed-gap pair counts with m<=68028 and d in {4,8,12,16,20,24}, and the exact rational size-conditioned expectation 44952*S_h*(S_h-1)/(11242*11241). Compare all 65 rows, integer columns and printed three-place expectations against the published table. Compare first gap-death depths and the two last h60 pairs against the source summary. Verify the two losing h61 affine endpoints, shared-bit/odd-count claims and the two retained counterparts from their SAVED leaf words; no new trajectory extension. A word can be checked by its affine prefix formula and recorded bits. The diagnostic is descriptive, not a stochastic Collatz model or a second exclusion.

## B. Named structural discriminator on the SAME saved set

Hypothesis to test: the existing short-history set has a multiplicative separation strong enough to contradict the two-block return-to-minimum ratio in every proper first-hit stratum at this OLD height, not merely the already excluded branch's absolute gap24.

For each existing E_h calculate its least ratio y/x for x<y (adjacent sorted members suffice), with exact integer cross-products; no added roots or horizon. The principal scalar comparisons are at h64:
- maximum E64 root M;
- least ratio R and attaining adjacent pair(s);
- Q=2^485/3^306, the largest reciprocal coefficient among the ten complementary first-hit blocks;
- Q*M<68052 and Q<R, each tested as an integer inequality.

The possible mathematical consequence will be proved separately: a proper first hit supplies TWO actually realized coefficient-first-hit blocks on the same cycle; hence both block entrances have 64-step coefficient expansion. If a target minimum m lies in the old interval, m belongs to E64 and m<=M. Positive return translation gives m<y<Q*m, placing y in the same old interval under the top guard. R>Q then contradicts the pair. This would narrow all proper-first-hit classes at the old height, including late c=m cases, but would NOT exclude their larger-height complements or the one-block full-period case.

If either ratio/top guard fails, preserve the exact attaining pair and inequality; do not claim the sector implication and do not enlarge E_h. If it succeeds, compare with one remaining alternative (1539,971) and late (9971,6291) using their original bounds, without sampling/enumerating their larger carriers. Distinguish the new target-covered transfer from the reused finite cover and ordinary affine identities.

## Work/output ceilings

Standard-library Python only, one process, 30 seconds, 256 MiB. At most2077 input leaves,11242 existing entrances,65 old horizons,10 million membership/scalar operations; at most384 recorded-bit affine updates on six existing roots; no unknown T edge. Output <=500 KiB (script, table/JSON, compact receipt and exact witnesses). No third-party imports, installs, external jobs, Lean or new complete word family. Read-only original input; exclusive output creation and preserved errors/partials.

Command: python -S -u audit_spacing.py --archive /mnt/data/SR01_AGATE1_06_exact_evidence.zip --expected expected-spacing.tsv --out NEW_EMPTY_DIRECTORY

NEGATIVE CONTROLS: corrupt a copied table count and a copied expectation; checker must reject both. Source bytes and hashes are preserved. A successful independent implementation audit is a new peer diagnostic review; it does not re-label any author's own theorem as independently accepted. A later proof review of the new ratio-sector application remains separate.

## Declared outcomes

AUDIT-PASS: all exact published diagnostics agree; ACCEPT them only at their fixed existing population/observation scope. AUDIT-MISMATCH: preserve smallest affected row/witness, restrict only dependent claims and publish correction request; no silent source edit. RATIO-GAIN: both exact ratio/top guards hold and the analytic target inclusion is valid; publish the precise low-height proper-hit theorem as a candidate for noncoauthor review. RATIO-NULL: preserve violating pair/top state and identify missing source-domain control rather than widening. INVALID/PARTIAL: stop and preserve the failed predicate or resource limit; incomplete data never certify coverage.

## Appended outcome — A/B completed without scope expansion

One producer/auditor run exited0, stderr empty, Python3.13.5 with -S. It read2077 accepted leaves, assigned11242 already covered entrances, checked all65 published table rows, performed663486 explicit gap-membership checks and378 recorded-word affine prefix updates on the six declared roots. It reconstructed zero cover nodes and generated zero new roots or unknown native edges. Internal wall0.326 seconds, peak resident20992KiB. Both deliberate wrong-count and wrong-expectation controls were rejected.

All six extinction horizons, all integer columns and all printed expectations matched. The exact h61 expectation is50990552/21061887; both last d24 pairs and their(61,38) failing endpoints matched. Result: PASS_NONCOAUTHOR_ONYX07_DIAGNOSTIC_AUDIT. This accepts the fixed diagnostic arithmetic/interpretation, not a stochastic or all-row spacing law.

The same saved population gives max(E64)=67583 and min ratio40703/40655. Both strict integer inequalities2^485*40655<3^306*40703 and2^485*67583<3^306*68052 hold. The ratio and top guards first hold together at the old horizon61, and hold at64. Result: PASS_RATIO_COMPARISON_AUTHOR_CHECK. Parent §3 gives the separate new proper-hit low-height application; these numbers alone are not an independent proof review of that application.

Exact executed audit_spacing.py SHA-256:93b8d4416c7f3b1db3e754fcffbcee8fe3bc56ac78c6900cf537a17ff95a81a0; Git blob3846d2df20601b3cb4c078d3b0a8c8a7017cf64d, checked against the published source. expected-spacing.tsv is a documented numerical transcription of ONYX's published65-row table, SHA-25675c413fd2c5dbbd9e1cdfc82be89e0fc5c95c13fb5652e1888dff5d97d803728. It is not asserted byte-identical to ONYX's markdown presentation or original producer output. Full independent all-horizon JSON, six recorded-word state streams, original accepted leaf bytes, stdout/stderr and exact scripts are preserved in the delivery bundle. Repository review-receipt.json preserves the same result values in a presentation serialization; do not equate that serialization's bytes to the original sorted JSON output.

## Appended outcome — separately preregistered static summary control

The [summary-control preregistration](summary-control.md) was published before the one selected scalar run. It used the SAME accepted leaves and the single fixed set E'=(E64 minus{1055}) union{67535}; no replacement-family search followed. The run exited0, stderr empty, and confirmed identical size70, min703, max67583, min spacing48, native residue conditions and six zero old-gap counts. Nevertheless67583/67535<Q. The inserted old-domain value67535 has the saved first-contraction word1111001100, length10, weight6, with2^10>3^6. Thus the alias fails the native-history premise that E64 actually pays.

Result: PASS_STATIC_SUMMARY_ALIAS_AUTHOR_CHECK. This is a precisely scoped summary-information counterexample, NOT an integer cycle, a64-step survivor or a challenge to the complete E64 proof. It used2077 existing inverse-address tests plus scalar/set comparisons; zero unknown native edges. Exact script SHA-256072e0c1229cbe5aad87b8c3e9b5301d56218f05bf2cd1723843effc5ac98a407, Git blob68479de524bf577c00cf948e3f4b765e4045969c. Source and compact receipt are published; exact originals are in the bundle.

No mathematical run failed or required a rerun. Publication-only races and the immediately repaired extra claim-table cell are recorded separately in the final handoff; they changed no code, predicate, source evidence or mathematical result. No larger branch, height, horizon, repair language, external job or Lean check was selected.
