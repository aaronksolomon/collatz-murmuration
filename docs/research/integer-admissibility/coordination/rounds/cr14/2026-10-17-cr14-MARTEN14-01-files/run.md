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


## Actual completed run 2 — seven original components, all anchored orders

**Executed 2026-10-17 (America/Los_Angeles):** Python3.13.5,
Git source blob \`35cb5f2fb5ad63da7d1840637e8ebda44e5bb111\`,
local executed source SHA-256
\`aa5c0c429ea3c17c9876192075a4820e527a67d89938897a688a4e3d61ddcfdd\`.
Direct ordinary-integer replay, exit0. Exactly 720 scored
assignments and 19,467 checked odd transitions including 27
original control, all scalar/native asserted. Script body 0.022805
seconds. Full local output \`/mnt/data/marten14/seams720.json\`
size 119,186 bytes, SHA-256
\`d4872430b605426e59b8443aeeeb8972eaacb320eeec4a2722a8d177def60f5a\`.
Its [tracked complete-category summary](seams720-summary.json)
records all six join/legality/cap categories and the four exactly
cap-admitted rooted word orders. Canonical legal 175/720,
canonical cap 4/720 (all 20 joins), zero cap-admitted 21-join
or 22-join cases; 29 legal (but uncapped) 21-join removal controls.
No source, run or word change occurred during execution.
Total scored runs 1+2: 744; total checked odd transitions:
20,142. Harmless Python bootstrap stderr warmup occurred
before script, with successful return code and asserted results.
All empirical statements are author-only until independent replay.

## Bounded run 3 prerecord — split C at an observed 21-join cap failure

**Declared and recorded before execution.** The 720 family has
29 legal 21-join but no cap-accepted repair. Example
\`AGBCDEF\` first cap failure occurs at phase 10, within
original C=(7,..,15). Change the edit class **only** by splitting
that path at the failure boundary into C1=(7,8),
C2=(9,..,15), preserving all immutable native
(exponent,source,terminal) triples and exact scalar inventories.
With A=(0,1) first and seven components
B,C1,C2,D,E,F,G freely ordered, check EXACTLY 7!=5,040
candidate rooted words once; original baseline remains control.
No new source optimization, no deletion of original data,
no padding, no all-word/cycle claim.

Predictions/falsifiers: baseline 20-join cap pass must replay,
and every candidate's join count must equal
19 (true internal joins) plus three indicators for contiguous
A->G, F->B, C1->C2. Some orders may make 21 or 22 indexed
joins; if at least one makes 21+ with strict canonical legality
and caps, publish its full rooted word/states, exact joins,
physical costs and missing target gates and compare against
7-component impossibility. If zero 21+ cap survives, report
first failing phase and a precise delimited no-go for this
split architecture, and move on rather than more blind
permutation growth.

[Source to execute](marten_q27_split_c.py), planned command
\`python3 marten_q27_split_c.py split5040.json\`. No installations,
network, Lean, external/paid tools. Python3 standard library
and imported *unchanged* \`marten_q27_paths.py\`.
This run ceiling: at most 5,040 scored + 1 control,
136,107 ordinary odd transitions,
state bits <=512, word sum43 <=4096, 15sec script wall,
64MiB memory, output <=1MiB. Across entire MARTEN14
CPR1/24 activation including runs1–2, max ~5,785 scored,
<157,000 checked odd transitions, <5min; global per-agent
ceilings unchanged. Record counts, distinct cap-admitted
exact witnesses, all strongest joins, first failure, and
SHA-256 of output. Checkpoint each completed candidate.
Stop on any invariant failure; no adaptive enlargement.


## Run 3 attempt 1 — resource-limited failure before evidence output

The original preregistered source
[marten_q27_split_c.py](marten_q27_split_c.py), Git blob
\`ac9902c873e663b421f01305ca3084a72a978bfa\`,
matched the executed local Git blob hash. Python3.13.5, command
\`ulimit -v 65536; timeout 15s python3 marten_q27_split_c.py split5040.json\`
failed with \`MemoryError\` while \`json.dumps(result, sort_keys=True,
indent=2)\` serialized the accumulated 5,040 records, **after** all
candidate loops. It returned exit code 1, no durable result file
was created, and no success counts from the failed attempt are
adopted as run outcomes. Conservatively charge all 5,040
candidate checks and 136,107 odd transitions inclusive control
against the CPR1/24 aggregate allowance. The source did not
fail a mathematical invariant; this is an engineering/runtime
failure, not evidence for or against a repair witness.
The 64-MiB ceiling, 15-s timeout and original 5,040-item
scientific selection remain unchanged for the retry.

### Correction and prerecord before run 3 attempt 2

Do not mutate the executed source. A corrected successor
[marten_q27_split_c_v2.py](marten_q27_split_c_v2.py)
streams a compact one-line result for **each** completed original
candidate immediately to a small JSONL journal
\`split5040.json.journal.jsonl\`, flushing after each row.
It keeps in memory only six-category counters and bounded
high-join/cap witness lists (at most 12 each); the final output
\`split5040.json\` contains only summary and selected exact
full source/word witnesses, not 5,040 large Python dicts.
Exact same 7! selections, original source states, numerical
predicates, native valuations, baseline control and cap rule.
Before execution verify *both* corrected and imported source
Git blobs. No new candidate or domain is added and no previous
false conclusion is retained.

Run \`ulimit -v 65536; timeout 15s python3
marten_q27_split_c_v2.py split5040.json\`, same 64-MiB
RAM, 15s wall, <=1MiB **combined** JSON+JSONL and 512-bit
states. Conservatively cumulative through attempt2:
744 earlier successes + 5,040 aborted + 5,040 retry
= 10,824 scored; 20,142 earlier transitions + 136,107
aborted + 136,107 retry = 292,356 checked odd
transitions. All remain below standing 5min/1m/2m/1GiB
limits. If any journal/output exceeds the cap or the
script exits nonzero, preserve status as failure,
not as a valid finite certificate. The retained journal
makes future interruption/counter reporting explicit.
