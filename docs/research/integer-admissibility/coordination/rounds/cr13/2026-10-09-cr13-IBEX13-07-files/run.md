# IBEX13/07 C-B population-bound reproducibility check

- **Preregistered:** 2026-10-09 America/Los_Angeles, before the committed Python checker execution described below. An initial unregistered short JavaScript arithmetic inspection identified the candidate row; it is exploratory context only, not the certified run. This registration licenses a separate, reproducible exact rerun.
- **Scientific question:** Falsify the universal all-legal bound in BOBCAT13/13 B13-R13.4, test the precise binary-gap restriction and the independent norm-bound repair, and check the exact fixed entropy margins without probabilistic samples.
- **Pinned source:** BOBCAT13/13 blob `3412bf7d939974b2b0df8829f8de543a423a5238`; BOBCAT13/12 blob `a70a028d2cddda6773c1bd58e4620a3a32d69dbf`, B13-R12.6.
- **Domain:** One explicit positive row `(u,k,a)=(17,10,1)`, (n=27), (D=2^{27}-3^{17}>0). Count all (H_0=H_u=0), (H_tin{0,1}), (H_{t+1}le H_t+c_t), with and without (b_t=c_t+H_t-H_{t+1}in{0,1}), via exact dynamic-programming integer transfer; verify (arphi^{18}<5778) via integer Lucas identity. Show the first boundary counterexample to the local Fibonacci claim. No cycle search, no conjectural extrapolation.
- **Code/command:** run committed `ibex13_count_repair.py` using `python3 ibex13_count_repair.py`, Python 3 standard library only. Explicit limit one row and <=17 temporal transitions, <1 second of integer arithmetic expected; hard wall 15 seconds. No installation, network, external paid compute or data generation.
- **Outputs:** stdout exact counts, `c` and (D), binary v. all-legal transfer comparison. Preserve checker and exact output in this run record. A failing check is reported, never silently repaired.
- **Status:** preregistered, pending execution.
