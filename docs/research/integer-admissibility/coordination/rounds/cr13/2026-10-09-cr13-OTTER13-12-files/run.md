# OTTER13 /12 — exact product-inventory discriminator, prerecord

Date: 2026-10-09 America/Los_Angeles; owner OTTER13, same continuing token. Scope: /12 PB1/PB2 and maintainer board update 2. Written BEFORE research execution. This is a new global-product implication test, NOT another run of the closed /06–07 local-frontier panel.

## Question and change of decision

Does equality of the product of TRUE odd successors and the product of selected positive odd states already force successor-multiset closure? A verified nonclosing balanced set makes exact product inventory a rigorously insufficient standalone matching test. Absence in this finite search leaves the implication undecided and motivates no automatic expansion. Separately, PB1 analytically rejects the above-rational one-sided sparse-seam construction; a finite product-balanced control is not yet a repair of its high-basin fixed-word carrier.

## Frozen finite domain and method

Candidate states: all odd integers x with 1<x<=2001 and 3 not dividing x. For each use exact e=nu2(3x+1), y=(3x+1)/2^e. Construct the integer prime-incidence column nu_p(y)-nu_p(x) for every occurring odd prime p. Solve for a NONEMPTY nonnegative integer multiplicity vector whose column sum is zero. First restrict each multiplicity to 0 or 1 (distinct selected states); only if no verified witness returns, run the same matrix with bounds 0..4 and label its weaker repeated-state scope. At most TWO optimizer calls, each at most 12 seconds and 20,000 nodes, no larger state bound, no repeated seeds or expanded panel. Minimize total multiplicity only to seek a small witness; do not claim global minimality from numerical solver output.

Environment: Python 3.13.5, standard library for factorization and verification; already-installed NumPy/SciPy only for the candidate integer optimizer, no installation. The current official scipy.optimize.milp documentation was checked. Numerical feasibility/optimality/infeasibility is not a rigorous theorem. Round a proposed candidate to integers only when within tolerance, then require all box and nonemptiness constraints, every integer prime balance, and the full INTEGER product equality EXACTLY. If any check fails, retain it as a rejected numerical candidate. Independently compare the state/successor multisets and indexed maps. Report u,n, actual gap gcd, minimum state, largest state, and all exponents. Record canonical rotation, ordinary maximum height and rational endpoint only for the exact resulting indexed vector; no claim of generic H2 or basin coverage.

Command: `python /mnt/data/otter13_product/product_probe.py`. Hard overall wall cap 40 seconds, matrix <1 million entries, memory target <256 MiB, no network call in execution, no external job. Stop at the first exactly verified distinct-set witness; use multiplicity branch only when the first solve produces none. No rerun without a separately recorded implementation defect. Preserve failed/infeasible/timeout outcomes, not just a successful witness.

Artifacts: product_probe.py, product-summary.json with versions, timings, exact witness, product numerator/denominator and prime balances, and source SHA256. Source and compact result will be committed to this owned directory and placed in a conversation archive. The finite witness does NOT realize large basin, prescribed near-critical H2 word, full R4 factors or sparse almost-all indexed edges unless those properties are individually verified on it.

Status: NOT RUN at prerecord publication. Read this record back before execution.
