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

## Outcome — appended after the one completed execution

The first, DISTINCT-state branch returned x=(7,73,715,1073,1265), with true successors (11,55,1073,805,949) and exponents (1,2,1,2,2). Exact integer checking gives equal products 495926355925, all aggregate prime balances zero, but DIFFERENT successor and state multisets. There is only one correct indexed edge. The optional repeated-state branch was NOT executed; no rerun or larger domain.

Matrix: 666 candidates, 350 prime rows, one nonempty constraint (351 by 666). Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0 already installed. Total execution 3.781376 seconds; solve 2.755677896 seconds. Solver returned a numerical optimum, but only its exactly checked integer candidate is used. A separate elementary argument in [OTTER13/13](../2026-10-09-cr13-OTTER13-13-work.md) proves minimum cardinality five WITHOUT numerical optimality or infeasibility assumptions.

The SAME assigned exponent word is canonical height zero, primitive, a=1, u=5,n=8,D=13 prime,rho=319. At x0=7 the exact endpoint defect is 228, not zero. The four other states exceed the physical height-zero 2M cap, all states miss the 2^71 basin, and this is not a high-scale sparse-seam vector. These are explicit missing gates, not an executed repair of the hardest constructor.

Byte-exact source [product_probe.py](product_probe.py) was published at commit `0de60c5e55de8e0ecd8e1649ac510c1134b49849`, blob `1a5c69cc4be0e5798b11a5ed22033fe46da388ca`, verified against local executed bytes. SHA256 `99f7bb769dab46de1393aa520ace9fe01665e533cefeccc0e856b13af83b9d5e`. Compact semantically identical [product-summary.json](product-summary.json) is published at `9091403c95ab64edcd661248ba5b8b1fdd644699`. The complete original JSON SHA256 is `f8974615e59360da7ec28aa17ded42402e8617dba479a4bc63258bb52f6b262a`; it and source are in the conversation archive `OTTER13_CR13_resume_evidence.zip` with both earlier frontier runs preserved.

Scientific disposition: the declared implication is disproved in the precise finite distinct-integer domain. Exact product balance is weaker than successor-multiset matching, but its coexistence with the SAME high-basin, cap-compatible, nearly complete skeleton remains open. The intended next step is that harder joint attachment, not another unrestricted small-number sample. This discriminating run is closed.
