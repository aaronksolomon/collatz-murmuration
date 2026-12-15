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

## Outcomes (2026-12-14)

The optional `/usr/bin/time` wrapper was unavailable on an initial launch attempt; neither research program executed in that attempt. The unchanged commands were then run through a standard-library subprocess timer with the registered external timeouts. This changed only resource logging.

- Both local source files matched their published Git blob IDs exactly before execution.
- Run 1 completed in 1.349 s: all 16384 starts covered, 11864 descent outcomes, 1297 returning starts, 3176 preperiodic starts and 47 unresolved starts. No overflow or timeout. All three landmarks give seven classes. The entire output matches the published run 2 after excluding its elapsed-seconds field only.
- Run 2 completed in 0.843 s with assertions enabled. Its output is byte-identical to the published run 6: all 681 listed cycles pass, and the original uniform-expectation table is reproduced.
- Peak child RSS reported by the wrapper: 11008 KiB. Exact environment, commands, comparisons and SHA-256 digests are in [reproduction.txt](reproduction.txt).
- [out-census.txt](out-census.txt) records the complete census; [out-verify.txt](out-verify.txt) records the separate cycle verification. Full passage-state vectors are compared in the C program's memory, not serialized in either output. The Python verifier does not process the unresolved-start records.

No additional domain was searched, no published research program was modified, and no new research computation was performed.
