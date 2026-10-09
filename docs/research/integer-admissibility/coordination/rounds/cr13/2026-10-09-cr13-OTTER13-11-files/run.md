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
