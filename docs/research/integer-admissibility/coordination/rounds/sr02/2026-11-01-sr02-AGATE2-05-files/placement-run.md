# AGATE2/05 second bounded discriminator — saved-valuation placement

Date/owner: 2026-11-01, AGATE2. Prerecorded after the first registered run, before this static comparison. No new native trajectory, root domain, height interval, odd-run extension, or arbitrary horizon is introduced.

## Reason and precise added predicates

A9's first run recorded, for every one of the original 70 E64 heads, s=nu_2(T^64(x)) and its odd core. The recorded example 4591 has core 4541, below its proposed minimum. This motivates a separate SAME-cycle use of those already obtained values, not another native iteration.

For one hypothetical low-minimum/full-first-hit target, define d(x)=665*(64+s(x))-1054*a(x). A candidate SOURCE m must pass A9, have core(m)>m, and d(m)<=0. For a proper shallow anchor x at determinant level -t with 0<=t<=c<=4, it must pass A9 (return at x has the same full counts), have core(x)>m, and d(x)<=t<=c. Use the weaker d(x)<=c as a safe necessary cover. Each initial x is at least m. The original first 64 states already exceed x by their E64 expansion.

All these tested endpoints are proper: x<=68052 implies T^64(x)+1<2^56 from T(y)+1<=(3/2)(y+1) and 3^5<2^8, so s<=55 and 64+s<=119. The latest licensed shallow start is10139, leaving317 steps. The source has the whole10456 steps. Least period therefore makes core(x)>m strict. Do not use this phase ceiling at an unrelated arbitrary cycle phase.

## Domain and command

Input: the first run's complete receipt.json and the identical original head-summary.csv. Exactly70 fixed records; no new valuation is taken beyond the existing s. For c=0,1,2,3,4 and every surviving source m, filter the original strict windows x^665<2^(c+2)*m^665, x>=m by the stated predicates. Report source rejections by reason (overlaps allowed), surviving source list, anchor cardinalities, maximizing windows and exact capacities. Translate them into bounds on proper visits only by subtracting the included source. Never add nested restrictions as independent costs.

Command: python -I -S verify_placement.py --input receipt.json --output placement-receipt.json
Limits: wall30s, CPU25s, virtual memory384MiB, output<=2MiB. At most350 source/depth windows,4900 source/candidate pairs per depth, and their exact integer power comparisons. No Collatz updates. No loops over a new numerical interval. No further head extension if the test is null. One implementation-correction rerun at most, preserving any failure.

## Outcomes and evidence

A sharpened global maximum changes only the already licensed shallow placement counts, not whether a visit is forced. A null maximum is retained even if many individual candidates disappear. Pruning possible source minima is not permission to delete those values from arbitrary cycle-phase carriers; each anchor deletion must pay its stated global-minimum/phase premise. Preserve input/code hashes, all compact results, runtime and exit status; independent semantic review remains separate.

Status: PREREGISTERED, not executed at publication.
