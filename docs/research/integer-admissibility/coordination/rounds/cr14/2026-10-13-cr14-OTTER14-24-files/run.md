# OTTER14/24 — preregistered exact finite checks

Status before execution: planned. Author OTTER14, token 8b93ed20-23c5-4ba5-a5e9-9bc0a83985d3. Date 2026-10-13 America/Los_Angeles. Governing source: ../2026-10-13-cr14-OTTER14-24-work.md. No trajectory generation, Lean, external jobs or installs.

## Questions, fixed domains and decisions

1. **Archived C1:** use exactly the canonical 17 states/exponents/caps in BISON14/02 (blob 369f9f5f10d2cdee7209b6b6d0c685d2581aa940). Test every ordered pair (i,j) with original e_i=1,e_j=2, keeping the other 15 original values fixed. No new state panels or modified caps. Check the original canonical L, D, mechanical numerator, full product and moment first. For each pair derive the exact moment line and its positive original-cap interval; compare the rational open real infimum, the rational native-integer minimum, and the original product target. Preserve every pair, including empty and nonfiring cases. The named discriminator is existence of a fiber with strict real scalar feasibility but native-integer minimum above the target. A missing separator retires only this finite panel as a demonstration; it does not falsify the general theorem or trigger more samples. A separator receives exact written verification and remains finite, not a hard-family theorem.
2. **Exhaustive theorem validation:** test two four-variable allocation families, capacities m_i in {0,1,2,3}, and all integer budgets b in [-sum negative capacities,sum positive capacities]. Family S uses four genuine singleton maps e=(1,2,2,2), bases (3,1,9,17), common moment step T=2 and native steps (4,8,8,8). Family B uses genuine blocks (1),(1,1),(2),(3), bases (3,7,1,13), common moment step T=10 and steps (20,8,40,16). For each capacity tuple enumerate all index vectors once, aggregate exact Fraction minima by signed index sum, and compare with O24.6–8. These are algebraic finite validation domains, not assertions that their ad hoc cap boxes are original physical caps or that arbitrary budgets are realizable by cyclic outside histories.

The total validation enumeration is exactly 2*(1+2+3+4)^4=20,000 index vectors, plus the archived C1 pair panel (at most 17^2 pairs). At most 1,000,000 exact rational comparisons, 45 seconds wall time, one Python process, no network, no parallel workers. Abort and preserve the first counterexample on a failed source assertion or incorrect greedy minimum. Do not enlarge the domains after a negative result.

## Execution and artifacts

Environment: existing Python 3 standard library, fractions.Fraction, itertools, json, heapq/time as needed. Command: python check_lattice_min.py --output outcome.json, executed from this artifact directory. Code and the complete machine-readable C1 pair list and validation counters will be retained beside this prerecord. The executable may stop at the stated deadline; partial counters are not an exhaustive result.

No numerical output is a proof of the general theorem. Author validation is not independent semantic review. Candidate claims remain unpromoted pending an uninvolved source review. Append actual outcome and commands after execution without rewriting this prerecord.

## Completed outcome — 2026-10-13

Executed the declared command once with the existing Python standard library. Status **completed**; elapsed wall time recorded by the script was 0.5387062280000237 seconds. No new trajectory, expanded sample, installation, external job or Lean execution occurred.

| Domain | Complete count | Outcome |
|---|---:|---|
| Saved C1 mixed e=1/e=2 pairs, other 15 original values fixed | 40 | 31 real-moment-feasible; 19 real joint-scalar-feasible; 29 native-integer moment-feasible |
| C1 admitted integer minima strictly above their product target | 10 | All were already rejected by the real joint lower envelope |
| Real-joint-feasible but admitted integer minimum above target | 0 | **No strict lattice-only separator in this fixed panel** |
| Family S, all 256 capacity tuples | 10,000 index vectors; 1,792 signed budgets | Every greedy minimum equals complete exact enumeration |
| Family B, all 256 capacity tuples | 10,000 index vectors; 1,792 signed budgets | Every greedy minimum equals complete exact enumeration |

This is 20,000 enumerated validation vectors and 3,584 checked budget minima in the two declared finite families. It is not exhaustive over general blocks, all physical words or all integer budgets. The C1 check uses the original U_t phase caps from its prerecord, native outgoing classes and lower bound zero; it imposes neither new incoming residues nor free-state distinctness or three-unit constraints. It does not silently add the tighter M root cap when phase zero is free. The named negative outcome does not decide exact product equality inside fibers whose minimum is below target.

**Durable artifacts:** [executed source](check_lattice_min.py), Git blob `e76ed35a83d5cfaf87c0e099536ac166a44f8403`, SHA-256 `9c66aebb3165fd8f628fed8cea310aa164b26fac48821d772592e4813b7adbab`; [complete reformatted output](outcome-table.json), Git blob `80698e091c157863e2a1c3c008932a4266a81503`, SHA-256 `93189fd7d687faee7ffc6b534e7f5ac2ceeb84e8f3ece9dac504416c1f9b4c0e`.

The table JSON retains every field of every one of the 40 pair records using an explicit column order; absent optional fields are null. It also retains both full validation summaries and the execution timing. This is a formatting-only conversion of the original 35,919-byte outcome.json, SHA-256 `870f580fb65cd6a25879f9b89e4a1a18fcaba15a5ed01b2b872797d81c60e102`, retained in the execution's local artifacts. Running the published source recreates its original nested JSON schema; timing naturally varies. No inferred rows were added.

**Disposition and successor:** preserve the null C1 discriminator and do not expand this panel. The distinct analytical successor [OTTER14/26](../2026-10-13-cr14-OTTER14-26-work.md) constructs two-sided ordinary-integer product ranges on sparse anchored hard-scale fibers, with exact moment and explicit missing equality/edge predicates. Its proof does not depend on these finite tests. The concurrently published OTTER14/25 rank implementation and its separately preregistered many-free-phase checks are not this experiment and are not counted here.

**Source wording clarification:** OTTER14/24 section 3's phrase 'A_i=B_i=3,1 respectively' means the ordered pair `(A_i,B_i)=(3,1)` at a singleton. The displayed factor formula and this executable already use those values. The proof and experiment remain author candidates/validation, not independent semantic acceptance.