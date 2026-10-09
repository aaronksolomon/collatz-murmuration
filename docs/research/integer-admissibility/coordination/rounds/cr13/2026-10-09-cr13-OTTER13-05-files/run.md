# OTTER13/05 bounded supporting experiment — prerecord

Date: 2026-10-09, America/Los_Angeles. Authority: explicit user resume, CR13 board maintainer update, shared resource contract. This record precedes execution.

## Theory question and proposed connector

Can one a=3, Q=C=7, R=1 legal word simultaneously have the exact IAQH-R4 threshold past-factor separation conclusions, large quotient departure complexity, short service delays and two actual integer arms at the SAME bounded canonical root? Test a zero-prefix / fixed-count plateau / terminal-marker generator. Preserve exact endpoint defect; passing does not assert full middle integrality or closure. The analytic construction uses a sufficiently large constant block length and sufficiently large rows; small blocks here are calibration, not a test of that eventual threshold.

## Frozen bounded domain

Use Python standard library only. Compute continued-fraction convergents P/Q of 2*log_2(3) with Decimal precision 100, at most 30 convergents. For upper convergents set epsilon=P-2*log_2(3)*Q and m=ceil((18*Q*epsilon)^(-1/2)); define u=6*m*Q, n=3*m*P, k=(n-u)/3. Keep the first three distinct rows with 30<=u<=5000 and 1<=u*(n-u*log_2(3))<28 (Decimal selection only; D>0, 7|D, n=u+3k and all witness predicates checked with exact integers). No assertion of a certified irrational approximation is based on this numerical row-selection step.

For each row use block size B in {8,16}, seed in {0,...,7}; at most 48 generated profiles. Put L=ceil((14/5)*ln(u)), prefix b[0:L]=0, b[L]=1, terminal b[u-1]=floor(k*(L+1)/u). Partition the intervening positions into blocks of lengths in [B,2B], give each block exactly the difference of floor(k*t/u) at its endpoints, and randomly permute that many ones with the remaining zeros. Check, do not assume, canonical legality or factor separation in these small instances. No expanded seeds, rows or parameters without a new prerecord.

For each profile record exact row/gap/marker/legality, height extrema, C_q, maximum individual service delay, distinct length-L factor count, the full R4 separation conclusion for every attained ordinary height and its exact 3-adic cap depth, and the first collision when it fails. Use d=max(1,floor(ln(u)/2)); require the first d exponents and final d+1 guarded exponents at one root by CRT, with root interval [M_a/4,M_a/2], M_a=rho_0/D. Inspect at most 32 consecutive CRT roots for observed-state coincidences; verify odd integrality, no factor three, positivity, actual height caps and exact nonzero rho-D*x. Record basin K=2^71 separately; small-row basin failures must not be described as cycle-scale witnesses.

## Command, environment, limits and checkpoints

Command: `python calibration.py` in this matching files directory. Standard-library Python in the active container; no network, installation, external job or paid call. Hard limits: 48 profiles, three rows, u<=5000, 30 seconds measured within the program, 256 MiB intended working set; stop at the next complete profile when the time budget is reached. Record Python version and elapsed time. This is one bounded run, not an open-ended search.

Outputs: `calibration.py`, `results.json`, and this run record. Preserve every tested profile's flags and exact smallest failure/survivor records, with a reconstructible quotient word and selected root. Exact rational numerators, determinant and defects are integers, not floats. Final outcomes/counters and any implementation-only rerun will be appended; a first failed mathematical predicate is not silently discarded. No theorem is promoted by finite agreement.

## Outcome

Not yet executed at prerecord publication.
