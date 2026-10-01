# RUNE9 S1 J2-nonvacuity probe manifest

Status: preregistered; **not yet executed**.

- Owner: RUNE9/03, unchanged CR09 S1/r1 task.
- Purpose: locate a first small **J2-nonempty seed** after the reviewed CR08 explicit control was rejected wholesale by S1-C8. This is not E2 and does not test the successor moment.
- Environment: Python 3 standard library only; exact `Fraction` arithmetic for product comparisons.
- Reproduction command: `python3 code/j2_nonvacuity_probe.py > results/j2_nonvacuity_result.json`.
- Domain: exhaustive legal rooted gap words for `5 <= u <= 9`; all `0<z<u` with `gcd(u,z)=1` and `D=2^(u+z)-3^u>0`; base incoming depth `k=1`.
- Imposed before exact J2: bridge legality via `L_{t+1}=L_t+a_t-g_t>=0`; CBR-R28 root-free ceiling `B_mech=2^(M+1)m_mech`; nontrivial common floor `x>5`; TAU9A B2-C4 successor-stable interval `5<f(x)<B_mech`; exact outgoing gap; CBR-R20.5 depth-one incoming residue; every AOP-R13.3/.7/.8 phase cylinder; CBR-R29 factor-uniqueness threshold.
- Analytic preflight: CIR9A C11 at `k=1`. Case 1 is an earlier J2/product-shadow rejection. Cases 2 and 3 continue; no `Q=0` or successor-moment condition is used to select assignments.
- Exact J2 test: one injective phase-slot assignment with `prod f(x)=prod x`, using exact rational arithmetic. Shared physical slots cannot be reused.
- Post-hit gate in this run: exact AOP-R16 counterfactual matching on the fixed excursion skeleton. A hit failing R16 is rejected and search continues.
- Explicit omissions from “full-prior” certification: AOP-R14; candidate-root CBR-R20 forbidden bands; mismatch-aware CBR-R28 conditions beyond the common interval; any other candidate-specific prior not encoded above. Therefore a returned hit is an **S1-R0 seed only**, requiring deterministic post-audit before freeze.
- Limits: at most 20,000 legal skeletons, 500,000 exact assignment DFS nodes total, and an internal 20-second wall cap; stop on the first seed passing the encoded gates. No dependency installation, paid call, external job, E1 or E2 execution.
- Outcomes: `found` = seed for post-audit; `complete` = no seed in the entire registered small domain; `capped` = frontier only, with counters preserved. No extrapolation past the registered domain.
