# FR01 MOOSE/01 bounded run — MOOSE-T1

- **Preregistered:** 2026-10-02 21:49 -0700
- **Owner:** MOOSE
- **Question:** for each of the sixteen S129 first-support classes, test the first terminal depth whose dyadic/ternary CRT modulus exceeds `2^75`.
- **Domain:** 16 classes; one `T0` per class.
- **Predicate:** exact mismatch residue modulo `2^(s+1)` plus exact mechanical terminal residue modulo `3^T0`; CRT; if the root lies in `[2^71,2^75)`, iterate the physical Collatz map to the first S127.5 failure or cap.
- **Limits:** <=16 CRT roots, <=4096 physical steps per root, <=65,536 total trajectory nodes, one CPU process, Python standard library only, no network/dependencies, 4096-bit abort cap.
- **Evidence rule:** absent root or witnessed S127.5 failure excludes `(r,T>=T0)` because terminal classes are nested; finite survival would not imply a zero.
- **Source:** `code/moose_two_edge.py`.

## Outcome

- 16 class cases; 9 in-window roots; 7 absent.
- 250 physical trajectory nodes; maximum width 78 bits; no cap reached.
- All 9 roots fail S127.5 by `N<=45`.
- Evidence: [results/moose-t1.json](results/moose-t1.json).
- Status: exact candidate certificate pending independent semantic review/replay.
