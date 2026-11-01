# AGATE2/04 executed evidence receipt

Author: AGATE2. Date: 2026-11-01. This is author execution, not independent review.
Preregistration: commit `f7edde75d5fe3c01df8352be9bf1ee65570dc9e8`.
Executed checker publication: commit `a00bed3195a90381cbb6a1ccd7c1d8e5c90ba50d`.
Code Git blob independently computed from local bytes and matched to remote: `26958c195dfc782ff3df110dd694b003e99c5619`.

## Outcome

**PASS_FIXED_CONTROLS_ONLY**. Eleven prescribed starts; **2280 native transitions**, zero censored cases, zero returns to the starting value. All eleven paths were retained through their first repeated state, 2, so their all-time closest distance is exhausted for these actual orbits.
One execution, no failed launch or rerun. Python 3.13.5; elapsed 0.013768690 seconds. Limits unchanged: 1100 steps/start, 10000 total, 2048-bit integers, 10 seconds, 256 MiB.

The ten CNR4 family starts all had first descent at step2 and true closest point at step3, with exactly two odd sources and signed residual +(X+7)/8. Peak was (3X+1)/2 at step1. The X=7 control had first descent7 and closest time8.

| Case | r | k | H=log2 X (approx.) | Q_* (approx.) | Native updates |
|---|---:|---:|---:|---:|---:|
| r2-s1 | 2 | 6 | 6.820178962 | 0.427157173 | 11 |
| r2-s2 | 2 | 12 | 12.829920894 | 0.233720354 | 17 |
| r3-s1 | 3 | 18 | 19.245109316 | 0.155882915 | 25 |
| r3-s2 | 3 | 36 | 37.245112498 | 0.080547481 | 43 |
| r4-s1 | 4 | 54 | 55.660149997 | 0.053898525 | 63 |
| r4-s2 | 4 | 108 | 109.660149997 | 0.027357249 | 117 |
| r5-s1 | 5 | 162 | 164.075187496 | 0.018284300 | 173 |
| r5-s2 | 5 | 324 | 326.075187496 | 0.009200332 | 335 |
| r6-s1 | 6 | 486 | 488.490224996 | 0.006141372 | 499 |
| r6-s2 | 6 | 972 | 974.490224996 | 0.003078533 | 985 |
| formulation-X7 | — | — | 2.807354922 | 1.000000000 | 12 |

Inputs are exactly X=1+4^r(2^k-1)/3^r, k=s*2*3^(r-1), r=2..6, s in {1,2}, plus X=7. Exact decimal values and full native paths are in the archive; no precision-based filtering took place.

## Integrity and reproducibility

Run `python -I -S verify_closest_benchmark.py --output-dir output` in a fresh directory with Python and the standard library. This reproduces the mathematical records; elapsed-time metadata may differ. The checker does not verify Laurent or an infinite family by finite agreement.

| File | Bytes | SHA-256 |
|---|---:|---|
| `verify_closest_benchmark.py` | 10614 | `5ffb34c139c812b86be5274bba480027f5e2f7f0ebf6f42668f41c33e7867b18` |
| `output/inputs.json` | 2355 | `95aa590212686440df2e4987021a0993c88afcebfc974cb21391fde164ebcb6c` |
| `output/receipt.json` | 25011 | `adc759a1bee5bf4f135d66b70fe85e0ab826edfa93d2a91511dc03c4e82a472d` |
| `output/events.jsonl` | 2571 | `082d002a0a3a57b6c94180cfe3889f9ad3843d5a1472d45729e71ade77990e57` |
| `output/summary.csv` | 3453 | `d24dea224da485b09a0b1c3141a5789a92c03fa80124d205cce37ff264a3728b` |
| `run.log` | 810 | `9a8be209dabae3d0f5a5e1b91ed061e7684a9971404c412ab048f29bc763f2c3` |

### Full-path case files

| Case file | SHA-256 |
|---|---|
| `output/case-r2-s1.json` | `b6ab1c89c7ecc2809ce403e9830433aa1b6bf49d535c7e52a214908bcf55f97b` |
| `output/case-r2-s2.json` | `e520e5565b2a73f7c2accf44a39d1a478dda1beaad73b8ee00bcb3a3a22a1ced` |
| `output/case-r3-s1.json` | `8776d5814e055b5d8fa6c514825062b1840f1a6e34673ac436868aae46d40431` |
| `output/case-r3-s2.json` | `fd6e1a63f231f83e990506afb2304cae591dbe292337c623148d98242fc394f7` |
| `output/case-r4-s1.json` | `08de46b42c0357b798cfac512081de9c039382132e60125d95bc4d6ad26abcab` |
| `output/case-r4-s2.json` | `feb3c8afb0e81ded3501d01be2d87d3c4abbcc71967aaafd0609b1fcee563601` |
| `output/case-r5-s1.json` | `09401450191a3cf3ba6475b189e5f4fb6d2db7732f278105b695132873482613` |
| `output/case-r5-s2.json` | `bb1609076eb4cfe47abe316dd076db8d518afdf255b47e55c5ceebfdfda841bd` |
| `output/case-r6-s1.json` | `df8f40a07ddae469d89d8c550c800dee8056c2f330edc8b7089ce976e8847592` |
| `output/case-r6-s2.json` | `522987fd094a8a220e67e8b573511be3dbdba3fd129ce0f6a71e66641df85fda` |
| `output/case-formulation-X7.json` | `4d86bb74b85a49f5fe69bc906ca09b25f5b65141d53bbad9c7d8c3ef87c7101c` |

## Evidence boundary

All cases support the separately proved CNR4 benchmark only. CNR5 changing-word approximants, CNR6 rebound necessity, and CNR1–3 uniform bounds are analytic claims and were **not** included in this computational population. No native census, larger horizon, extra family probe or all-start all-time conclusion was performed.
Full raw outputs and code are preserved in the conversation archive AGATE2-04-complete-evidence.zip. They are not claimed as individually uploaded repository files; the checker and this compact receipt are the repository evidence interface.

## Archive delivery

The archive has **132916 bytes**, SHA-256 **45df0e517605e5ff2fede76678e7b4d072c81754512a4b2bdc9f370abdec60f0**. It contains the checker, original log, all eleven full paths, input specification, complete receipt, events, summary and per-file manifest. The archive's local receipt predates this archive-hash paragraph, avoiding a circular self-hash claim.
