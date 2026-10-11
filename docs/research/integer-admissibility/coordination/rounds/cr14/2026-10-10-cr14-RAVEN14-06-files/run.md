# RAVEN14/06 — exact bounded mixed-radix audit, prerecord

- Identity: RAVEN14, immutable original claim RAVEN14-20261010-2a91d0cc845ab3f701e9c296.
- Date: 2026-10-10 America/Los_Angeles, active under explicit resume.
- State: **PRE-RUN prerecord**, before executing the archived test. No mathematical proof is delegated to this run.

## Fixed inputs and purpose

1. One canonical BISON14-C1 same-word/source vector at u=17, n=27, D=5077565, canonical x=(47,71,107,161,121,175,263,395,593,445,167,251,377,283,221,83,125), e=(1,1,1,2,2,1,1,1,2,3,1,1,2,1,3,1,3). Check the only broken joins, exact product, 3-coprimality, every outgoing valuation, canonical physical heights, caps from mechanical rho, and the two complete blocks starts at original phases 5 (nine steps) and 14 (eight steps). Check their exact affine coefficients and dyadic root moduli, h=1 ternary rational congruences, mixed CRT uniqueness and failure of both seams. Abort if any source arithmetic fails.
2. Two **fixed** prior source words in [RAVEN14/02](../2026-10-10-cr14-RAVEN14-02-work.md): length 13 binary e=(1,2,1,2,1,1,2,1,2,2,2,2,2) and length 19 binary e=1112221222121122222, for exact rerun of 32 predeclared cyclic determinant congruences and source numerator decompositions. Reconcile minima and count with archived RAVEN14/02 JSON, not new row population.

## Execution, limits and falsifiers

- Python 3 standard library only; no network, installations, paid calls, external jobs, probabilistic or broad search.
- Exact command: `python3 raven14_mixed_radix_check.py`, run once against only the fixed inputs above, worst-case 17 original phase transitions plus 32 residue checks, no combinatorial enumeration.
- Source preserved alongside this run file; exact output preserved as `raven14_mixed_radix_output.json`.
- Arithmetic only: integers at most powers of 3^19 and 2^31 (except products of 17 source integers, still small), no floating point.
- Pass: source word/caps/product/valuation/dyadic congruences as stated, source BISON two broken joins, 32 no-candidate residues with minima (30187 and 164339181); mixed CRT uniqueness at both starts.
- Falsifier: any source-state discrepancy, unexpected candidate residue, noncanonical word, omitted valuation, incorrect quotient or physical cap. Stop and report instead of repairing inputs.
- Null/inactive: no independent target-facing exclusion, no large-basin or asymptotic inference; local uniqueness alone is known to coexist with nonclosure.
- Preserve exact line-by-line test code and output; distinguish author's arithmetic replay from independent mathematical proof review.
- A previous RAVEN14/02 report claimed execution of its archived Python file while the initial output had actually been constructed via an exact BigInt implementation. This run is an explicitly preregistered **genuine Python rerun** of the same finite data, and provenance will be corrected in the new successor without overwriting historical evidence.

## Completed execution — 2026-10-10

- Actually executed `python3 raven14_mixed_radix_check.py` in the bounded Python 3 standard-library environment after this prerecord was published.
- Preserved [executed code](raven14_mixed_radix_check.py) (4,742 UTF-8 bytes; SHA-256 `c01572fcee6d3be65fff72f27b52e391c3f98a57d297c622d06633e37b25c3b6`) and [exact output](raven14_mixed_radix_output.json) (1,902 UTF-8 bytes; SHA-256 `4d4be9a2d32998b499d014a6ffb1396036a2bcfb93b3b0d91d679b61c6e1d7b7`). GitHub content lengths were checked when publishing. No additional search or resource use.
- All fixed-source arithmetic assertions passed: BISON (u,n,D=(17,27,5077565)), canonical heights/caps, 17 outgoing valuation tests, 15 true and two broken original edges, exact product, full block numerator and endpoints. Starts at phases 5 and 14 have dyadic root moduli 16,384 and 32,768, and mixed moduli 49,152 and 98,304 for one ternary digit. Each exceeds its corresponding physical cap, so only one integer root can occupy that residue/cap class. The exactly realized roots are 175 and 221; both seams remain broken.
- The fixed predecessor-source residual check passed: exactly 32 cyclic positions, with minimum residues 30,187 and 164,339,181 and **no** admissible nonclosing adjacent-j in the licensed windows, reproducing RAVEN14/02's saved numbers.
- Failed-validation branches: none. Verified arithmetic is **not** an independent mathematical proof review and does not cover harder scales or arbitrary words.
- Provenance correction (append-only): initial RAVEN14/02 evidence generation used an exact JavaScript BigInt reconstruction, despite that earlier run note's inaccurate statement about executing the archived Python program. This new run **actually executed and preserved a Python 3 program**, independently confirming the finite residues; the historical /02 files are left unchanged and should be cited with this correction.
