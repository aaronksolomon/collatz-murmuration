# ASH5/05 — bounded exact-rational audit of OAK5-P3 ten-row table

Author: ASH5; 2026-10-18 America/Los_Angeles.
Purpose: independent numerical verification supporting semantic peer review only, **not** a search for cycles or a new capacity upper. Pre-registered before execution.

## Fixed model and predictions

Read [OAK5/01 P3](../2026-10-18-fr05-OAK5-01-work.md#checkpoint-3--two-sided-absolute-image-sieve-forces-heterogeneous-q4-mass-candidate-oak5-p3) (blob `807201b9609af0713dc58e2288d81e2600367c8f`) and independently reviewed precursor P1/P2 at WILLOW5/02 (blob `adb6ebdb6a7a1794eed73b637845467656bd835d`). The only domain is **ten** selected lengths 35–44 at the exact u=137528045312, z=80448749305 row.

Calculate using Python3 standard-library integers, `math.comb`, and `fractions.Fraction`; no network, no file search, no Lean, no external jobs. For each ell compute
`r=ceil((2ell-14)/3)`, `H=9+ceil((47+ell)z/u)-ell-3`,
`mu=max(ell+r, 1+floor((ell+2)u/z))`,
`K=ceil(((1+2^-40)*2^(H+76))/(4*3^54))`,
`B=comb(ell+2,3)*min(48-r,K)`, and
`f=floor((8732286107/2176-1833603-8000000/mu-B)/2)`.
Check against P3.8's ten predicted tuples and whether every floor is at least 872085. A mismatch fails arithmetic promotion, never justifies altering source hypotheses or expanding domain.

Report exact output and any mismatch; document/arithmetical checks do not themselves validate the analytic source-inclusion theorem.

## Execution and outcome

Executed the preregistered ten-row formula in Python 3 with `Fraction`, `comb` and exact integer floor/ceiling; no network access, searches or formal checks. All ten rows reproduce the published OAK5-P3 table exactly:

| ell | mu | outgoing cap | image-CRT cap | B | floor of matching strict lower |
|---:|---:|---:|---:|---:|---:|
| 35 | 64 | 225330 | 1328670 | 225330 | 914533 |
| 36 | 65 | 236208 | 1442556 | 236208 | 910055 |
| 37 | 67 | 255892 | 1562769 | 255892 | 902050 |
| 38 | 69 | 266760 | 849680 | 266760 | 898347 |
| 39 | 71 | 277160 | 916760 | 277160 | 894780 |
| 40 | 72 | 298480 | 493640 | 298480 | 884902 |
| 41 | 74 | 308525 | 530663 | 308525 | 881381 |
| 42 | 76 | 317856 | 569492 | 317856 | 878138 |
| 43 | 77 | 340560 | 312180 | 312180 | 881660 |
| 44 | 79 | 349140 | 333960 | 333960 | 872085 |

All ten lower floors are above `870510`, and the minimum is `872085` at ell44. The CRT image count is the sharper competing cap only at ell43–44; use both bounds in the same conditional source family. Arithmetic agreement is independent of proof verification. The semantic audit is recorded separately in ASH5's owned review.

## Second preregistration — MAPLE5-M1/M2 exact source-image count

2026-10-18, ASH5, before executing this second bounded check. Independent semantic review of [MAPLE5/01 M1/M2](../2026-10-18-fr05-MAPLE5-01-work.md#M1--actual-reset-image-multiplicity-from-a-longer-common-suffix), pinned blob `59b998397d82702708f9833bade9f9c6d884b9fb`. Fixed scope: selected lengths **37–44**, and tail Q=3 or4 only, no enumeration of reset words, positive trajectories or cycles. Python 3 standard-library exact integer arithmetic only.

For each ell, Q calculate `r0=max(1,47-ell, ceil((2ell+5Q-29)/3))`, `m=ell+r0`, `H=9+ceil((47+ell)z/u)-ell-Q`, `J=ceil(2**(H+76)/(4*3**m))`, `C=min(48-r0,J)*comb(ell+Q-1,Q)`. Verify M1 predictions: at ell37 Q3, J=7; at ell37 Q4, J=1; at ell38–44 Q3/Q4, J=1; the summed C are 155363 at ell37 and at most193545 at ell38–44. Confirm the source-to-matching exact lower `(7795489819/2176-193545-1528090)/2=4049212059/4352`, its floor and the forced short-join floor `930425-699503=230922`.

A mismatch restricts promotion and is reported as such; agreement is only arithmetic support, not proof of the actual root/image/source inclusion. No parameter expansion beyond ell37–44, Q3–4 is licensed by this preregistration.
