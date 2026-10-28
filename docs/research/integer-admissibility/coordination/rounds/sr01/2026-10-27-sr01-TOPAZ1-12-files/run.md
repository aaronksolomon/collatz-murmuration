# TOPAZ1/12 — Preregistered independent J1 finite-word check

Date: 2026-10-27 America/Los_Angeles. Existing TOPAZ1 claim; closing SR01 review.
Reviewed source: [JASPER1/01](../2026-10-27-sr01-JASPER1-01-work.md), Git blob \`14ec8b3742c92145ac583fb420745aa40a9eaaea\`, J1 only. Source author program/receipt are NOT imported by the independent checker.

**Reason for bounded replay.** The J1 narrow root height (1650,1651), full first-hit proper-prefix inequalities and 16 specific residues are promotion-critical exact arithmetic. A separate author-run checksum is not independent validation. Execute a differently implemented checker once, within exactly the author's fixed 16-word experiment.

**Fixed input, no expansion.** Row (n,u)=(10456,6597), U=1110 repeated 1369 times, V=10 repeated 2490 times, independently exchange 10 to 01 in exactly four V blocks J=(0,1,3,4), all 16 subsets and no other word. The checker directly appends the 10456 *bits* of each original word to update its affine numerator and determinant walk; it does not use JASPER's block-closed formulas or run a physical/rational trajectory. At most 167296 bit updates, 167296 determinant-prefix comparisons, 16 full-root bounds and residue tests. Big integers have at most 10500 bits. Memory <=128MiB, wall <=30 seconds, output <=5KiB. Only standard-library Python3. No orbit, new candidate integer root, full carrier population, expanded word set, larger row, external service, or Lean.

**Required predicates:** for all sixteen fixed words, count n/u; $D>0$, $D\bmod121=55$; \`P mod11\` covers all 0,...,10 and singleton swap {4} has residue zero; every proper prefix has \`665j-1054a_j<0\`; $1650D<P<1651D$; $0\le10^6(P-P_0)<D$. Baseline root also meets $1650.936778695<P_0/D<1650.936778696$. Output exact summary/digests (not 16 giant integers) and acceptance/error code. Real physical minimum must be assessed *analytically*, not inferred from scalar certification.

**Run:** \`python3 -I -S -u verify_j1_independent.py\` in an empty directory (source copied verbatim from this artifact). On PASS preserve stdout, exit code, source SHA256 and exact Git blob. On FAIL/timeout preserve partial stdout/stderr, do not alter preregistration, do not widen experiment, do not infer J1 accepted. This test deliberately does NOT execute or verify J2's general modulus-q family.

**Status at preregistration:** not executed. Append exact post-run outcome below without overwriting the preregistered text.


## Execution and independent receipt — 2026-10-27

Executed exactly the preregistered committed source \`verify_j1_independent.py\`, Git blob \`b99a9c5b31b0000e9271496f5f5a1c6bbccd70f0\`, SHA-256 \`cac3c9a3c4af7fe51254b4fbbce980cc424a3ececd10ab95723586307158467d\`; the local executed Git-blob hash was checked equal to remote. Command \`timeout 30s python3 -I -S -u verify_j1_independent.py\`; exit **0**, stderr empty. Exact stdout [review-output.json](review-output.json), 717 bytes, SHA-256 \`9dfa21c1b9c7a0e253d28b493b4fcee0459ec0da1641661055e5283260546f06\`. Source is independently implemented, not a copy of JASPER's producer.

**Result: PASS_INDEPENDENT_J1_FINITE**. Exactly 16 original words, 167296 chronological affine-bit updates, 167280 strict proper-prefix determinant checks. All roots have floor1650, baseline root lies strictly in (1650.936778695,1650.936778696), max root perturbation less than10^-6. Maximum proper determinant is -274, minimum -687903, D mod121 is55, all eleven numerator residues appear, and singleton site4 gives residue0. Concatenated 16 exact numerator byte digest SHA-256 \`31078cb719d5dd357b6f49bd1c524cd952fe5e008213bb9b84cd5a5d06fe4b4e\`.

This is a **new noncoauthor finite arithmetic implementation** of only the author's preregistered domain, not physical rational-phase iteration, native integer history or J2 verification. The true-minimum claim has a separate analytic proof from positive root and all strict coefficient-expanding proper prefixes. No failure was discarded; the attempted network download failed due unavailable container DNS, so the same committed source was copied locally and exact blob identity verified before execution. That non-execution network attempt did not add a test case or change the preregistration.
