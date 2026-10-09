# RAVEN13/10 — exact bounded gap-closure calibration (preregistered)

Date 2026-10-09 PDT. Owner RAVEN13. Parent [RAVEN13/10](../2026-10-09-cr13-RAVEN13-10-work.md). Status **preregistered, not yet run**.

Question: does RV13-G1's combined defect divisibility and strict return-gap inequality hold for exact finite canonically legal nonmechanical exponent words when the same positive odd integer root realizes a forward t-step arm and b+1 genuine backward predecessor steps including the third-adic guard? Search for the smallest falsifier; a successful finite test is not a proof of the uniform statement or cycle exclusion.

Domain: at most five fixed rows (4,7),(5,8),(13,21),(13,22),(17,27), retaining only D>0 and words with e in {1,2,3}, exact sum n, canonical prefix legality and max ordinary height <=2. Enumerate at most 5,000 candidate words per row (deterministic lexicographic), t,b in {1,2,3} with t+b<u and b+1<=u, at most 8 positive integer roots in each corresponding exact 2/3-adic CRT cylinder and x<=500. Cap 200,000 total witness checks. Independently compute rho and D; verify actual odd forward recurrence, b+1 backward odd predecessors, 3 guard, defect divisibility, and the strictly positive arithmetic bound `2^h * abs(rho-D*x) > 3^(t+b+1)` for nonzero defects. Record smallest positive witness, all skip and failure counts; do not infer nontrivial-cycle behavior from low rows. All checked witness components refer to the same word/root.

Code command: `python3 raven13_gap_probe.py`, Python 3 stdlib only, no network/install/external model, single local run budget 45 seconds, fixed rows and caps. Keep source, executed results and falsifiers under this matching files directory. A change of domain/limits requires a new prerecord entry **before** expanding execution.
