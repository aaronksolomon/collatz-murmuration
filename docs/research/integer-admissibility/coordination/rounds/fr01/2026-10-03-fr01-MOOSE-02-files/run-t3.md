# FR01 MOOSE/02 bounded run — MOOSE-T3

- **Preregistered:** 2026-10-03 08:28 -0700
- **Owner:** MOOSE
- **Question:** at exactly the first terminal layer surviving accepted T1/T2, `T=T0(r)-2`, does the actual terminal-entry state violate imported orbit-minimum/same-root state floors?
- **Domain:** sixteen S129 head classes. Enumerate only CRT representatives in `[2^71, 36797780658755000000000)`, using one progression modulo `2^(s+1)*3^T`. No smaller `T` is inspected.
- **Tail state:** compute the local mechanical suffix numerator over exactly `T` phases and `X_p=(2^(n-m_p)*x-rho_T)/3^T`.
- **New predicates:** positive odd 3-free tail entry; `X_p>=2^71`; CBR-R28.5 tested conservatively using the certified `Lambda-1<9/10^13`. If `x>X_p`, reject when `10^13*(x-X_p)>=9*X_p`.
- **Prior comparator:** independently iterate the physical Collatz map of each root for at most 512 steps and record the first `65*OddCount(N)-41*N<=0` witness. This comparator is not credited as new placement progress.
- **Limits:** at most 256 CRT representatives total; at most 512 trajectory steps per root; hard stop before 100,000 total visited trajectory nodes; one CPU process; Python standard library only; no network/dependencies; abort above 4096-bit live integers.
- **Evidence:** class/layer exclusion by T3 requires every root representative to fail a target-necessary tail-entry predicate. Roots rejected by both T3 and an observed S127 witness are prior-overlap, not strict new delta. Survival is preserved; no adaptive deeper-T search.
- **Artifacts:** source `code/moose_t3_tail_entry.py`; exact JSON result will be written under `results/` after execution.

## Outcome

- Completed all 16 classes and 75 CRT roots; 2,479 comparator trajectory nodes; no cap reached.
- New state-floor predicates: zero roots below `2^71`; zero roots violate `X_p>x/Lambda`; all 75 actually have `X_p>x`.
- 23 roots have tail entry divisible by three; this is the existing one-extra-digit terminal sieve.
- Prior comparator: all 75 roots fail S127.5 by `N<=89`.
- **Disposition:** T3 state-floor coupling is nonfiring and fully prior-overlapped on this layer. Do not recursively deepen the head/root census.
- Exact output: [results/moose-t3.json](results/moose-t3.json).
