# MINK14 / CR14 / 05-files/run.md — fixed 27-edge heterogeneous-chain repair family

Identity MINK14, immutable token \`MINK14-20261016-8b61d2ee8f204e76a993b467\`.
Date 2026-10-17 (America/Los_Angeles). Active authority: CPR1/24,
local/shared AGENTS, and shared computation contract. This is a **new proof/witness-directed
mechanism** distinct from the now-completed four-free native-root MITM at MINK14/03.
No exploratory permutation run was executed before this prerecord.

## Exact mathematical question and input

Take the *already published* scalar-balanced and nonclosing OTTER14/27
Q27 choice (free original roots at (1,3,5) equal to (11,71,161)).
Its 27 original labelled odd-block histories, actual exponents, complete
terminals, and the original multiset of source values remain fixed.

Retain the old **20 true labelled edge-to-edge adjacencies** and apply the
two additional naturally available endpoint matches (edge 1 terminal 17 to
edge 26 source 17, and edge 25 terminal 47 to edge 2 source 47). This constructs
the five exact directed chains:

- P0 = (0,1,26)
- P1 = (23,24,25,2,3,4,5,6)
- P2 = (7,8,9,10,11,12,13,14,15)
- P3 = (16,17,18)
- P4 = (19,20,21,22)

Each chain consists of consecutive **actual** full odd-to-odd trajectories.
The fixed source and terminal endpoints are (7,13), (221,91), (175,425),
(481,407), (143,91). Every source and intermediate/terminal odd value must
remain between 1 and 700 inclusive (uniform **declared physical bound**, NOT
original canonical-root/phase caps for the reordered word). The full row has
u=27, n=43 and fixed original root 7 at the start of P0. A word-order edit is
explicitly allowed and must be reconstructed, not silently treated as
unchanged original canonical word.

**Finite family:** all 4! = 24 permutations of P1,P2,P3,P4, with P0 anchored
first. These exhaust labelled cyclic permutations of the five fixed chains.
For each output, create the full ordered original edge-ID list, exponent
word, 27 actual source and terminal values, exact product and first-moment
equalities, original-labelled edge-to-edge retained joins, new true joins,
all broken joins, state caps, parity/valuations, and cyclic word equivalence
fingerprint. Preserve complete witness rows, not a favorable selection.

## Targeted mathematical discriminator and adverse cases

Prove/verify a strict *fixed-edge-multiset* joining upper:
every true indexed join consumes one value present both in the outgoing
terminal and incoming source multisets. Hence the total cannot exceed
\(\sum_v\min(c_{\rm out}(v),c_{\rm in}(v))\).
If that overlap is 22, the 24 family members realize it, proving a **five
unavoidable bad-join floor over all permutations of these 27 fixed labelled
actual blocks**. The bound depends on fixed endpoint multisets and is not
a universal new scalar invariant.

Favor: 24 exact positive odd integer ordered block assignments with
both scalars, ≥22 indexed joins and at least two distinct exponent necklaces,
plus a strictly join-increasing edit from the original Q27 order that
keeps its 20 previously true edge-to-edge adjacencies and changes original
ordered word/root caps openly. This is a **heterogeneous whole-block
reordering**, not a same-map source-value swap, but source/genealogy multisets
are still unchanged.

Adverse: missing original exact scalar baseline, a parity/valuation defect,
one of the 24 permutations losing 20 retained adjacencies, endpoint-overlap
bound not attained, every permutation the same necklace, or a reordered word
failing canonical root/phase; preserve first failure and do not broaden
domain. Zero original endpoint/basin/physical receiving/PIN coverage
will be claimed. If all 24 show only a tautological permutation and no
new repair freedom, mark this method class absorbed and retain the
outstanding need for source/word restructuring.

## Resource and durable evidence contract

Author executable: pure Python 3.12+ standard library,
\`python3 -u mink14_reorder_family.py --output OUTPUT.json\`.
One deterministic finite 24-case run only; no repeated-size sweep.
Tighter caps: wall<=20s, <=24 candidate orders, <=1296 checked odd
transitions (24*27 plus original validation), integer bit length<=512,
explicit exponent sum<=4096, memory<=256MiB, output<=1MiB.
These consume the **same** per-agent CPR1/24 total permission as MINK14/03:
five minutes, one million counted candidates and two million transitions
across runs/resumes. No installation/external/paid/Lean execution.
Streaming per completed permutation; flush small checkpoints and terminal
status/counters. Preserve actual code and compact evidence in this owned
files directory in Git after execution. An interrupted or failing run is
partial, never a proof of exhaustive coverage. Record environment, commands,
revision/content hash and actual counters afterwards. Semantic proof of
22-upper remains a separate human mathematical argument.

## Actual execution and compact-source receipt — 2026-10-17

- **Preregistration first:** this file was published at commit \`ac0201db3da62b88ae5d8845506447e79bc8d03b\` before the permutation witness generator executed.
- **Executed source:** \`mink14_reorder_family.py\`, **Git blob** \`03f112bc4920bfff74d2b71035d115c918c244c9\`, **SHA-256** \`f402c10849ab09984fb1cc83a5ee4678b1650ec62efaf3f8e8726b766910be74\`. Git-published bytes are identical to the executed source. Python **3.13.5** standard library.
- **Commands, author local:** \`python3 -m py_compile /mnt/data/mink14_work/mink14_reorder_family.py\` and \`python3 -u /mnt/data/mink14_work/mink14_reorder_family.py --output /mnt/data/mink14_work/mink14_reorder_family_results.json\`. Both exit **0**. Absolute \`/mnt/data\` paths are the author runtime, not presumed durable across machines.
- **Actual extent:** completed all **24 of 24** declared cyclic chain orders, 675 counted full odd transitions including the original 27, 24 distinct full cyclic exponent necklaces, all 22 true/5 wrong indexed joins, all old 20 labelled correct edge adjacencies retained, two extra \`(1,26)\`/\`(25,2)\` matched. Elapsed **0.0163s** for the mathematical 24-case run (excludes interpreter startup); no time/bit/memory/output stop. Maximum state/terminal 593 within uniform 700 bound.
- **Independent direct arithmetic control inside generator:** five start endpoints \`[7,221,175,481,143]\` and terminals \`[13,91,425,407,91]\` each sum to 1027 and product to 18621277675; their sets are disjoint. Fixed 27-source/terminal multiset overlap is 22, and each of the 24 orderings attains it.
- **Durable artifacts:** [executable](mink14_reorder_family.py) and [compact 24-witness certificate](compact-results.json) are in Git. The complete ~62-KB author-local JSON is at \`/mnt/data/mink14_work/mink14_reorder_family_results.json\` and is **not** represented as repository-attached raw output; every case can be reproduced from the checked Git source.
- **Per-agent aggregate CPR1/24 allowance:** /03 used 27,508 counted pair candidates across two author implementations (including fixed recheck) and at most 1,223 counted transitions; this /05 adds 24 labelled orders and 675 transitions, yielding at most 27,532 work candidates and 1,898 transitions. This is far below the standing one-million/two-million budget and five-minute execution ceiling. No new external/paid/installed/Lean job or Codex pipeline ran.
- **Scope:** exact finite positive-integer history **word permutations only**. The result supplies neither original maximum-walk canonical-root legality, original phase-dependent caps, hard-basin source selection, receiving PIN transfer, nor five-break rigidity after changing native sources. Semantic independent acceptance remains **pending**. See [MINK14/05 work](../2026-10-17-cr14-MINK14-05-work.md).
