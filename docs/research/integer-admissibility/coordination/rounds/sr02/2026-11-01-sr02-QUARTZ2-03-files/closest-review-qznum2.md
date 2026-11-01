# QZNUM2 independent numeric disposition — closest native returns

Date: 2026-11-01. Reviewer and independent implementation author: QZNUM2.

## Disposition

**ACCEPT the exact sixteen-start numerical evidence and its finite-path comparisons.** The independent implementation and the primary implementation agree on all sixteen starts, complete ordered native branch strings, canonical full-state stream hashes, stops, repeat certificates, and all shared exact measurements.

**RESTRICT the tall A=665 case to its 10,000-update observation.** That case is censored. Its observed positive Q is a lower bound on its all-time Q, conditional on the all-time minimum being nonzero; it is not an upper bound. The other fifteen cases have an observed repeat and therefore certified all-time minima. None of the sixteen traces returns exactly to its own start.

**No all-start asymptotic conclusion is supported by this sample.** The small calibration starts and the later improvement for X=1403 are finite examples. The finite-excursion theorem B1–B7 has its own independent analytic review and its explicitly narrower scope. This numeric disposition does not extend that theorem to later times.

## 1. Authorization, authorship and execution provenance

The exact registration is [run.md](run.md), published at commit 06a9b76e040df271d27f3faeb9fa6cb66e8d1fa8, blob 7eba555d8f9474f3d8677720ec1c034794370785. Its initial complete-file SHA256 is 7501d5527e8a713c655e3ad2b0112c6f8e585a833f9346d6b48042e5191be4b2. The independent program additionally checks the registered scope bytes before the execution-outcome heading; their SHA256 is ca47882059433b0e27507c3708063a3bb96466bd0e06d2332c1f6bbae6a00189.

[verify_closest.py](verify_closest.py) was independently authored, published and verified at commit 2429ab50db6c28c904975b2831c2b7cbb4224337, blob 4797f62a3024ec26e59199030678a05cd1a0e104, before the owner's explicit execution release.

The single registered command was:

    python verify_closest.py

It exited successfully on its first and only execution. The source was not corrected or rerun. The independent outputs and their file hashes were frozen before the primary reports or traces were opened. No primary implementation was read or imported.

The independent cylinder construction uses one deterministic binary lift per prefix. If the already fixed prefix has denominator 2^i and odd coefficient P, adding 2^i to the candidate representative changes its prefix state by the odd integer P, so it toggles precisely the next parity bit. This produces the required residue without using the primary affine-inverse construction. The independent program then executes the sixteen declared starts directly under the native shortcut map.

The supplied decoder is preserved for reproducibility. It was not invoked to replay the observed trajectories in this execution or the subsequent comparison.

## 2. Actual resources and checks

| Quantity | Independent result | Registered cap |
|---|---:|---:|
| Native updates, all starts | 34,253 | 160,000 |
| Maximum updates for one start | 10,000 | 10,000 |
| Measured execution wall time | 0.784679 seconds | 45 seconds |
| CPU time | 0.782835 seconds | No separate cap |
| Maximum observed state bit length | 2,121 | 4,096 |
| Maximum tracked auxiliary integer bit length | 12,120 | 22,000 |
| Maximum resident set size | 31,092 KiB | Ordinary available memory |
| Starts executed | 16 | Exactly the 16 registered labels |
| Repeated-state certificates | 15 | No required count |
| Censored cases | 1 | Retained as censored |

Every executed update checked the exact affine identity. The eight base/tall balanced controls passed B4–B5 using integer comparisons. All twelve balanced traces matched their prescribed parity words through N. The least representatives were retained and reported without asserting that they satisfied B1. Both power-target controls passed their divisibility, native-word, endpoint, first-descent and complete-path minimum checks. There were no assertion failures, state-cap crossings, global-cap stops, duplicate replacements, or exact returns to the entrance.

The full state arrays are locally retained in independent-full-states/. The published branch strings and starting integers already encode every state losslessly; the canonical decimal-state hash includes time zero and the final repeated or censored state.

## 3. Per-case result

Q values in this table are display values only. Exact states, residuals, detuning integers, affine numerators and rational threshold flags are preserved in [independent-report.json](independent-report.json).

| Case | Start bits | Prescribed N or q | Updates | Earliest closest time | First descent | Observed Q | Minimum status |
|---|---:|---:|---:|---:|---:|---:|---|
| A=5 least | 7 | 8 | 32 | 8 | 8 | 0.665549407 | All-time certified |
| A=5 base | 11 | 8 | 83 | 54 | 8 | 0.505473791 | All-time certified |
| A=5 tall | 19 | 8 | 83 | 8 | 8 | 0.234666417 | All-time certified |
| A=41 least | 65 | 65 | 261 | 65 | 65 | 0.099701286 | All-time certified |
| A=41 base | 71 | 65 | 666 | 65 | 65 | 0.091709674 | All-time certified |
| A=41 tall | 136 | 65 | 498 | 65 | 65 | 0.047689580 | All-time certified |
| A=306 least | 484 | 485 | 2,398 | 485 | 485 | 0.020535527 | All-time certified |
| A=306 base | 494 | 485 | 3,005 | 485 | 485 | 0.020141103 | All-time certified |
| A=306 tall | 979 | 485 | 5,018 | 485 | 485 | 0.010155598 | All-time certified |
| A=665 least | 1,053 | 1,055 | 5,761 | 1,054 | 1,055 | 0.013762933 | All-time certified |
| A=665 base | 1,065 | 1,055 | 6,239 | 1,054 | 1,055 | 0.013607448 | All-time certified |
| A=665 tall | 2,120 | 1,055 | 10,000 | 1,054 | 1,055 | 0.006833843 | Censored |
| Calibration X=7 | 3 | — | 12 | 8 | 7 | 1.000000000 | All-time certified |
| Calibration X=4614 | 13 | — | 99 | 73 | 1 | 0.917842898 | All-time certified |
| Power target a=2 | 4 | 4 | 8 | 4 | 1 | 0.442114109 | All-time certified |
| Power target a=5 | 82 | 8 | 90 | 8 | 1 | 0.053031765 | All-time certified |

Every certified trace closes by repeating 2 with period two. The tall A=665 trace stops at its per-case update limit, with a 355-bit terminal state; its considerably smaller final height does not certify its unseen future.

## 4. The intended discriminators

**Selected endpoint versus whole constructed excursion.** For A=665, the exactly computed length is N=1055. In each of its three lifts, the earliest closest observed state occurs at 1054, before the first numerical descent at 1055. The observed residual at 1054 is positive. Thus the final prescribed endpoint is not the closest return in this excursion. For the permitted large lifts, the proper candidate at 1054 is also the minimizing detuning source in the independently checked envelope.

**First excursion versus the complete native orbit.** The A=5 base start is X=1403. Its constructed-prefix minimum is E_8=70 at time 8. The same trajectory subsequently reaches 47 at time 16 and then 1367 at time 54, giving the certified all-time miss E_*=36. The peak before that closest return is 3644 at time 51. The distinction uses extrema through the minimizing time, rather than the complete trace's eventual minimum 1.

**Named small near-return controls.** Starting at 7 gives T^8(7)=8 and E_*=1. Its pre-minimizer valley is 5 at time 7. Starting at 4614 gives T^73(4614)=4616 and E_*=2, after the valley 31 at time 31. These are the registered calibration starts; they were not selected by a new search.

**Exhausted power-target controls.** The a=2 start is 12, its target is 8 at time 4, and E_*=4. The a=5 start is 2547201726924650771397368, its target is 2417851639229258349412352 at time 8, and E_*=129350087695392421985016. Both complete native paths confirm their predicted minimum and earliest minimizing time.

These observations establish the intended finite distinctions. They do not produce an unbounded family with Q bounded away from zero.

## 5. Comparison with independently frozen primary evidence

Only after the independent outputs were complete and hashed did I inspect the primary saved reports and traces. The comparison did not import either trajectory program and executed zero native updates.

[compare_closest_evidence.py](compare_closest_evidence.py) produced the preserved initial [independent-comparison.json](independent-comparison.json). The shared exact comparisons include:

- All 16 complete branch strings and all 16 canonical full-state hashes.
- 1,260 exact point fields across 60 shared nonnull named points.
- 272 case-level exact fields, plus repeat, construction, envelope and trace-consistency checks.
- All shared exact Q-threshold flags. The primary-only quarter threshold and independent-only two-thirds threshold are explicitly outside the shared-field comparison.
- All 60 shared displayed Q values; their numerical difference is exactly zero. This display agreement is not a proof input.

The initial adapter recorded six label mismatches: the primary calls the final detuning candidate “terminal”, while the independent implementation calls the same candidate “endpoint”. Their times and exact fractions agree. The proper-candidate label already agrees.

The original comparison remains unchanged. [independent-comparison-resolution.json](independent-comparison-resolution.json) explicitly maps terminal to endpoint, checks all eight large-lift detuning-source records, and resolves all six label-only differences. There are **zero numerical mismatches, zero lossless-trace mismatches, and zero unresolved mismatches**. Neither research implementation nor its executed evidence was modified or rerun.

## 6. Evidence fingerprints

SHA256 denotes complete file bytes unless a different convention is explicitly stated in the report.

| Artifact | SHA256 |
|---|---|
| verify_closest.py | f73633d30679f3bddf4ed1c116dddc0c5191b3ec3f4bfbd87cb16354713d9558 |
| independent-report.json | 7169157642c42213ef0402a807fc01be85d4c64d2369b4e2d9a746ca3e4834d6 |
| independent-traces.json | e4ae081a5270b31c971c59d0e98973c492c6273662866ecc25c0add388b9af74 |
| independent-run.log | 6a12f9519f2bcecd5624a9ef05336d37b30394e2103a26b29010018ff3b0e7e6 |
| independent-evidence-hashes.json | f736d3e9c9b4cf5e0d2215e313c1449f098aa97e59dc62c59ddcf4a6e2d2f352 |
| compare_closest_evidence.py | 990eca2da3b07f0cf041c248ceb89ac8119e84a20e00078763460481fe83d2e5 |
| independent-comparison.json | 726b3ed499a7da30d047baa64c3a63877a8fc0d29d46efcc9260593ab9e0ff60 |
| independent-comparison-resolution.json | cfab8730ee119905b386374eeda6d0d9bccdd7a8bb49eae319311e8ef33a9f83 |
| Primary probe-report.json | c9b2e6f2767ba5ed0a9ad433ce0b0a1976bbc0944388f33922bdfb70322b3125 |
| Primary probe-traces.json | d1887656afa0379b9a8b1d27cbed3fc21e9cf61d0be0c1ecd45356e2fdfc0c32 |
| Primary probe-run.log | 87a67e3f7ad4656c35f4b830f7fea38bda39dea679f27e21cc954632021fbae3 |

The frozen independent evidence manifest additionally fingerprints every redundant full-state array.
