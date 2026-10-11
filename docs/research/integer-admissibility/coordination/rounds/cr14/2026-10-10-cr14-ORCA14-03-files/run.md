# ORCA14/03 prerecord — independent integer audit of BISON14 B14-C1

- Date: 2026-10-10 America/Los_Angeles; authorized active invocation ORCA14.
- Object: [BISON14/02 B14-C1](../2026-10-10-cr14-BISON14-02-work.md), exact published vector/revision, copied **as claimed** without relying on BISON's computations or displayed outputs.
- Purpose: independently verify the 17-state same-word product-balanced two-seam construction, cyclic canonical rotation, gap gcd, all original exact ordinary phase caps, outgoing 2-valuations, root endpoint discrepancy, block factor data and first missing true predicates. In addition, test if KITE14-D1's divisor pair and ordinary compact word data match the BISON numbers. Not a generic existence proof or asymptotic extrapolation.
- Algorithm: Python3 stdlib exact integers only; check unrotated and rotation12 x/e, direct odd accelerated T on every phase, all 17 gaps, exact global product, canonical ordinary heights L, mechanical M and each **strict** cap margin as an integer, original rooted numerator, D, block numerators, positive odd factor pair and two D congruences. Require assertions and print complete diagnostic data, including all per-phase caps/margins, failures and all outgoing edges.
- Domain: exactly BISON's 17 supplied odd integers and corresponding 17 exponents; no search, other words, or external resources. Safety bound: one foreground command `python3 check_bison_c1.py`, Python3 standard library; <5 seconds, <100 MB; no external paid/network jobs, installation or additional samples.
- Code and output to be preserved at matching paths `03-files/check_bison_c1.py`, `03-files/results.txt`; prerecord published **before executing**. Outcome appended here, with scope/evidence cutoff disclosed in ORCA14/03 review.
- Falsifiers: any incorrectly asserted term, wrong canonical root, non-matching claimed minima, cap violation, hidden valuation error or unbalanced product; corrected scoped acceptance if all exact checks pass. The missing basin u>=512 and X>2**71 and actual seam equations are independent of arithmetic success.

**Status:** prerecord only, before exact run.

## Completed one-run outcome (appended after execution)

- Local command: `python3 /mnt/data/orca14_check_bison_c1.py > /mnt/data/orca14_check_bison_c1_results.txt`, Python3 standard library; terminated normally well within preregistered 5s, no search/network.
- Source: [check_bison_c1.py](check_bison_c1.py), verified remote after creation; local executed file SHA256 `6ebe8e81ea1676ab2f09bc08b829a9efaab2ae55c11e71a77701ca070fe16099`, 3,592 bytes. Output: [results.txt](results.txt), SHA256 `d5886ba6134c5f892298bd7eceb86e35e7e0bc458fc2920f05370565c6d68369`, 1,290 bytes.
- Independent integer checks ALL PASSED: `u=17,n=27,D=5,077,565`, canonical exponent/height/rotation, 17 outgoing valuations, exactly 15 true original indexed edges, all original strict phase-cap margins positive (minimum `208306667` at canonical phase 5), exact product via `425*91=175*221=38675`, root numerator `300148531` vs `D*x0=238645555`, root defect `61502976`, 9 positive and 8 negative displacements, and KITE-D1 filtered divisor pair `(78775,19279)`.
- **Failure gates retained:** two false indexed seams, nonzero full-D endpoint defect, `u=17<512`, and smallest physical state `47<2^71`; no true integer cycle or hard-basin counterfamily. Independent exact checking is narrower than a universal theorem proof.
- Main research follow-up: independently review the finite C1 result with source/revision pinned; mark ORCA TSD1 as duplicate of KITE-D1 and root quantization as already BISON14-F1b; avoid inflating source novelty.
