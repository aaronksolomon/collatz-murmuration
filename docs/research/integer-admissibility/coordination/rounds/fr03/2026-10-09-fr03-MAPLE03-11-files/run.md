# MAPLE03/11 — preregistered RM47 source-residue weight test

Date: 2026-10-09 America/Los_Angeles. Identity/token: MAPLE03 / `MAPLE03-20261009-b915e043a7624cbf98d126e570ac3842`.
Authority: explicit maintainer resume and FR03 bounded supporting-code amendment. Analytic theory [RM47-r1](../2026-10-09-fr03-MAPLE03-11-work.md), published `9cb92f8008c5c5e2b93085f8ec89e9bc3339c918`, is fixed before this execution. **No enumeration has run at this revision.**

## Question and selection, fixed before execution

Does the actual least source residue of enough H85 stopped codes force the same original ARR source's weight below 1/2, closing NC85's residual ell=47 gap? Compute N_high in RM6 and the exact bound B47-N_high/2. The primary success condition is N_high>=65859, checked against the exact rational compulsory floor, not a decimal threshold.

Domain is **exactly** ell=47, r=44, H=85, first positive crossing j=18, and every weak composition of six excess units into seventeen recorded positive positions. Exactly binomial(22,6)=74613 tuples, no sampled or reordered source selection. All allowed full Q=6..13 remain possible; they are not individually enumerated. No root value, fine phase, complete suffix, other renewal or selected length is varied.

For each tuple compute the absolute residue a in [1,2^85) via RM5, and independently via modular reverse composition with a terminal label of one and the exact exponent-one prefix inverse. These are two implementations of a congruence, not two independently realized histories. Verify parity and the required initial renewal class v2(a+1)=45. Record a>=2^76 and dyadic magnitude bin max(0,a.bit_length()-1-75), with the same-code safe cap 2^(-bin). Check total tuple count against binomial(22,6) and N(41,6)-N(41,5). Retain first threshold hits/misses and the minimum/maximum residue tuple.

## Environment, commands and hard resource limits

Existing CPython and standard library only: fractions, math, itertools, csv, json, pathlib, hashlib, platform, time, argparse. No installation, network calls, paid/external jobs or actual Collatz orbit generator.

Command: `python /mnt/data/MAPLE03-RM47/residue_cut.py --output /mnt/data/MAPLE03-RM47/result.json --rows /mnt/data/MAPLE03-RM47/residues.csv`.

Limits: one code stratum; exactly 74613 completed tuples; at most 2000000 forward affine updates and 2000000 reverse modular updates; at most 100000 stored rows; all arithmetic integers at most 4096 bits; internal 25-second wall cap and 45-second process timeout. Generate tuples lexicographically using combinations-with-replacement of six placement indices in range(17), yielding each weak composition once. Abort with a partial JSON receipt on any failed assertion or resource limit; do not retry a widened domain.

Checkpoints: before enumeration, every 2048 tuples, final counts and exact bound. Preserve executed source SHA256, all tuples/residues in CSV, both threshold outcomes, magnitude histogram, exact rational comparisons, counters, timing/environment and row-file SHA256. The same candidate family's positive and negative predicate outcomes are retained.

## Interpretation and successor

If the binary cut closes the mass gap, RM47 plus NC85 becomes an **author candidate** original-selected-length restriction ell<=46, uniform over the licensed roots/heads. Independent semantic and implementation review remains necessary. It does not assert the discarded code sources exist, satisfy their full words/phases or form a cycle.

If it does not close, preserve the smallest actual residue below the threshold and the exact remaining capacity deficit; no further strata are searched in this run. Magnitude-bin output is descriptive on the same complete preregistered population and may yield a separately labeled stronger bound, not a postselected sample.

The scientific continuation is a genuine same-source phase/full-word/R5/shared-path connector in the residual domain, with precise original-selection coverage. No automatic sweep over other r, ell, root, head or phase is authorized by this prerecord.
