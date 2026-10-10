# OTTER13/11 — bounded expanded-cylinder probe prerecord

Date: 2026-10-09, America/Los_Angeles. Explicit user resume; CR13 board updates 1–2 permit this bounded theory-facing test. This record is written before execution.

## Question and discriminatory outcomes

Test the proposed conjunction on ONE canonical binary exponent word and ONE all-phase integer vector: prescribed growing two-sided local itineraries at every assigned phase, correct adjacency except named seams, both-sign near-periodic root choices, correct phase caps, global distinctness, and exact full-D defect. A wrong seam must still pass its endpoints' outgoing valuations and incoming congruences. Check the resulting higher 2/3 seam divisibility and the weighted telescoping identity. Also check the omitted global multiplicative identity; a failure is a scope limit, not hidden as a survivor.

## Fixed domain and selection

Rows (u,n)=(41,65),(306,485),(971,1539), each checked for exact D>0 and gcd(u,n)=1. Their use is finite calibration, not proof of a continued-fraction or cycle-scale transfer. For each row generate exactly 32 canonical height-at-most-two binary words, seeds 0..31, by uniform exact dynamic-programming sampling of a zero-to-zero height path along the fixed mechanical clock. Record all three actual R4 height-band tests (h=0,1,2), not the stronger all-phase-at-s0 surrogate. Select the first full-R4 word, or the first height-two word if none passes, with that failure explicitly recorded. No resampling beyond this fixed count.

On each selected word, attempt local radii r in {1,2}, integer-block sizes m in {2,4}, both signs of x0-q0: 24 finite vector attempts. The root block consists of indices -r,...,r, using 2r+1 forward and 2r+2 backward prescribed transitions. Refine its common CRT progression so v2(rho-D*x0) is exactly E_(2r+1)+1. Examine at most 64 successive candidates per sign, checking actual positivity/caps/local distinctness and global-minimum eligibility. The other blocks use m+r prescribed forward transitions and r+1 backward transitions. Their roots lie in q_a+[W/2,W], with W=min(floor(u^(3/2)), floor(minimum all-phase cap slack/16)). W is computed without floating rounding, using isqrt(u^3). If W<1 or a needed progression is empty, record failure. For each block examine at most 2048 consecutive roots; no widening. Greedily avoid state repeats, zero seams and loss of the chosen global minimum. Use exact fractions/integers, and verify every final predicate directly rather than assuming the asymptotic supply estimate holds on these rows.

If no complete vector is obtained, preserve the first failing block/cylinder and the selected root; this does not falsify the sufficiently-large theorem. Save every sample's actual R4 outcome and every attempt's exact failure/success flags. Save complete e/L/x and all seam defects for successful attempts; these are finite rational-size calibrations, not basin-K witnesses unless K=2^71 is actually met.

## Command, budget and outputs

Command: python probe.py from this directory, Python standard library only; no installations, network, paid call or external job. At most 96 sampled words, 24 vector attempts, 64 root candidates per sign and 2048 candidates per middle block. Thirty seconds wall-time checked at safe loop boundaries; intended memory below 256 MiB. Stop and preserve a partial result at the budget rather than expanding the domain. One initial run is authorized by this prerecord; implementation-only corrections preserve the failed output and are documented before an amended rerun.

Outputs: probe.py, results.json, and this ledger's appended outcome. Record Python version, elapsed time, counts, hashes and smallest exact witness/failure. Numerical success never substitutes for an independent proof review.

## Outcome

Not executed at prerecord creation.

## Run 1 outcome (completed before Phase 2 prerecord)

Python 3.13.5; exact elapsed time 0.483760023 seconds is recorded in results.json.
The run finished in 0.484 seconds with all 96 sampled words and 24 vector attempts. Four complete vectors passed the declared finite local/seam/cap/distinctness/minimum checks: both root signs at (u,n)=(306,485) and (971,1539), radius 1, block size 2. There were 2,554 phasewise local-history checks and 1,276 nonzero seam-quantization checks, all passing. All four vectors failed exact global multiplicative closure, on the same less-than-one side. None of the 96 sampled words passed all R4 height bands; no vector met the 2^71 basin. These are finite mechanism checks, not full asymptotic witnesses. All failures are in results.json.

## Phase 2 prerecord — exact product-balanced controls

This amendment precedes Phase 2. It does not expand Run 1 or resample its words.
The analytic five-state proposed control (55,83,25,19,29), exponents (1,1,2,1,3), has two true blocks with exits 125 and 11 and entries 55 and 25. Verify exact product equality 125*11=55*25, its nonzero seams and its failed canonical root cap; this is a nonbinary, tiny-row control only.

The next discriminator is whether exact global product balance is merely another spelling of a true cycle in a finite local-integer model. Enumerate states x in [5,199], odd and prime to 3, whose ACTUAL outgoing exponent v2(3x+1) is 1 or 2. Form all subsets of up to three states and their reduced rational products of odd-successor/state ratios. Match reciprocal products of disjoint subsets to locate balanced distinct-state sets of size 2 through 6. Stop after 32 distinct balanced sets or after exhausting these comparisons. Keep a clear completeness flag. This is an explicit finite arithmetic test, not an asymptotic search or a positive-cycle probability estimate.

For each found set enumerate at most all 6! orders, checking canonical exponent prefixes, one-root mechanical cap and every indexed phase cap, one-step incoming integrality and outgoing valuations, actual adjacent equations and exact endpoint. Preserve the first failures and all fully passing finite orders. Failure at any licensed gate is reported rather than replacing it by an easier one. No K-sized claim is possible with this state range.

Command: python product_probe.py; standard library, one run, thirty-second safe-boundary timeout and 256 MiB intended memory. No larger state range, longer subsets, installations or external work. Outputs product_probe.py and product_results.json, with Python version, counters, exact witnesses and stop/completeness status. This run tests the next global connector after the local-seam result, not another height or constant panel.


## Phase 2 outcome and evidence cutoff

Completed in 0.07822836600007577 seconds, Python 3.13.5. All 49 permitted states, 19,649 subset products and 20,923 reciprocal lookups were covered. No balanced distinct-state set of size two through six was found; no ordering check was needed. The 32-set cap and the timeout did not fire; completeness is true for the declared finite domain only. The separate positive nonbinary control has exact product equality and two nonzero seams, but fails root/phase caps, incoming one-step consistency and strict root minimum. Neither run supplies a full R4-plus-basin or cycle-scale survivor. No rerun or expanded search occurred.

Exact executed-file SHA256:

| File | SHA256 |
|---|---|
| probe.py | `b9f2e1e869eb3b754aa29e7ffeda819feb1dbf02d4a42848059ca61985289359` |
| results.json | `2c9f08bab310dce4ae99145bdbcd6e979dc288ccd66c3e6b99ba9a4fe9400fc2` |
| product_probe.py | `c29116e490b2b89434c3344d8f1c620c24ba31f6f0d820157675bec9aaa26901` |
| product_results.json | `26e0fc36bfc6fd2555292557459746009ecc9438c2cd1386940b47ffbbcdbbc2` |

Full executed sources and complete outputs are preserved in the conversation evidence archive. Repository publication is distinguished explicitly in the accompanying work receipt; an artifact's presence in that archive alone does not claim it was committed to main. No compute artifacts are independent semantic review.
