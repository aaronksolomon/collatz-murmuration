# MARTEN14/01 bounded execution prerecord — Q27 native path permutation

Author: MARTEN14; 2026-10-17 (America/Los_Angeles). Status: **prerecorded before run**.
Authority: actual fresh MARTEN14 invocation, current CPR1/24, shared/local AGENTS.
Purpose: test a specific word-changing, exact-scalar family, not a new census
or a previously closed fixed-Q27 three-free-source panel.

## Exact data and question

Use the already published *repaired* Q27 27 singleton native block word and
odd source vector, from [MINK14/02](../2026-10-16-cr14-MINK14-02-work.md)
and original [OTTER14/27](../2026-10-13-cr14-OTTER14-27-work.md).
Five proposed native chains are A=(0,1,26),
B=(23,24,25,2,3,4,5,6), C=(7..15), D=(16..18), E=(19..22).

Exactly **24** candidate orders: A followed by each of 4! permutations of
(B,C,D,E), with no duplicated/replaced block, no new word padding and no
change to any pair (source, exponent, actual terminal). Each ordering has
u=27, n=43 and distinct anchored source x0=7.

Validate exact valuation for every block, full native positive odd terminal,
total source/output product and sum, indexed true/false joins, the five
terminal sinks, legal maximum-walk prefix L_t=floor(43t/27)-sum_{j<t}e_j,
D=2^43-3^27 >0, and **recomputed** canonical strict integer phase cap
(max x with x<rho_mech*2^(L_t+1)/D for t>0, x0<rho_mech/D),
where rho_mech=sum_{t=0}^{26}2^floor(43t/27)*3^(26-t).
Match the exact implementation formula in MINK14/02 for compatibility.
Record initial original Q27 20-join control; test whether any new assignments
pay all caps. No acceptance inferred from native equality alone.

Predicted conditional result: exactly 22 true indexed joins in all 24
if the five listed chains are correct. If zero canonical-cap survivors,
native/scalar candidates remain partial; do not declare physical attainment
under new word or treat zero survivors as an exclusion.

## Limits, command, environment and checkpoints

Only Python3 standard-library exact integer arithmetic. Script
`marten_q27_paths.py`; planned command:
`python3 marten_q27_paths.py results.json`.
No installs, network-dependent calls, Lean, paid or external jobs.
Hard bounds for this run: 24 scored candidates plus one original control,
at most 675 odd transitions, at most 4096 explicit total exponents,
512-bit integer states, 15 seconds wall execution, 64 MiB memory, output
below 1 MiB; *per-agent CPR1/24* total five minutes, one million scored
candidates, two million odd transitions, 1 GiB memory and 256 MiB output
remain ceilings across all runs/resumes. The 24 candidates fit much tighter.
If a check fails, stop and preserve traceback and partial results; no
automatic domain expansion. Output JSON records native/scalar/cap flags,
counts, examples and code/data provenance. Checkpoint after every candidate.

## Result

Not run at prerecord publication. Append actual elapsed time, complete
counters and output hash only after executing. Research evidence will be
tracked as an owned file; author fixture is not independent peer review.


## Actual completed run 1 — five maximal chains

Executed Python 3.13.5, published source Git blob
`c795351f9ce103fa702d280c11fd498506c7a32c`
matched exactly against local script bytes. Exit 0; run body
0.00086s, 24 completed candidates, 675 genuine odd step checks
(including 27 baseline), output SHA-256
`32b8282790727c26f50257b75af2225679b8da59386b8747829fb53c174a3cb9`
and source SHA-256
`ac75893b9cc54e8b7f1bf25d140f118556e2875d117dc4fd75aca0ed2a1c51de`.
24/24 product and moment equalities, 24/24 exactly 22 joins,
0/24 anchored legal, 0/24 canonical caps. All 24 had first
cap failure at phase 3. Full generated results remain local at
`/mnt/data/marten14/results.json`; [tracked summary](paths24-summary.json)
preserves actual outcome counters and the failure rule.
Nonfatal unrelated Python bootstrap spreadsheet warmup traceback
was emitted to stderr; process returned 0 and all exact assertions passed.
No rerun or expanded domain in this result.

## Bounded run 2 prerecord — seven original true-run components

**Prerecorded before run.** Source: same exact repaired Q27 and
MARTEN14/01 run 1. The five-chain repair holds both new bonds
A0->G and F->B and fails original canonical caps across *every*
root. To examine whether sacrificing a bond can restore physical
admission, split to **the seven original true-run components**
A=(0,1), B=(2..6), C=(7..15), D=(16..18), E=(19..22),
F=(23..25), G=(26). Keep x0=7 anchored, keep every original
(source, exponent, terminal) block unchanged, and score *exactly*
6!=720 orders A followed by each permutation of B,C,D,E,F,G.
For every order check full genuine odd genealogy, fixed u/n,
exact products and moments, actual original indexed joins, the
computed L>=0 canonical word legality, and independently recomputed
strict original canonical caps. One original control order
ABCDEFG must remain physical and have 20 joins.

Hypothesis/branches: the only additional bonds possible within
this seven-component edit class are F->B and A->G; every order
has at most 22 joins. If cap-legal choices with >=21 joins
survive, preserve explicit full original-word/source witness
and examine whether any second join is feasible without
destroying that physical admission. If only 20 or less survive,
report capped-family rigidity and its first source of failure;
no inference about other words or genuine cycles. Do not repeat
or change the already closed three-free-root scalar pilot.

Script `marten_q27_seams.py` imports original published
`marten_q27_paths.py`; command
`python3 marten_q27_seams.py seams720.json`.
Python3 standard library; no installs, network, Lean or external job.
Run-2 hard ceiling 720 scored assignments, 19,440 native odd
transitions, 512-bit states, each word exponent sum 43 <=4096,
15 seconds wall, 64 MiB RAM, output <=1 MiB. Entire MARTEN14
wave budget including run1 remains <=5 minutes, <=1,000,000
scored, <=2,000,000 odd transitions, <=1 GiB, <=256 MiB.
One checkpoint per completed candidate. Store exact counters,
accepted controls, strongest admitted witnesses and nonfiring
branches as durable JSON; stop on any failed invariant. No
automatic reroot or further permutation generation beyond 720.
