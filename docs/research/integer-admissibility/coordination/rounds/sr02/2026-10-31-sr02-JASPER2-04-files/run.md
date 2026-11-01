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

## Outcome 1 — completed author fixed-control check

Preregistration was published in commit **1ab7864cbbdf835b9490b4c1d859406a7abc1e19** before execution. Exactly one run completed under **Python 3.13.5**, within the stated limits, with receipt status **PASS_AUTHOR_FIXED_CONTROLS**. All three constructed paths and all named scalar comparisons passed. Total native updates: **41843**, below the preregistered maximum 41954. Recorded elapsed time: **0.543429 seconds**. No adaptive root, word, modulus or horizon expansion occurred.

| Control | Prescribed steps | Start bit length | First parity mismatch / endpoint outcome |
|---|---:|---:|---|
| K=1 periodic-residue shadow | 10456 | 10472 | First mismatch at zero-based index 10465; periodic residues through the prescribed turn, strict numerical descent. |
| K=2 periodic-residue shadow | 20912 | 20928 | First mismatch at zero-based index 20920; periodic residues through both prescribed turns, strict numerical descent. |
| All-odd/all-even path | 10456 | 10461 | Exactly 6597 odd then 3859 even steps; final state 7 mod12 and relative endpoint ratio strictly between 604/605 and 1. |

The two shadow exponential corrections are strictly between zero and 2^-10456. Every start exceeds the target cap by thousands of bits. These checks illustrate the specified growing-height native countercontrols, not capped integer-cycle survival.

Preserved [checker](verify_balance.py) SHA-256: **d14a4212f04a141845064987a830895777cbbd215f1f069daf506859c668e6e5**.
Preserved [receipt](balance-receipt.json) canonical payload SHA-256: **d33a456c5a1d1e914a9c5c34e712602757e64de651acabc475d59f8e7c09c3ef**.
Receipt file SHA-256: **80285e784cacff1602a69b73e5a1c9f4aa1d7919fe057ea7e8ce31e467b54760**.

Delivery verification compared exact locally executed bytes with the fetched GitHub content-object identifiers. Checker blob **5404ef408614f5ed7955dcc05ae93151e70e4900** and receipt blob **425b0f88f6cbe3f30bed21c348afadf21928b87b** match. The receipt's canonical payload digest was also recomputed and matched. These document-integrity checks are not additional research executions or independent mathematical review.

No independent reproduction of this run or noncoauthor acceptance of the new S/L statements is claimed. The proofs and their remaining review obligation are in [JASPER2/04](../2026-10-31-sr02-JASPER2-04-work.md). No background computation remains.
