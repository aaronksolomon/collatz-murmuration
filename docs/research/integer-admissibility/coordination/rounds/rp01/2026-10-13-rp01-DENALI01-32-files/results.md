# DENALI01/32 — bounded checks

Preregistered in [run.md](run.md) before execution, commit 028974ba1928855988b38494b9f0d6ab4afaaa34. Executed `python3 rp01_template_count_probe.py` (standard library); the script is archived alongside this report. The two predeclared rows and four deterministic rank selections per row were the only cases tested.

| (n,u,z) | Eligible top ranks | Max eligible footprints for b=8,16,32,64 |
|---|---:|---|
| (65,41,24) | 6 | 2,3,4,6 |
| (485,306,179) | 51 | 2,3,5,8 |

Each eligible original five-symbol block was `10101`. Every selected gadget changed it to `11100`, changing exactly two aligned physical symbols. All eight original reconstructed words passed legality, coprimality, length/weight and `j_t=floor(t*n/u)-L_t` checks.

| Row | Choice | #tops | Hamming | p(8),p(16),p(32),p(64) |
|---|---|---:|---:|---|
| (65,41,24) | empty | 0 | 0 | 9,17,33,65 |
| (65,41,24) | alternating | 3 | 6 | 20,35,51,65 |
| (65,41,24) | every third | 2 | 4 | 22,43,65,65 |
| (65,41,24) | priority minima | 1 | 2 | 19,35,61,65 |
| (485,306,179) | empty | 0 | 0 | 9,17,33,65 |
| (485,306,179) | alternating | 26 | 52 | 20,39,71,135 |
| (485,306,179) | every third | 17 | 34 | 20,53,103,199 |
| (485,306,179) | priority minima | 8 | 16 | 20,60,154,394 |

All b-window eligible counts satisfied `E<=floor(b/8)+8`; all counted factors satisfied `p(b)<=(b+9)*2^(ceil(b/8)+8)`. For these eight specific words, exact `rho % D` was nonzero. No finite onset for the asymptotic theorem was asserted, and no other subsets were searched. The exact executable reproduces all outcomes. No jobs remain running.