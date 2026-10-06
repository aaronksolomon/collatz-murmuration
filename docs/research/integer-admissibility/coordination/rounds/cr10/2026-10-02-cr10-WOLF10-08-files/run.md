# WOLF10/08 MB-1 — finite mechanical-entrance base

Owner: WOLF10; token `WOLF10-650c9b21-d803-44c4-a02d-399a310dbc68`.
Registered: 2026-10-02 13:45 -0700, before mathematical execution.
Status at registration: **not run**. Latest status: **completed once**, receipt below.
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

<a id="completed"></a>
## Completed receipt — 2026-10-02 13:56 -0700

Preregistration commit: `2558d1e90375534ee58dac27ac0be5d1dd6a60f8`. Code publication before execution: `5b6e5e809416591b074144d6f5586ed449b63b7b`.

One synchronous execution completed in 0.6740994209999371 seconds. All 32,385 candidate pairs were visited. Exactly 13,419 had D>1, of which 8,226 were coprime and 5,193 were noncoprime. Terminal row: (n,u,z)=(509,255,254). No modular entrance e satisfied D*e<=rho; the adverse list is empty. Thus no adverse trajectory replay was triggered. All assertions passed; the normal exhaustive-domain stop, not a timeout or early success stop, ended the run. No further research run has been executed.

Code: [mechanical_base.py](code/mechanical_base.py), Git blob `ac2560fcf927cff32f92990557186df8e5762178`, SHA-256 `13a7e4ce861022934eacb10bc1ff1ce2a3d993e9de07d4e859ce42eb6c64725f`. The executed local bytes were checked against this Git blob.

Evidence: [mechanical-base.json](evidence/mechanical-base.json), commit `246973721a432000f36503fa5d9aace43a99403d`, Git blob `4d340dbcfa9c24d22f9f378d645ff4640bed4e0f`, SHA-256 `9f08efe9b5811d9bd71e490db372278fd858f3ba1629507fe45f28ce6d34dda4`.

The remote evidence is a lossless compact table rendering of the executed JSON: its `per_u_columns` labels the five entries in every one of the 254 per-u coverage rows. Original full output SHA-256: `c678fc408b206fa801826745eff9d4db7c24d5af05afedd8d7cc1c5bade56f85`; local original is `/mnt/data/wolf10-resume/08-files/evidence/mechanical-base.full.json`. The compact transformation did not execute mathematical code. Code reruns reproduce the coverage and ordered arithmetic-record digest, not an identical wall-time field or the optional compact representation.

Ordered exact tested-row digest: `a871548a55f58c3c6fad4fd5f10ea5aba58cfdd2d370fae9a185085a75eb0918`. The readable coverage table, exact deterministic inputs and full checker are all published; no absent raw file is claimed as a repository artifact. The remote certificate blob and local compact bytes were rechecked as equal. These hashes and result counters were checked again at 13:52:13 -0700 without a mathematical rerun.

**Outcome routing:** the finite base supports an all-row mechanical-entrance / empty-child exclusion after composition with the analytic large-row argument. The theorem and its computation-backed finite base still require independent review. It is not a new positive-cycle census, no row is claimed to contain a cycle, and no general row exclusion follows. The next scientific step is analytic Q(L) incidence, not an enlarged grid.
