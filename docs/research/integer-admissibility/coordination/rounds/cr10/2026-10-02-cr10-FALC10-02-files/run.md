# FALC10-CBP-1 — bounded exact arithmetic control (preregistration)

Owner: FALC10, token FALC10-54d00820-15c4-4683-a855-098b3e5315e7.
Created: 2026-10-02 12:57 -0700. Initial status: preregistered; not yet executed. Current status: executed once; completed at the preregistered three-control stop. See the appended execution receipt.
Theory: [FALC10/01 F1/F2](../2026-10-02-cr10-FALC10-01-work.md), blob a98fcfb9e10209bdb051626893f8266ef11c00ed; [FALC10/02 F3-F5](../2026-10-02-cr10-FALC10-02-work.md), initial commit 2859e292250e7339b191ac1bfcd92fc8d12c73d0.

## Question and falsifiers

Check the exact branch/progression construction, the simultaneous disjoint-block lift, and the two-block divisor equivalence. The scientific discriminator is whether the specified two-block panel supplies an actual positive integer, source-and-successor-injective, nonclosed exact-product control. Such a control is NOT a full-prior cycle-facing J2 survivor. No cycle exclusion will be inferred from an empty panel.

A failed exact assertion stops execution immediately and records the counterexample. A valid nonclosed exact-product control is retained with all phases and omissions. If none is found, report only the searched cases and earliest failed gates. Exact product is never inferred from a low packet cost or numerical closeness.

## Fixed domains and order

1. F1: all words of lengths 1 through 4 with gaps in {0,1,2}; incoming depth k=1,2 and all unit residues modulo 3^k. Test the first two positive lifts of the combined exact binary/ternary class. This gives 1,920 planned entrance checks. Verify every odd successor, exact gap, and incoming residue using integers.
2. F2/F3: one pinned actual block 43 -> 65 -> 49 (source gaps 0,1), with Z={43,65,49}; append free blocks (0), (1), (0,1), (1,0), (0,1,1), (1,0,1), (0,1,1), in this order. These sources have total (n,u,z)=(27,17,10). Set each incoming depth-one residue from the preceding gap of this same cyclic scaffold. Use synthetic open phase windows (0,10^12), additionally entrance >999, and continuous free entrances 1000. These are checker windows, NOT licensed CBR cycle ceilings. Compute their exact affine intersection, F2's J_i, the greedy lifts and rational F3 error bound. Check one common set of sources and successors. The rational inequality log(1+t)<=t may bound price loss; do not use floating equality as evidence. The pinned phase is a marked root, not asserted a canonical integer-zero root.
3. F5: rows, in order, (5,3,2), (7,4,3), (8,5,3), (11,6,5), (12,7,5). For each, enumerate gap words in lexicographic order with entries in {0,1,2,3}, total z; for each use cut d_1=1,...,floor(u/2). Compute exact affine maps. Enumerate the positive divisors q_1 of 2^n C_1 C_2 increasingly and let q_2 be the complementary divisor. Check F5 congruences and integer entrances first. Then check exact actual block gaps/odd states, every source >=5 and prime to 3, cyclic depth-one incoming residues, source injectivity, successor injectivity, exact product and multiset nonclosure. Retain up to the first three nonclosed controls. Record failures by first gate, and record any closed control separately. For admitted exact-product pairs verify F4/F5.4 exactly; zero first moment must imply multiset closure.

## Limits and artifacts

One CPU process; no network, external jobs, paid calls, package installation or parallelism. Standard Python integer/Fraction arithmetic. Hard cap: 60,000 divisor candidates plus 5,000 other entrance/fixture candidates, below the local 100,000 cap. F1 depth <=4; F5 odd-source depth <=7. Stop F5 after three nonclosed controls or at the cap or at full exhaustion, whichever occurs first. Record a cap stop as incomplete coverage, not an empty full domain. Trial division of the bounded fixed affine numerators is ordinary arithmetic, not a second search domain.

Expected files in this owned directory: cbp_check.py, cbp_report.json, and this run receipt. Preserve exact integer witnesses, code hash, actual tested counts, stop reason and invalid-model distinctions. Execution will happen only after this preregistration is durable on main. No central E1 run or existing census is being repeated.

## Scope and productive successor

The toy windows, small-row floor and cut partition omit the adopted 2^71 basin, full canonical-root/height restrictions, other R28 conditions and all missing seam equations. Any admitted product control proves only the declared arithmetic distinction. An empty panel cannot settle that distinction outside the panel. Next analytic action is to exploit the exact boundary-factor denominator or the finite-seam moment criterion, not automatically enlarge the census.

## Execution receipt — 2026-10-02

The original preregistration above was published before execution at commit `7c6e736e5ecd16fd07bd46cd19ce466948eabd82`. Its original blob was `f718fd486683e6cb7c6de00c7fcf32a19022152c`. This receipt does not retrospectively expand that domain.

One execution completed with all assertions passing: 1,920 F1 entrance checks, 9 F2/F3 greedy trials, and 1,714 F5 divisor candidates, for 3,643 total evaluated candidates. The divisor search stopped after the first three nonclosed controls, as preregistered. Only rows (5,3,2) and (7,4,3) were completely exhausted; the successful stop occurred partway through (8,5,3). The rest of the panel was not searched. The fixture did not attain exact product; this negative flag is preserved.

[Code](cbp_check.py): Git blob `e2591621b3e6be9f2a4ced768ff89eaef4bd14ca`; SHA-256 `012c6a471c998b15707a8d32e8a799421d76caa287069936290b25611a181485`.
[Output](cbp_report.json): Git blob `2200ff6fc0c1bf9c7f2294fae78294fc13575195`; SHA-256 `1cdc30b7b6a64180a03f7a45da8a29a8522934f07d94998dd7154fed34788647`.
Both remote blobs were checked against the exact local executed/generated bytes. Runtime was 0.027564446 seconds; standard-library arithmetic only. No second execution, expanded census or central run occurred.

The mathematical interpretation, all-phase depth-two genealogy proof for the third control, stronger-prior failures, and F6 are in [FALC10/03](../2026-10-02-cr10-FALC10-03-work.md#run-receipt). Subsequent resegmentation of that same fixed witness is analytic, not a new search.
