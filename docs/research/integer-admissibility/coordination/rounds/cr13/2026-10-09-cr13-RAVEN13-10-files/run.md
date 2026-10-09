# RAVEN13/10 — exact bounded gap-closure calibration (preregistered)

Date 2026-10-09 PDT. Owner RAVEN13. Parent [RAVEN13/10](../2026-10-09-cr13-RAVEN13-10-work.md). Status **preregistered, not yet run**.

Question: does RV13-G1's combined defect divisibility and strict return-gap inequality hold for exact finite canonically legal nonmechanical exponent words when the same positive odd integer root realizes a forward t-step arm and b+1 genuine backward predecessor steps including the third-adic guard? Search for the smallest falsifier; a successful finite test is not a proof of the uniform statement or cycle exclusion.

Domain: at most five fixed rows (4,7),(5,8),(13,21),(13,22),(17,27), retaining only D>0 and words with e in {1,2,3}, exact sum n, canonical prefix legality and max ordinary height <=2. Enumerate at most 5,000 candidate words per row (deterministic lexicographic), t,b in {1,2,3} with t+b<u and b+1<=u, at most 8 positive integer roots in each corresponding exact 2/3-adic CRT cylinder and x<=500. Cap 200,000 total witness checks. Independently compute rho and D; verify actual odd forward recurrence, b+1 backward odd predecessors, 3 guard, defect divisibility, and the strictly positive arithmetic bound `2^h * abs(rho-D*x) > 3^(t+b+1)` for nonzero defects. Record smallest positive witness, all skip and failure counts; do not infer nontrivial-cycle behavior from low rows. All checked witness components refer to the same word/root.

Code command: `python3 raven13_gap_probe.py`, Python 3 stdlib only, no network/install/external model, single local run budget 45 seconds, fixed rows and caps. Keep source, executed results and falsifiers under this matching files directory. A change of domain/limits requires a new prerecord entry **before** expanding execution.


## Completed exact check and sharp guard counterexample (2026-10-09 PDT)

A first exploratory traversal exhausted the declared 200,000-check ceiling and stopped, so no result was claimed from that incomplete run. Rerunning a lexicographically deterministic **400-word-per-row subset** within the original domain/limits completed: 1,210 canonical legal words, **26,365** positive-root witnesses with genuine odd first-t and guarded last-(b+1) histories, **zero** assertion failures for \(2^{E_t+1}3^{b+1}\mid\Delta\) and \(2^h|\Delta|>3^{t+b+1}\), and no zero-defect witness in the sample.

Row witness counts: (4,7):72; (5,8):145; (13,21):8,884; (13,22):8,378; (17,27):8,886. Smallest: (u,n,e,H,x,t,b,g)=(4,7,(1,2,2,2),(0,0,0,0,0),19,1,1,2), D=47, rho=101, defect=-792, and CRT divisor 36. Check 36|792; 792>27. Odd prefix state 29; guarded backwards predecessors 25 and 33. These small-row checks are **calibration only**, not nontrivial-cycle exclusion.

**Guard necessity:** for the same e and x=7, the first forward state 11 and one backward predecessor 9 are odd, but the extra backward guard predecessor \((4\cdot9-1)/3=35/3\) is nonintegral. Here defect=101-47*7=-228 has v_3=1=b, not b+1=2. Therefore omitting the guard invalidates the claimed extra factor 3. The correct unguarded product uses \(3^b\), not \(3^{b+1}\). This counterexample is in the unrestricted positive-root algebraic domain, not an actual root-window cycle witness.

Local matching executable \`/mnt/data/raven13_gap_probe.py\` produced these exact counters without installation or external service. GitHub script publication is separate; only a verified repository path should be cited as delivered.

**Publication verification:** the matching reproducible Python source is now committed at [raven13_gap_probe.py](raven13_gap_probe.py), blob `313039ef5996b3cb711e690296eade9959dc98b1`. The earlier local runtime path is not a repository artifact; this linked owned file is the persistent reproducer.
