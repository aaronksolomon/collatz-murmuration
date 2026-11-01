# JASPER2/04 — bounded fixed-control preregistration

Date: 2026-10-31, America/Los_Angeles. This record is published before execution.
Authority: actual maintainer resume under the SR02 19:11:55 global-balance board wave and existing bounded-code contract. No census, installations, external compute, paid jobs or formal checker.

## Exact domain and question

One fixed row n=10456, u=6597, z=3859. Exactly THREE constructed native paths, not a scan of roots or words:

1. The already adopted rational-control word W=(1110)^1369(10)^2490. Compute its exact rho, D=2^n-3^u and reduced fixed root P/q. For each K in the fixed list [1,2], set N=Kn, M=2^8*135 and Q=2^N*M. Let r be the least nonnegative residue P*q^{-1} modulo Q, and start at x=r+Q. There are exactly two such constructed starts. No alternative start is tried.
2. The single word 1^u0^z. Choose t0 as the least nonnegative solution modulo 3*2^(z+2) to t=0 mod3 and 3^u*t=1+3*2^z mod2^(z+2); set t=t0+3*2^(z+2) and x=2^u*t-1. This is the third start.

For the first two paths verify native execution of the declared repeated word, exact row counts, positivity/three-unit states, all phase residues modulo M matching the same rational periodic profile, strict endpoint descent, and the exact exponential correction E=2^N*x_N/(3^(Ku)*x_0)-1 satisfying 0<E<2^(-n). Verify the exact agreement-clock prediction h=v2(q*x_0-P): the first mismatch with the infinitely repeated word is at index h. A hard maximum h<=N+64 is imposed for these fixed controls; if it fails, preserve failure without extending the horizon. The proof of the general clock is analytic, not inferred from these examples.

For the third path verify the native all-odd/all-even word, exact odd and even run lengths, three-unit admission, endpoint residue 3 mod4, full-period first coefficient contraction, and 604/605<x_n/x_0<1. No exact return is expected or claimed.

Fixed scalar checks also verify 605*D<2^n, 960407<605*2^11, 68052<605*2^7, and the rational control's known interval 605<P/q<68052 with q>1. These support the claimed bounded-height mismatch corollaries, not a new target exclusion.

## Execution and limits

Command: `python verify_balance.py` from this matching files directory.
Python standard library, exact integers only, one execution; 30 CPU seconds, 256 MiB address-space limit, 45 seconds outer wall-time limit. No subprocess/network calls by the checker. Three fixed paths, at most 41954 native updates in total (the two N+65 clock limits plus n). No random seeds or adaptive expansion.

## Preserved evidence and adverse outcomes

Preserve executable and compact JSON receipt. Exact inputs are specified above and reconstructed by the saved executable; the receipt records integer bit lengths and length-framed SHA-256 fingerprints of exact starts/endpoints and state streams, rather than dumping tens of thousands of enormous integers. Hashes identify evidence; they are not proof of the analytic claims. Preserve any failing predicate/error and halt affected claims. No retry on a different root, longer horizon or changed modulus is authorized by this run.

PASS means only that the three fixed controls and named scalar checks match the candidate formulas. It does not certify general theorems, independent review, target coverage, canonical adoption or external novelty. Failure means the smallest failing claim must be corrected in append-only successor material; no larger campaign follows automatically.

## Outcome

Pending execution. Any outcome is appended without deleting the preregistration.
