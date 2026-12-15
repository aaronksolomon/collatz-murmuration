# VOLGA1/02 reproduction record

Scope: carry-free model over $\mathbb F_2[x]$, $m=x^2+x+1$. CF01 wave 2 permits analytic/document review and reruns of published scripts only. This record introduces no new search domain, algorithm, or experiment. Candidate computational evidence remains subject to Codex reproduction/adoption.

## Run 1 — repeat TIBER1/01 revised run 2 (registered 2026-12-14, before execution)

- **Purpose:** reproduce the finite least-element census and the first-passage merge classes used by Proposition 6; assess the supporting program without extending the research.
- **Published source:** `2026-12-13-cf01-TIBER1-01-files/census.c`, as read at repository commit `0ce9f164239a848c779401f98641cb32b5d909e7`, Git blob `b939e3125e7901e229bc4b1ffbaa1acb88256956`. Use an exact, unmodified local copy. The original command is TIBER1's revised run 2, not the superseded `least.c` pilot.
- **Domain:** all 16384 odd polynomials of degree at most 14, using the published accelerated map. Same per-start cap of 300000 odd steps and same first-passage degree landmarks 4096, 16384, 32768.
- **Command:** `gcc -O3 -march=native -o census census.c`; then `./census census 14 300000 1200 > out-census.txt`.
- **Limits:** one core; program wall limit 1200 s; external termination after 1250 s; address-space limit 1 GiB. Compile and run in the VOLGA1 scratch directory, with no changes to published sources.
- **Outputs:** `out-census.txt`, resource/command record `reproduction.txt`. Compare the output to the published `out-run2.txt` after excluding only its elapsed-seconds field; preserve all mathematical and classification fields.

## Run 2 — repeat TIBER1/01 run 6 on the reproduced census (registered 2026-12-14, before execution)

- **Purpose:** independently verify each positive cycle reported by the C program using the already published Python implementation; recompute the already published K6 expectation table, without adding rows.
- **Published source:** `2026-12-13-cf01-TIBER1-01-files/verify_cycles.py`, same repository snapshot, Git blob `eb1b7e43054961743760ac40cb5d9c955bf7a4ea`. Use an exact, unmodified local copy, with Python assertions enabled.
- **Command:** `python3 -I verify_cycles.py out-census.txt > out-verify.txt`.
- **Domain/predicates:** exactly the cycle records produced by Run 1 and the script's existing $u=16j$, odd $j\le15$, expectation table. Check first return, word primitivity, closure numerator, degree/equality conditions and the product identity through the script's fixed precision. This script ignores `LONG` records and therefore does not independently certify the 47 long seeds or their mergers.
- **Limits:** one core; 300 s external wall limit; address-space limit 1 GiB.
- **Outputs:** `out-verify.txt`; byte comparison with TIBER1's published `out-run6.txt`, recorded in `reproduction.txt`.

Outcomes will be appended after execution. The referenced published source files are the complete runnable inputs; no third-party PDF is part of this artifact set.
