# RUNE9 S1 J2-nonvacuity probe manifest

Status: completed; exact preregistered code rerun verified.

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

## Execution result

- Executed code Git blob: `980b123954740063f5c881b305f1a289a4a75dda` (matches the preregistered repository file exactly).
- Code SHA-256: `52c2fef6ffe9891e705c8465be6e255dca21b482a143ead3eeba00a7241bc0b0`.
- Exact rerun status: `complete`; return code 0; elapsed 0.1054 s.
- Registered rows: 9; legal skeletons: 2,934.
- First encoded rejecting gate: CBR-R29 factor uniqueness on 2,592 skeletons; empty AOP-R13 + successor-stable interval phase on the remaining 342.
- CIR9A C11 case-1 rejections: 0.
- Exact J2 product stage reached: 0 skeletons; product witnesses: 0; S1-R0 seeds: 0.
- Limits were not hit. This closes only the registered `5 <= u <= 9`, `k=1` domain under the encoded gates; no extrapolation is licensed.
- Evidence file: [results/j2_nonvacuity_result.json](results/j2_nonvacuity_result.json).
- Provenance: an earlier local draft with non-identical bytes was treated as non-evidence and discarded; only the exact blob-verified rerun above is used.

## Full-prior scope correction

LOP8/10 identified and source-checked an earlier scale gate that was not encoded in this relaxed probe. AOP-R1.2 requires the number of positive gaps/local minima (r_{def}) to be at least 92. In the registered domain (u<=9), (z<=8), and (r_{def}<=z<=8), so every registered skeleton is already impossible for a nontrivial positive integer cycle. Independently, LOP8/10 shows the registered root-free common ceilings lie below the adopted (2^{71}) basin floor.

Therefore the completed 2,934-skeleton result is retained only as a **relaxed structural control** validating the encoded R29/R13/interval pipeline. The recorded 2,592 R29 and 342 empty-phase counts are the first rejecting gates **inside this probe**, not the first full-prior cycle gates. No hit could have become a full-prior S1-R0, and no expansion of this small-row DFS is justified as a route to the cycle-facing comparator.

## Run 2 preregistration — scale-admissible candidate preflight

Status: completed with an early static-prior rejection.

- Purpose: construct one succinct preclosure S1-P1 candidate on row `(n,u,z)=(485,306,179)` and test only early scale/static analytic gates. This is **not** a J2 assignment search and does not evaluate the successor moment on assignments.
- Construction: mechanical increments `a_t`; height target `H=55`; let `T` be the first mechanical cumulative height 55, follow the mechanical height to `T`, hold height 55 through phase `u-1`, then close to height 0. Define `g_t=L_t+a_t-L_{t+1}` exactly.
- Required checks: `D>1`, `gcd(u,z)=1`, legality, `sum g=z`, `r_def>=92`, and the adopted basin floor against the root-free CBR-R28 ceiling `B_mech=2^(M+1)m_mech`.
- Static preflight: CBR-R29 activated factor-uniqueness tests; all AOP-R13.3/.7/.8 phase cylinders translated with S1-C3; exact successor-stable endpoint windows inside `[2^71,B_mech)`; CIR9A C11 `(R,G,d_*)`; and independently reviewed TAU9A B2-C11 four-way quotient triage at base depth `k=1`.
- Deliberate omissions: exact J2 product search, AOP-R14/R16 assignment search, candidate-root CBR bands requiring a concrete root, and full recurrence/fixed-point integrality. A surviving result is a **structural S1-P1 seed**, not S1-R0.
- Environment: Python 3 standard library only; exact integer/Fraction arithmetic; no floating comparison.
- Command: `python3 code/scale_candidate_485_306.py > results/scale_candidate_485_306.json`.
- Limits: one fixed row and one explicit legal bridge; 306 phases; depths `1..305` only for deterministic R29 activation; no state enumeration and no automatic parameter expansion.
- Intended outcomes: early scale rejection, empty phase/static-prior rejection, C11/B2-C11 classification, or a surviving structural seed for a later separately authorized J2-nonvacuity test.

### Run 2 result

- Executed published code blob: `7fb2a2e3ca1a18bb7e322694e08938db0466132d`; SHA-256 `6f5f7659e9ab85fc263514f5e1379da65d25a5ce45e75e89b7c133f57370cafd`.
- The constructed row/bridge passes the mandatory scale entry: `(n,u,z)=(485,306,179)`, `r_def=124`, `M=55`, and `B_mech>2^71`.
- CBR-R29 first activates at depth `k=45`, but the gap word has only 135 distinct cyclic length-45 factors instead of 306. This rejects the bridge before J2.
- Independently, 98 phases have empty AOP-R13 + successor-stable endpoint windows; the first is phase 0.
- Base-depth C11 is zero-compatible (case 3) with `m=6`, `d_*=2`, `G=1`, `q0=0 mod 2`, but B2-C11 is not reached because phase windows are empty.
- No state enumeration, exact J2 product search, AOP-R14/R16 search, or E2/J3 evaluation was performed.
- Evidence: [results/scale_candidate_485_306.json](results/scale_candidate_485_306.json).
- Consequence: a viable next bridge on this row must combine basin-reaching height with substantially higher cyclic factor complexity and nonempty phase-cylinder endpoint windows; a long height-building plateau is structurally poor.
