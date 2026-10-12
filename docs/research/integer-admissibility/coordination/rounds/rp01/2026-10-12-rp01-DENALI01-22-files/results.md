# DENALI01/22 — bounded exact Knight-rank gadget graph and price audit

- **Owner/date:** DENALI01, RP01, 2026-10-12 America/Los_Angeles.
- **Pre-execution preregistration:** [run.md](run.md), commit `b55bd5a4ab7ac730fa152fdeba7f8a5b877ba9da`.
- **Exact executed source:** [rp01_rank_gadget_probe.py](rp01_rank_gadget_probe.py), commit `5fea08185c399e7d2e4f74d7d826c4bbc6f2cacc`. Remote git blob SHA `1f94c50a82e571c518cf84ed4a5a7fcb2524247c` independently matched the local source Git-blob hash byte-for-byte.
- **Command/environment:** `python3 /mnt/data/rp01_rank_gadget_probe.py`, Python 3.13, Linux, Python standard library; Decimal precision 70 for upper-convergent selection, exact arbitrary-precision integers for weights, source and inequalities. No external jobs, installations, paid resources or Lean.
- **Numerical scope:** At most eight reduced upper convergents of `log_2 3`, `5<=u<=5000` and IA strip `u/2<z<2u/3`. Exactly **three** rows qualified: (n,u,z)=(8,5,3), (65,41,24), (485,306,179).

## Exact per-row outcomes

| (n,u,z) | C=2z-u | Eligible positive-rank gadgets | Minimum cyclic time distance of eligible centers | Sample nonadjacent-rank gadgets | Max adjacent rank price drop (ppm of price) | Rank path test |
|---|---:|---:|---:|---:|---:|---|
| (8,5,3) | 1 | 0 | n/a | 0 | n/a | Degenerate, no eligible positive rank |
| (65,41,24) | 7 | 6 | 5 | 1 | 24,703 | Not activated: C<=12 |
| (485,306,179) | 52 | 51 | 5 | 13 | 3,105 | Passed: one token slid through 50 adjacent ranks, strictly decreasing cost |

Every **activated** algebraic assertion passed: exact classification of the eligible ranks `1,...,C-1`, consecutive mechanical `11` steps, no eligible center temporal distance 1 or 2, disjoint low-top/middle-height-one rank bands, exact integral `d_t=9*omega_t/8`, strict `d(r)>d(r+1)`, and exact `u*(d(r)-d(r+1))<2*d(r)`. The selected nonadjacent-rank gadget bridges have legal endpoint-zero gap words, actual canonical internal signed coefficients equal to `-3`, and rooted loss equal to the *exact sum* of the gadget prices.

For the path check on (485,306,179), `k=1` rank token moved from rank 1 to 51 over 50 allowed adjacent swaps; no selected rank conflict arose, and every swap decreased the rooted loss with the exact bound `u*step_price_change<2*old_price`. This is finite evidence of the **local price/graph mechanism**, not the large-`k=Theta(u)` asymptotic near-cost theorem.

## Failure, correction and interpretation

The **first run** raised `IndexError` when the smallest legal upper convergent (8,5,3) had `C=1` and **no eligible positive rank**. This was a test harness empty-population bug, not a mathematical falsifier. During the same already-preregistered, unchanged row/domain check, the program was corrected to represent the empty center list with `min_cyclic_gap=null`. A potentially unsafe floating calculation in an *auxiliary equality assertion* was also replaced with exact integer rooted loss, before the successful rerun. No row, k, upper bound, outcome criterion or search scope was expanded. The final published executable is exactly the successful source; the unsuccessful first run and its first error are disclosed here.

**Critical scope:** None of these finite examples realizes or tests `D|rho`, high integer entrance prefixes, the proposed larger-density entropy frontier, or a Collatz cycle. The asymptotic graph/pricing and fine-mesh cost theorem require the separate symbolic proof in DENALI01/22 and independent semantic review. The first two row cases do not activate a positive-size rank-path claim. No work runs asynchronously.
