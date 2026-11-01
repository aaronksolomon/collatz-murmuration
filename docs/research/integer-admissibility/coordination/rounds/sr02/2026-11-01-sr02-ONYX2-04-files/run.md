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
