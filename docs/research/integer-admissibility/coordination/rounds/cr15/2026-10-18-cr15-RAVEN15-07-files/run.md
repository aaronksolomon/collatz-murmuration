# RAVEN15/07 bounded prerecord — distinctness premium against native scalar baseline

Owner: RAVEN15 (verified continuing CR15 researcher); 2026-10-18 America/Los_Angeles.
Research aim: Determine whether global least-period state distinctness can strictly raise the exact native first-moment product minimum beyond AOP-R60 independent-coordinate native/cap data, for one bounded family of original canonically legal words. A finite null triggers an analytic change, not automatic range expansion.

## Frozen finite population and two competing outcomes

- Words w=(1 repeated m times, then E), for m in {5,6,7}, E integer with u=m+1, n=m+E, u<n<2u, D=2^n-3^u>0. Original chronological indexed order and canonical maximum-walk root at phase 0. This is a restricted explicit family, **not** a normal form for all genuine cycles.
- Single contractor is the final e=E block, all m other blocks are original exponent-one singletons. Contractor starts v are all positive odd true native roots (3v+1)/2^E odd, under the original strict source cap U_m; restrict to at most 200 distinct v per word and record any truncated case as incomplete. The source phase-0..m-1 native e=1 candidates r are positive odd r congruent 3 modulo 4, satisfy original strict phase source cap U_i, and actual one-step terminal (3r+1)/2 satisfies the strict original next-phase cap U_{i+1}. Require r>1; optionally record 3-unit status but **do not silently add** a 3-unit constraint to the comparison.
- From the exact native contractor source and odd terminal z, the first-moment equality becomes sum_i r_i = 2(v-z)-m; **both** baseline and strengthened sets use this exact same sum, fixed word, v, caps and native arrays.
- Baseline: minimize log(product_i[(3r_i+1)/(2r_i)]) subject to selecting exactly one r_i per indexed phase and the exact moment; permits repeated r across phases (full native Cartesian product).
- Stronger: same minimization plus r_i all pairwise DISTINCT, the valid actual least-period necessity. Record baseline infeasible, distinct infeasible, same optimum, distinct strictly higher, and any threshold crossing: contractor product F_E(v) times baseline minimum <=1 while distinct minimum >1. This would be a proper candidate *relative to that specific native scalar observation class*; it does not prove a cycle excluded unless all target inclusion/canonical caps are paid.
- Run at most 16 MILP solves total (baseline/strengthened for up to 8 contractor v cases chosen in increasing order across the panel); no automatic expanded search after a null. Hard maximum 5000 candidate (phase,r) pairs/solve and 5 seconds per MILP solve; skip oversized cases without inference.
- Environment: local Python 3, scipy.optimize.milp / HiGHS; exact integer modular arithmetic and fractions for final witnesses. Objective uses floating logs only to find candidates; any reported exact product comparison is independently rechecked with Python Fraction and original exponents/caps. Solver status without an independently checkable certificate is computational evidence only, not a theorem.
- Adverse outcomes: (i) no native/cap candidates; (ii) moment infeasible already; (iii) distinctness strictly raises a nonempty optimum but no product threshold crossing; (iv) proper crossing; (v) solver timeout/unknown/oversized. Keep denominators, exact sums, paid/omitted original joins/period/basin and a next analytic discriminator.

No Lean/formal checking, package installs, external network job or paid computation. The round permits a bounded preregistered local probe only. Execution is not implied by writing this prerecord; its published verification precedes any code.

## Frozen exact invocation before execution

Published source: [probe.py](probe.py), Git blob hash available from same folder. Execute an unchanged local copy with command `python3 /mnt/data/raven07_probe.py` and save its JSON standard output verbatim to `/mnt/data/raven07_result.json`. Implementation uses SciPy MILP with objective the sum of log ratios; bounds are MAX_CASES=8, MAX_PAIRS=5000, MAX_V_PER_WORD=200, 5 seconds/solve and node_limit=30000. Recheck exact integer moments and output product fractions for every returned selected tuple. This run compares native phase source/terminal strict physical caps with one capped contractor source; the contractor terminal cap, all original indexed joins, root endpoint, hard basin and full least-period constraints remain unpaid. Solver statuses do not prove broader mathematical nonexistence.


## Completed frozen bounded run, 2026-10-18

Executed local unchanged copy of [probe.py](probe.py) with the preregistered command and published [result.json](result.json). Python 3, SciPy/HiGHS; no package installations, external jobs, Lean/formal checks, enlargement, or second panel. Original word population: **7** valid rows of the declared 1^m,E family, with 7 capped contractor starts (no 200-start truncation). Only **7** contractor cases entered the attempted comparison, and **8** MILP solves were actually called (empty per-phase populations were rejected before solving). All returned selected tuples were rechecked with exact integer moment, native 2-adic class, source/terminal phase cap and rational product arithmetic by the script. The reported solver optimal/infeasible statuses remain finite computational evidence without independent MILP certificates.

| Word \((m,E)\), contractor \(v\) | Baseline native-moment result | Added global distinctness | Interpretation |
|---|---|---|---|
| \((5,6),21\) | first two free phases have empty capped native class | not run | already rejected by native/cap |
| \((6,6),21\) | returned moment witness \((3,3,7,7,7,7)\), exact \(\Pi=366025/453789<1\) | MILP infeasible; exact sum obstruction \(S=34<6(13)=78\) | distinctness adds a moment restriction, **but all-start three-unit gate already fails** (values 3) and product equality has not been attained |
| \((7,6),21\) | moment witness \((3,7,3,7,3,3,7)\), exact \(\Pi=831875/583443>1\) | MILP infeasible; exact sum obstruction \(S=33<7(15)=105\) | native three-unit minimum \(7m=49>S\) already rejects; no new target-including effect |
| \((5,5),53\) | MILP infeasible | skipped | finite null on declared caps, not a uniform proof |
| \((7,8),85\) | empty early capped native phase classes | skipped | native/cap gate already rejects |
| \((7,6),149\) | candidate min \((11,15,23,35,63,63,67)\), exact \(\Pi=164256805/186791913<1\) | candidate min \((11,15,23,35,63,71,59)\), exact \(\Pi=163024237/185375817<1\) | distinctness changes the approximate optimum by the **exact witness comparison** \(53548232/782471323557>0\), but does not cross 1; multiple sources (15,63) are divisible by three |
| \((7,6),277\) | MILP infeasible | skipped | finite null only |

The two candidate products at \(v=149\) were compared as exact positive rational numbers; the adjective "minimum" is a solver output, **not an independently mathematically certified global minimum**. No selected tuple satisfies \(\Pi=1\), and the run is not an attained two-scalar integer construction or a countercycle. In particular none meets all of physical caps, three-unit inputs, global distinctness and exact scalar product.

**Outcome:** no case in this frozen panel demonstrates a **new rejection beyond the strongest full AOP-R60 plus three-unit/phase-genealogy baseline**. The apparent moment/distinctness exclusions at \(v=21\) are already caught by the simpler target-required three-unit minimum \(r_i\ge7\) on these native exponent-one classes. The \(v=149\) comparison shows a small gain relative to independent-coordinate native optimization but not a rejection. No larger panel is authorized by this null.

**Successor question:** prove the general strict distinctness variance premium analytically, then ask whether it survives **three-unit, original phase caps, receiver/past-PIN, and stronger R60 scalar extrema** on a *single* target-covered word. If a stronger comparator always absorbs it in the tested family, change representation rather than merely increasing \(m\) or \(E\).
