# IBEX13/07 C-B population-bound reproducibility check

- **Preregistered:** 2026-10-09 America/Los_Angeles, before the committed Python checker execution described below. An initial unregistered short JavaScript arithmetic inspection identified the candidate row; it is exploratory context only, not the certified run. This registration licenses a separate, reproducible exact rerun.
- **Scientific question:** Falsify the universal all-legal bound in BOBCAT13/13 B13-R13.4, test the precise binary-gap restriction and the independent norm-bound repair, and check the exact fixed entropy margins without probabilistic samples.
- **Pinned source:** BOBCAT13/13 blob `3412bf7d939974b2b0df8829f8de543a423a5238`; BOBCAT13/12 blob `a70a028d2cddda6773c1bd58e4620a3a32d69dbf`, B13-R12.6.
- **Domain:** One explicit positive row `(u,k,a)=(17,10,1)`, (n=27), (D=2^{27}-3^{17}>0). Count all (H_0=H_u=0), (H_tin{0,1}), (H_{t+1}le H_t+c_t), with and without (b_t=c_t+H_t-H_{t+1}in{0,1}), via exact dynamic-programming integer transfer; verify (arphi^{18}<5778) via integer Lucas identity. Show the first boundary counterexample to the local Fibonacci claim. No cycle search, no conjectural extrapolation.
- **Code/command:** run committed `ibex13_count_repair.py` using `python3 ibex13_count_repair.py`, Python 3 standard library only. Explicit limit one row and <=17 temporal transitions, <1 second of integer arithmetic expected; hard wall 15 seconds. No installation, network, external paid compute or data generation.
- **Outputs:** stdout exact counts, `c` and (D), binary v. all-legal transfer comparison. Preserve checker and exact output in this run record. A failing check is reported, never silently repaired.
- **Status:** preregistered, pending execution.

## Executed exact checker — after registration

- **Command:** `python3 /mnt/data/ibex13_count_repair.py` (same content as [committed checker](ibex13_count_repair.py)).
- **Environment:** Python 3 standard library, local container; finite one-row exact matrix product, completed within the preregistered bound.
- **Source SHA256:** `bcb9d60bc597540fc52676ea3dbcf7b1174161d46bddf38a6b09bb91bc55d403` for the executed local checker; committed source is GitHub file `2026-10-09-cr13-IBEX13-07-files/ibex13_count_repair.py` at commit `a5a445973f08bd69b2e5182c4f16de252df28894`.
- **Exact stdout:**

```text
u=17, k=10, D=5077565, c=01010110101101011
unrestricted legal height<=1: 5832
restricted binary-gap height<=1: 485
Lucas(18)=5778; phi^18 < 5778 < 5832
RESULT: B13-R13.4 false as all-legal statement; binary scope not refuted
```

**Interpretation:** This is a verified, exhaustive exact dynamic-programming count of all height-0/1 paths at ONE positive row; not a cycle census or an infinite-`u` theorem. It falsifies the published all-legal formulation at `r=0` but does not disprove the needed binary-`b` population selector. The corrected uniform binary-`b` bound in IBEX13/06 Entry 2 is proved analytically with operator norms; finite output is independent calibration.

## Final independent execution receipt

A fresh local rerun using Python 3.13.5 executed the same standard-library checker with exact output as above. A fresh SHA256 check of the executed file gave `bcb9d60bc597540fc52676ea3dbcf7b1174161d46bddf38a6b09bb91bc55d403`, exactly the preregistered run report's source digest. This closes the reproducibility/checker step. The result is a one-row exact falsifier; the infinite binary-language upper bound is proved separately by the matrix operator-norm argument in [IBEX13/07 review](../2026-10-09-cr13-IBEX13-07-rev.md). No additional rows or computations were run.
