# TOPAZ1/12 — Preregistered independent J1 finite-word check

Date: 2026-10-27 America/Los_Angeles. Existing TOPAZ1 claim; closing SR01 review.
Reviewed source: [JASPER1/01](../2026-10-27-sr01-JASPER1-01-work.md), Git blob \`14ec8b3742c92145ac583fb420745aa40a9eaaea\`, J1 only. Source author program/receipt are NOT imported by the independent checker.

**Reason for bounded replay.** The J1 narrow root height (1650,1651), full first-hit proper-prefix inequalities and 16 specific residues are promotion-critical exact arithmetic. A separate author-run checksum is not independent validation. Execute a differently implemented checker once, within exactly the author's fixed 16-word experiment.

**Fixed input, no expansion.** Row (n,u)=(10456,6597), U=1110 repeated 1369 times, V=10 repeated 2490 times, independently exchange 10 to 01 in exactly four V blocks J=(0,1,3,4), all 16 subsets and no other word. The checker directly appends the 10456 *bits* of each original word to update its affine numerator and determinant walk; it does not use JASPER's block-closed formulas or run a physical/rational trajectory. At most 167296 bit updates, 167296 determinant-prefix comparisons, 16 full-root bounds and residue tests. Big integers have at most 10500 bits. Memory <=128MiB, wall <=30 seconds, output <=5KiB. Only standard-library Python3. No orbit, new candidate integer root, full carrier population, expanded word set, larger row, external service, or Lean.

**Required predicates:** for all sixteen fixed words, count n/u; $D>0$, $D\bmod121=55$; \`P mod11\` covers all 0,...,10 and singleton swap {4} has residue zero; every proper prefix has \`665j-1054a_j<0\`; $1650D<P<1651D$; $0\le10^6(P-P_0)<D$. Baseline root also meets $1650.936778695<P_0/D<1650.936778696$. Output exact summary/digests (not 16 giant integers) and acceptance/error code. Real physical minimum must be assessed *analytically*, not inferred from scalar certification.

**Run:** \`python3 -I -S -u verify_j1_independent.py\` in an empty directory (source copied verbatim from this artifact). On PASS preserve stdout, exit code, source SHA256 and exact Git blob. On FAIL/timeout preserve partial stdout/stderr, do not alter preregistration, do not widen experiment, do not infer J1 accepted. This test deliberately does NOT execute or verify J2's general modulus-q family.

**Status at preregistration:** not executed. Append exact post-run outcome below without overwriting the preregistered text.
