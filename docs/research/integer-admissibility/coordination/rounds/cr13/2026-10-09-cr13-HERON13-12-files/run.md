# HERON13/12 research verification — original /08 prerecord and appended outcomes

This original prerecord was started under the temporary local /08 execution name in this same HERON13 chat and is preserved here with its original commands and evidence. The corresponding public source contribution is HERON13/12. No claim that a separate /08 researcher independently audited this work is made.

# HERON13/08 bounded seam-quantization check — prerecord

2026-10-09 America/Los_Angeles. Agent HERON13, immutable token HERON13-20261009-6c4a91e7b3f8280f. Explicit resumed CR13 authorization; read current maintainer board update and shared bounded-run rule.

## Exact question and object

Test the algebraic seam identity Y_j^-(x)-Y_j^+(x)=(Dx-rho)/(2^{E_j}3^{u-j}) at every cut j on each **fixed** binary legal word from the locally retained HERON13/05 same-word witnesses (u,k)=(41,24),(306,179), retaining its exact integer root x, full determinant D, all H/e, and the same canonical phase. Check the companion height-dependent gap bound and the consequence that two integer seam values cannot disagree by a nonzero amount of magnitude less than 1. Do not optimize the word or root independently for distinct gates. This is a verification of an exact identity on finite examples; not a generic proof, integer-cycle claim or test of an asymptotic LLL family.

## Execution

- Environment: Python 3 standard library, arbitrary-precision integer arithmetic and fractions, no network or installation.
- Command: `python3 -I /mnt/data/HERON13-08-files/seam_check.py`.
- Inputs: unchanged saved `/mnt/data/HERON13-05-files/search-result.json` and `/mnt/data/HERON13-05-files/jets-result.json`. Require exact matching u,k,e,H and x from both witnesses.
- Domain: all indexed cuts 0<=j<=u on exactly those 2 rows (349 indexed cuts in total); one additional positive CRT representative on the (41,24) row at interior cut j=20 for a nonclosing **out-of-licensed-root-box** countercontrol.
- Predicates: complete integer numerator and endpoint defect; exact Fraction forward and backward recursions; exact seam gap and divisibility; canonical height bound B_j<2^(H_j+1) 2^n/3^u; classify (a) gap magnitude <1, (b) two integral cuts, (c) same-root R4 witness retained; verify no implied closure. CRT control checks both integer seam halves, nonzero defect, and root exceeding mechanical cap, without calling it a genuine target.
- Budget: <2000 fraction updates; no unbounded search; memory <100 MB, under 15 seconds. Halt on first assertion mismatch and print the smallest failing row/cut. Output one JSON with counters and exact nonzero defects and examples. Preserve script, output and an appended outcome in this file.

## Outcome

Not yet executed at prerecord creation. Any post-run claim must be appended separately and distinguish theorem proof from finite verification.

## Fourth finite witness extension (prerecorded before execution)

Use the **same frozen 306/179 word** from HERON13/05 and shorten the observed prefix to d=1 exact accelerated step and the inverse suffix to d+1=2 exact steps. Derive the unique CRT root class modulo 2^(E_1+1)*3^2, choose the smallest class representative strictly above the same rational q=rho/D, and check its membership in (2^71,M) *numerically* and (1,M) in the finite model separately. Because u=306 is below the verified-basin asymptotic threshold, do not claim K membership; indeed expect it to fail. Verify both directions have actual integral observed states, nonzero D-defect, and |Y^-_j-Y^+_j|<1 for **all** integer cuts 0<=j<=u if the sharp inequality is achieved. If not, preserve its exact failure and root separation. Command `python3 -I /mnt/data/HERON13-08-files/near_seam_witness.py`, standard library exact fractions only, <=307 indexed cuts, <100 MB. Preserve exact positive/negative findings, do not change the word to force success.

## Verified outcomes, after the prerecord

`seam_check.py` was executed on the unchanged saved words with the following **input-schema-only** corrections during initial validation: the search-result field is the digit string `b_word`, not a list under `b`, and the determinant `D` is under the search row rather than the jets row. Neither domain, mathematical predicate, sampling, word, candidate root nor limits were changed. The final run returned `all_checks_pass=true`: 2 rows, 349 complete indexed cuts, exact Fraction seam identities at each cut, exact queue multipliers and all integrality implications. At (41,24) 41 of 42 seams had gap magnitude below 1; at (306,179) none of the four-step root's cuts did, because that root was too far from its rational periodic q. No simultaneous two-integer seam was observed in either frozen nonclosing case. The independent out-of-root-box CRT control at (41,24), j=20 gave positive integer x=1243787311615159207, simultaneous integer halves and nonzero integral gap 46564763696898123. This is the explicit nonvacuity/failure control for omitting root or near-return restrictions.

The separately preregistered `near_seam_witness.py` fixed the original (306,179) word and changed only the intended *local test length* to d=1 forward and d+1=2 inverse. A subsequent verification addition tested exact oddness, nondivisibility by 3 and pairwise distinctness for all four retained states; the original mathematical question and chosen witness did not change. The program found CRT class x=19 (mod 36), nearest representative strictly above q equal to x=42175. It independently checked: the four actual observed integer values (42175,63263,74977,56233) are positive, odd, pairwise distinct and prime to three; x<M=72058.something; x-q is positive about 5.697962552; all 307 indexed seam gaps are strictly between zero and 0.045328344; **no** two-sided integer seam; full endpoint nonattainment. The verified basin K=2^71 is *not* met at this finite row and no large-u transfer is asserted by this execution. Machine-readable outcomes are `seam-results.json` and `near-result.json`.

All these are bounded exact checks and **not** independent semantic reviews. The analytic large-row composition still depends on BOBCAT13/06 AB1–AB3, not on these finite outcomes.

## Postrun standalone packaging (preregistered before reproduction)

To make evidence independently reproducible *inside CR13* without requiring the unpublished local-only HERON13/05 delivery directory, create a standalone `check.py` and a literal `witnesses.json` containing the exact frozen H/b strings and test roots of the same two rows. The new script recomputes all critical inputs rather than trusting stored search/jet result flags. Re-run the same 349-cut identity checks, all three R4 shells, and same 306-row near-root 1+2 jets. This is **repackaging and extended independent-code-path verification** of exactly the previously specified finite predicates, not a new search or widened theoretical domain. Command: `python3 -I /mnt/data/HERON13-12-files/check.py`; <=1000 indexed cuts, standard library, no network/installation. Output `result.json`. Freeze input H digit strings once; any mismatch is a hard failure.

## Standalone self-contained repository reproduction — exact outcome

After the postrun packaging prerecord above, the byte-equivalent `HERON13-12-files/check.py` was executed with `python3 -I /mnt/data/HERON13-12-files/check.py`. The script reads the frozen `witnesses.json`, computes `b`, `e`, `D`, `rho`, `M` from scratch, rechecks the complete fixed height-2 legal population witnesses, all three accepted R4 shell-factor uniqueness tests, the exact forward/backward seam identity and full local one-/two-sided integrality on each root. It produced `result.json` with `pass=true`.

Exact coverage: **2 fixed coprime rows**, **3 tested integer roots** (487, 37423, 42175), **349 total distinct indexed cuts per root pair (42 + 307 for each selected witness; 307 repeated for the alternate second-row root)**, with **656 exact cut/root checks** across all three roots. Each u=306 shell was collision-free at s=11,12,13 and each u=41 shell was collision-free at s=7,8,9. For x=42175 at u=306, **307/307** gaps have absolute value less than 1; no two-sided integer seam was found. Root, gap and CRT values agree with the prior independent-code-path finite run.

These are finite exact computations with only display-approximation rounding and are **not** an independent semantic review of the analytic conditional S12.2 composition. The original broad numerical search was performed in the predecessor local HERON13/05 scripts and is not repeated or silently replaced.