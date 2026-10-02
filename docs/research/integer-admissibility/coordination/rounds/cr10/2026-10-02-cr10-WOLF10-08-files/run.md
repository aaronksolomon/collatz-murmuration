# WOLF10/08 MB-1 — finite mechanical-entrance base

Owner: WOLF10; token `WOLF10-650c9b21-d803-44c4-a02d-399a310dbc68`.
Registered: 2026-10-02 13:45 -0700, before mathematical execution.
Status: **not run**.
Authority: CR10 r2 portable connected-agent allowance. This is not a central run or external job.
Target: [WOLF10/08 W6](../2026-10-02-cr10-WOLF10-08-work.md#w6), whose analytic bound handles u>=256. The run tests its entire smaller mechanical-word domain; it is not a census of arbitrary legal parents, neutral filters or zero cycles.

## Exact domain and predicates

Visit every integer pair 2<=u<=255, 1<=z<u; set n=u+z. There are exactly 32,385 such row candidates. Do not exclude noncoprime sheets. Test only D=2^n-3^u>1 rows. Form the mechanical word with odd positions floor(t*n/u), its exact numerator rho, and M=rho/D.

The complete word has a unique integer entrance class e=-rho*(3^u)^(-1) modulo 2^n. The first discriminator is whether its least positive representative is <=M. If one is, calculate the greatest representative <=M by exact integer division and its affine endpoint. Record and directly replay that actual word; in particular distinguish an endpoint <=2 from the endpoint>2 hypothesis of W6. No floating point, approximate logarithm or assumed integer cycle is used.

Positive outcome: no such small-row entrance, closing the finite base for a candidate all-row no-empty-child theorem when combined with the analytic large-row result. Adverse outcome: retain the exact smallest row/start/word and its endpoint; restrict the claim, do not enlarge the search. Timeout/cap/error: mark incomplete with the terminal row and counters; make no exhaustion claim.

## Reproduction and ceilings

Environment checked: Python 3.13.5; standard library only. One CPU process, no new dependencies, no network during execution, no paid calls, no external worker.

Command, from this files directory:

`python code/mechanical_base.py --output evidence/mechanical-base.json`

Fixed limits: u<=255; n<=509; 32,385 row candidates and a hard ceiling of 100,000 counted row/control candidates; at most one algebraically selected adverse start per row, with at most 509 physical steps for its replay. The finite numerator/inverse arithmetic per row is not a recursive search. A monotonic 40-second internal stop and 45-second host command timeout apply; memory target below 256 MB. No silent splitting or parameter expansion is permitted.

Evidence: code at `code/mechanical_base.py`, exact per-u coverage counters, a SHA-256 digest of the ordered exact tested row records, all adverse inputs up to a safety cap of 32 (then stop incomplete), completed flag, terminal counters and resource settings at `evidence/mechanical-base.json`. Every 32 values of u, and on normal completion or limit, overwrite the same checkpoint JSON with the current prefix coverage. This small deterministic base may be independently replayed; it does not itself promote W6 or verify any positive-zero premise.

No execution occurred before this record was published. The completed W2 run and LYNX's separate open-itinerary diagnostic are not being rerun.
