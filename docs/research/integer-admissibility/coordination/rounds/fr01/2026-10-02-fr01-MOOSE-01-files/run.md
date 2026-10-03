# FR01 MOOSE/01 bounded run — MOOSE-T1

- **Preregistered:** 2026-10-02 21:49 -0700
- **Owner:** MOOSE
- **Question:** for each of the sixteen TRA-S129 first-support classes, does
  the first terminal depth whose dyadic/ternary CRT modulus exceeds (2^{75})
  leave a canonical-root candidate in ([2^{71},2^{75})), and if so does
  that same integer satisfy the necessary TRA-S127.5 slope inequality through
  the declared finite horizon?
- **Mathematical inputs:** exact row
  ((n,u,z)=(217976794617,137528045312,80448749305));
  TRA-S113/S129 at blob
  `918fb722c083ff3e4a97d4611a336587408fc020`;
  PN10 as restricted by PNRV1/01 and the FR01 late intake.
- **Domain:** the 16 necessary first-support indices (rle28) with
  (a_{r-1}=1). For each, one (T_0), the least terminal depth satisfying
  (2^{s+1}3^{T_0}>2^{75}).
- **Predicate:** construct the exact first-mismatch root residue modulo
  (2^{s+1}); construct the mechanical terminal residue modulo (3^{T_0})
  from only the final (T_0) numerator terms; combine by CRT. If an integer
  lies in ([2^{71},2^{75})), verify its first-mismatch valuation and iterate
  the physical Collatz map until the first (N) with
  (65\operatorname{OddCount}(N)-41Nle0), or the step cap.
- **Limits:** at most 16 CRT root candidates; at most 4096 physical steps per
  surviving candidate; at most 65,536 trajectory nodes total; no recursion;
  one CPU process; Python standard library only; no network; no dependencies;
  abort if any live integer exceeds 4096 bits. (T_0) is expected below 64
  and is computed exactly, not assumed.
- **Evidence status:** exact-integer bounded computation. A missing CRT root
  or a witnessed S127.5 violation is a certificate for the declared
  ((r,Tge T_0)) stratum because the terminal classes are nested.
  No finite survival is a zero witness or an exclusion.
- **Artifacts:** source
  `code/moose_two_edge.py`; post-run results will be written under
  `results/` and this file will receive terminal counters/outcome.
