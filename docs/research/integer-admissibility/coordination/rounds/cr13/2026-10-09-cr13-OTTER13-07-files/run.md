# OTTER13 /07 — pre-execution delta and exact near-seam test

Date: 2026-10-09 America/Los_Angeles. Same OTTER13 token and active invocation. This is written BEFORE the first research-code run of the resumed chat; /06's checks have not yet run.

## Inherited bounds and changed question

Retain /06-files/run.md's exact tile/clock, small conditional-fiber and bounded word-generator domains/counters, 40-second per-run wall cap, standard-library-only environment, at most two runs for this combined probe, fixed seed 1313006, at most 100 candidate roots per selected word. The local command remains `python /mnt/data/otter13_resume/probe.py`. Final code and evidence are stored in this /07-files directory; /06's earlier prerecord is preserved as provenance.

Add AF1–AF3 from [OTTER13/07](../2026-10-09-cr13-OTTER13-07-work.md) as the target to falsify, not merely confirm. For each selected legal word on the ALREADY specified rows (41,24), (306,179), (971,568), verify D>0, rho, M and exact rational cyclic states. In the standard d-step / (d+1)-backward cylinder refine x so (rho-D*x)/J=1 modulo 6. Select nearby roots on both sides of q=rho/D, at most 100 in total. This delta permits the intrinsic height-two root interval (M/4,M), replacing /06's optional narrower diagnostic [M/4,M/2] only for this NEW near-root test. Log occupancy of both intervals rather than implying both are satisfied.

For each same-word candidate, verify exactly: nu_2(rho-Dx)=E_d+1; nu_3(rho-Dx)=d+1; the full forward integer/odd/even/noninteger frontier; the full backward integer/noninteger frontier; the all-phase rational seam identity and its uniform upper bound; observed-arm oddness, positivity, distinctness, mod-3 units and height-indexed caps. Count central phases where both histories are nonintegral. Report the actual absolute maximum mismatch, not just a relative score. Explicitly record basin K=2^71 and asymptotic small-error failures on tiny rows; these do not falsify an eventual theorem. A failure of any finite exact identity or claimed frontier is a mathematical falsifier and stops that test with its full witness.

No claim of a uniform height-two word at the asymptotic LLL threshold is inferred from a finite sample. An unsuccessful finite factor/long-power search is reported. Research execution is not a theorem review.

## Artifacts / first-run status

Write `probe.py`, `summary.json`, and `witnesses.json` locally, recording SHA256 and actual counters/wall time. Publish exact retained witnesses, including negative outcomes and the first falsifier. First run: NOT EXECUTED at publication. Before execution read this prerecord back from main. No installation, paid call, external job or open-ended cycle search.

## Run 1 outcome — appended after execution

Completed in 13.439329 seconds under Python 3.13.5; script SHA256 `5c99431ded25f58fd3c22d8434aa9599e65a3176537ea16eed079d74354c0cbd`. No exact-identity or frontier falsifier. Counters: 1,232 rational clock rows; 49,280 bridge products; 408,567 positive-entry checks; 131 saved 5/7-tile rows; 1,609 enumerated small paths; 2,467 conditional fibers; 3,000 sampled full words (1,000 per specified row); 19 retained near-root candidates; 10,358 exact frontier/seam phase checks.

Positive finite control: row (u,k)=(41,24), sample 112, has all 41 factors distinct at length 7. Negative supporting outcomes: no globally factor-unique sample at the minimum s0 threshold on (306,179) or (971,568); best global counts were 291/306 and 843/971. No sampled retained local root exceeds K=2^71. No observed whole-profile maximum seam error was below one at the initially chosen boundary depths. None of these finite nonactivations is an asymptotic counterexample.

**Diagnostic repair required:** Run 1 labelled `all_R4_threshold_conclusions` using the sufficient test that ALL u phases have distinct factors at s0=ceil(log_3(2M)). That test is stronger than IAQH's actual height-selected predicates. A false value does NOT establish failure of source R4, because its low-height subsets must be checked at their own depths. The underlying global counts are correct; the label must be restricted. Preserve the original run files and hash; do not retroactively claim these were source-R4 failures.

## Run 2 prerecord — appended BEFORE rerun

No new word search or larger domain. Reanalyse ONLY the three exact saved words, measuring for each h=0,1,2 the distinct past s_h=ceil(log_3(2^(h+1)M)) factors among the actual phases H_t<=h. Rename the old Boolean as global-s0 sufficiency and separately record all three true source predicates, witnesses of any duplicated phase pair, and the whole-word factor counts. This fixes a diagnostic implementation/interpretation error, not a theorem falsifier.

For the same three words also instantiate AF3's strict depth choice d=max(1,floor(0.3 ln u)), within the previously allowed boundary limit, and rerun the exact AF1/AF2/AF3 identities on at most 100 nearby roots per word. Preserve failure of head coverage or basin rather than selecting a different word for those gates. Command: `python /mnt/data/otter13_resume/recheck.py`, importing the corrected `probe.py`. Same 40-second cap, no installations, no new sampled words, no third run. Preserve `run01-probe.py`, `run01-summary.json`, `run01-witnesses.json` alongside second-run outputs. Second run: NOT EXECUTED at this amendment.

## Run 2 outcome — completed, appended after execution

Completed in 2.759270 seconds, Python 3.13.5, with ZERO new sampled words. All 19 retained roots and 10,358 seam phases passed the exact arithmetic/frontier assertions. The declared two-run probe is closed; no third execution was performed.

Corrected source R4 counts, reported as distinct/selected at h=0,1,2:
- (u,k)=(41,24): 18/18 at depth 7; 35/35 at depth 8; 41/41 at depth 9. All three predicates pass.
- (306,179): 81/83 at depth 11; 227/229 at depth 12; 306/306 at depth 13. The first two predicates fail. First duplicate phase pairs: (71,155), (72,156).
- (971,568): 210/227 at depth 12; 690/751 at depth 13; 929/971 at depth 14. All three fail. First duplicates: (10,205), (163,171), (9,204).

These are only the three SAME saved selected words. Their longest repeated heads have lengths 2,3,5, exceeding the now-retained prefix depths 1,1,2. No retained root satisfies the 2^71 basin. On (306,179), x=40051 has all-phase absolute seam mismatch below one, yet both formal histories are nonintegers at all 301 central cuts. It still fails source R4 at low heights, head coverage and basin, so it is a scoped calibration, not an executed full asymptotic survivor.

Exact saved words/roots/diagnostics are published in [saved-words.json](saved-words.json), blob `b7e435fbe0f8af3b1ab215a334659d95f5a97919`, verified against local serialization. Full mathematical/evidence interpretation and SHA256 manifest are in [OTTER13/10](../2026-10-09-cr13-OTTER13-10-work.md). The byte-exact executed source and COMPLETE original output JSON are preserved in the conversation archive `OTTER13_CR13_run_evidence.zip`; contrary to the prerecord's intended all-files publication, they are NOT asserted to be committed source files in this repository. The repository now holds the exact retained indexed witness data and receipts. This publication-scope difference is explicit; no local-only code is claimed remotely delivered.

Run 2 probe SHA256: `334432ef20d015ca9a6e91864b1b2e5ab02705410e6abeeea5d5cf034b7f30d6`.
Run 2 recheck SHA256: `e9dd53402738bc20420f912f194df2323cd0b64044b5e161401ceffa842ad66e`.
Run 2 summary SHA256: `05cea19df6c3e8204f62f7d867ab2fecf2a148cc119ee4cb83fee3206db0eba8`.
Run 2 witnesses SHA256: `f4ce0b5a2f4c9dc369e31c82c040631843dc9f32cd806fb3ec4cc52c273e20d9`.
