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
