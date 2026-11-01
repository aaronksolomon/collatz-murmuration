# ONYX2/04 — exact inverse unit-return probe, preregistration

Date: 2026-11-01 America/Los_Angeles. Owner: ONYX2. Active authorization: SR02 successor direction02 / closest native return; varying starts, times and rows permitted. State at publication: NOT RUN.

## Named discriminator and fixed domain

Question: can exact inverse targeting attain a miss of one at nontrivial ordinary integer starts, as opposed to merely a small relative residual of an exponentially lifted reference word? Distinguish selected endpoint precision from the closest point on the same path and from the all-time minimum. An exact finite result is not a uniform asymptotic counterfamily.

Solve precisely T^N(X)=X+d, with X>2 integer, d in {-1,+1}, and actual source odd count u, for the THREE preselected positive-detuning pairs (N,u)=(27,17),(35,22),(46,29). No extra rows or error radii may be added on failure. These are inverse affine fibers, not an ambient starting-root or convergence-basin census. Every binary word at those exact signatures is included; selected witnesses are not claimed to represent other words/rows.

For a word W with affine numerator rho(W), D=2^N-3^u, the equation is D X=rho(W)-2^N d. Split at L=floor(N/2), R=N-L. For left/right weights a,b with a+b=u,

rho(W)=3^b rho(left)+2^L rho(right).

Enumerate each half word once. Store right entries by (b,2^L rho(right) mod D), then query for 2^N d-3^b rho(left) mod D. Every integral positive X returned by this equality has the entire prescribed word native: a first wrong branch from an integer creates an uncancellable dyadic denominator, inconsistent with the integer endpoint X+d. Independently replay every candidate with the actual shortcut map and verify exact counts, endpoint and source word.

Maximum half-word leaves: 24,576 + 393,216 + 16,777,216 = 17,195,008; at most 34,390,016 recursion nodes. At most 2^23 right entries simultaneously; at most two signed queries per left leaf. Use exact unsigned/signed 128-bit intermediate arithmetic and verify no overflow against the declared count bounds. Final full-word numerators fit below 2^94, safely inside 128 bits. Right residues/keys and masks fit in 64 bits.

## Native closest-return follow-through

For every distinct positive candidate X>2, replay the selected length N, recording all states, earliest minimizer, exact signed residual, odd count, length, start bit length, exact peak and selected detuning pair. Then continue the same actual orbit until its first repeated state, or a hard per-orbit 100,000-update / 4096-bit state ceiling, with a combined 2,000,000-update ceiling. Include the repeated endpoint. Reaching a repeat exhausts future distinct values, so report the true E_*(X) and earliest attaining time; otherwise record E_L and CENSORED. If a return to X occurs, label EXACT RETURN and do not compute logarithmic precision at E=0. Entering the explicit 1–2 cycle is not returning to X. Preserve complete paths for these selected witnesses (compressed if needed).

## Commands and limits

C++17 standard library only, g++ already available if capability check succeeds; no installation, network, external job or formal check. Compile: g++ -O3 -std=c++17 inverse_unit.cpp -o inverse_unit. Execute: timeout 65s ./inverse_unit, with internal 60-second search ceiling and 512 MiB memory ceiling. Stream and flush per-row JSON events; write complete raw matches and completion counters. Compilation is not a research run. If compiler unavailable, report that block; do not silently substitute an expanded scan.

Python standard library post-verifier: python -u verify_returns.py; 30-second ceiling, 256 MiB, 2,000,000 total native updates, 100,000 per orbit, 4096 state bits, artifacts <=20 MiB. At most 10,000 distinct candidates may be followed; any excess remains an explicit unverified set rather than discarded evidence. Save exact integer paths, counters, cutoff/closure/censoring flags, SHA-256 hashes of code and evidence, and interpreter/compiler versions. Floating logarithms are display-only, never used to establish exact admission, comparison or completeness.

## Outcomes and preservation

PASS inverse enumeration means only the declared finite fibers were completely solved and independently author-replayed; it is not independent semantic review. A native mismatch or overflow halts the affected claim, records the exact witness, and keeps prior output. Timeout preserves partial rows and counters, and no completeness is claimed for that row. No follow-on search, longer horizon, larger height, replacement family or extra solver run is authorized by a null outcome. High finite Q does not disprove Q->0; a true asymptotic claim needs its own analytic family. Source, raw matches, event log and replay receipt are the deliverables beside the owned work file.

## Execution checkpoint and environment-only correction

The single C++ inverse execution completed all three registered signatures in 5.48 seconds under g++14.2.0. It visited exactly 17,195,008 half-word leaves and 34,390,010 recursion nodes and returned respectively 7, 0, 8 positive unit-miss candidates. These are not yet all-time claims at this checkpoint.

The first post-verifier launch (`python -u`, virtual-memory ceiling 256 MiB) timed out at the external 35-second tool boundary before creating native-events.jsonl or emitting its start record. No native updates or output from that launch are evidenced; no live verifier process remained. A five-second diagnostic using `python -S` successfully imported all required standard-library modules under the SAME memory limit. The cause of the original pre-main startup stall is not established.

The correction is solely to disable optional Python site initialization: execute `python -S -u verify_returns.py` with the original 30-second internal, 35-second external, 256 MiB, 2,000,000-update, per-orbit and bit-size limits unchanged. The same inverse matches and same verification code/domain are retained. No inverse search is rerun, no new root or row is added, and no resource ceiling is increased. The C++ evidence is already preserved; the replay result will be appended after actual execution.

## Completed outcome and publication

The corrected launch completed under Python3.13.5 in0.005581 seconds. It used557 native updates for selected-word verification and1091 for complete future exhaustion, **1648 total**. All15 roots have status ALL_TIME_CERTIFIED, E_*=1 and earliest unit-miss time equal to their registered N. Every recorded orbit ends at its first repetition of2 after visiting1. There are **zero censored or exact-return cases** among these15; the inverse-completeness statement is restricted to the three registered (N,u) fibers and d=+/-1.

Published reproducible evidence: [enumerator](inverse_unit.cpp), [replay](verify_returns.py), [search events](inverse-events.jsonl), [all matches](inverse-matches.jsonl), [compact replay receipt](compact-receipt.json), [complete paths](native-paths.json). The compact receipt is a mechanical projection of the original full receipt; plain paths are a JSON reserialization of the saved gzip, not a new orbit run. The complete original receipt, replay event stream and original gzip are additionally retained in the conversation's evidence ZIP. The full raw receipt SHA-256 is `91125a7e79cfb04579a19c1f1133a4866cddaa4f4e2f36985df0f588a9f9e63d`.

Code SHA-256 values:

- inverse_unit.cpp: `1ae774a648dc178cbf7e69c39b8c7f39c49ff3670fd5d76ae91339a9911a13d6`.
- verify_returns.py: `8d2fb6fc62fc04d1149edeeb20fd28ce48d5aafa3cdb9bdaf493f1ecc490a7c4`.

Remote directory Git blob identities were compared with hashes computed from the six local delivered files, including their exact byte lengths; all matched. Those document/hash checks are not additional research runs. A replay must use a new empty directory because the code deliberately refuses to overwrite evidence. Copy the two sources there, compile, run the enumerator, then run `python -S -u verify_returns.py`; retain the registered ceilings. Compare exact mathematical records and decompressed paths; timestamps, gzip headers and durations can differ.

Late source comparison: the nine positive unit misses are already listed in Rozier–Terracol, *Paradoxical behavior in Collatz sequences*, arXiv2502.00948v4, AppendixB. They are reproduced calibration, not new discovered pairs. No external computational basin, conjectural completeness or novelty of the six negative cases is imported. Independent noncoauthor review of this implementation/completeness assembly remains pending; author-native replay is not such review. The experiment is complete and no further search is running.
