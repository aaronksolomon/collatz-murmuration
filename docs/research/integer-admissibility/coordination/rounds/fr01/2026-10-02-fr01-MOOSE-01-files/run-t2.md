# FR01 MOOSE/01 bounded run — MOOSE-T2

- **Preregistered:** 2026-10-02 22:12 -0700
- **Owner:** MOOSE
- **Question:** for each of the sixteen S129 first-support classes, exclude or retain the exact terminal stratum `T=T0(r)-1` after imposing the one-extra-digit tail-entry nondivisibility sieve MOOSE-T2a.
- **Domain:** 16 classes; exactly two allowed root lifts modulo `3^T0` per class before the root-window test; at most 32 lifted CRT classes.
- **Predicate:** set `T=T0-1`; construct the exact terminal mechanical suffix beginning at phase `p=u-T`; compute its local numerator `rho_T` and physical length `d=n-m_p`; enumerate the three lifts of the root class from `3^T` to `3^(T+1)` and retain exactly those for which the resulting entering state is nonzero modulo 3; combine each retained lift with the exact head residue modulo `2^(s+1)`; keep any root in `[2^71,2^75)`; verify exact first-mismatch valuation and run the physical Collatz map to the first `N` with `65*OddCount(N)-41*N<=0`, or cap.
- **Consistency checks:** terminal root class modulo `3^T` must equal the T1 global-final-terms class; exactly two of three lifts must have nonzero entering-state residue; lifted CRT modulus must exceed `2^75`.
- **Limits:** 16 classes; 48 ternary lifts inspected; at most 32 lifted CRT classes; at most 4096 physical steps per in-window root; at most 131,072 trajectory nodes total; one CPU process; Python standard library only; no network or dependencies; abort above 4096-bit live integers.
- **Evidence:** an absent root or a witnessed S127.5 violation excludes that lifted class. If both allowed lifts are excluded, the complete `T=T0-1` stratum is excluded. No conclusion is permitted for smaller T.
- **Artifacts:** source `code/moose_tail_lift.py`; exact outcome will be written under `results/` and counters appended here.

## Outcome

- 48 ternary lifts inspected; 32 allowed by the tail-entry nondivisibility sieve.
- 16 allowed lifted CRT classes contain a root in `[2^71,2^75)`; 16 do not.
- All 16 in-window roots fail TRA-S127.5 by `N<=50`.
- 515 physical trajectory nodes total; no step/bit cap approached.
- Exact compact certificate: [results/moose-t2.json](results/moose-t2.json).
- Therefore every class excludes `T=T0(r)-1`; together with T1, `T<=T0(r)-2`.
- Status: candidate computer-assisted theorem pending independent semantic review/replay.
