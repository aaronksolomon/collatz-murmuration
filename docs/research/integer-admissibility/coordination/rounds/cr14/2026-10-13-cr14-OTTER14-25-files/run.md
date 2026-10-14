# OTTER14/25 — bounded run preregistration

Recorded before execution, 2026-10-13 America/Los_Angeles. Owner OTTER14, immutable token `8b93ed20-23c5-4ba5-a5e9-9bc0a83985d3`. Governing candidate: ../2026-10-13-cr14-OTTER14-25-work.md, blob `0bf42e15b294094fc4a6b943854941dc526f5bdd`. This run is distinct from concurrent /24-files: no repetition of its mixed-pair panel, no modification of those artifacts.

## Domain and discrimination

A. Exact code falsification: 240 deterministic seeded cases (seed 1425), 2–5 free singleton phases, both outgoing types 1/2 present, Q in {1,3,5}; choose each admitted start in its outgoing class with differing paid residue offsets and lower shifts; capacities 0–4. Include every feasible signed moment target plus immediate infeasible neighbors. Enumerate every grid point for each case once, group exact rational minima by signed moment, and compare every group with rank-based sign saturation. Maximum 750,000 grid points (240 times 5^5); abort at 800,000, 45 seconds wall time or 512 MiB. Record all disagreement data before stopping. Zero capacity and boundary sums are covered. A failed assertion stops B; corrections, if needed, require a logged successor run rather than erasure.

B. Saved-data panel: only BISON14/02 canonical C1, source blob `369f9f5f10d2cdee7209b6b6d0c685d2581aa940`. Vector (47,71,107,161,121,175,263,395,593,445,167,251,377,283,221,83,125), e=(1,1,1,2,2,1,1,1,2,3,1,1,2,1,3,1,3), D=5077565, rho_mech=548440271, heights (0,0,1,1,1,0,1,2,2,2,0,1,2,1,2,0,1). Verify the saved outgoing exponents, caps, global product=1 and moment=120 first. No trajectory generation or search for additional words.

Free every three- or four-element subset of the fourteen phases whose exponent lies in {1,2}, retaining both free types. There are exactly 240 triples and 790 quadruples, 1030 total. All other original values remain fixed, including e=3 phases. Q=1, lower bound zero. Use U_t=2^(L_t+1)M, M=rho_mech/D; set U_0=M for the tighter canonical root. Retain all actual outgoing integer classes, but omit distinctness, 3-coprimality and indexed joins in both minima. This enlarges the integer class rather than silently cherry-picking it.

For each fiber compute the exact rational MOMCAP5 mixed-sign real infimum (clipped equalization) and the exact rational ordinary-integer minimum from the rank formula. Output every selection, real moment feasibility, real infimum, integer moment feasibility, integer minimizer vector, normalized integer product, and flags. The main event is real infimum<1 yet integer minimum>1, or a real joint-feasible fiber with no integer moment point. Distinguish real rejection, integer-only rejection, attained integer minimum=1 and both minima below1. Being between integer extrema is not sufficient for product equality.

Independently check returned minimizers for all integer intervals, exact outgoing valuations and zero global first moment, and verify each unsaturated-class rank certificate by comparing largest selected versus smallest unselected old-state increments. Preserve all 1030 rows as CSV plus a JSON summary. This is validation against exact arithmetic and finite controls, not independent semantic theorem review or hard-domain evidence.

## Execution and resources

Local Python 3.13.5, Linux, standard library only (fractions, itertools, math, random, json, csv, time, resource). Script `check_rank.py` will be preserved beside this record. Command from this directory: `python check_rank.py --output .`; no packages, external calls or Lean/Lake. One execution includes A then B, wall limit 45 seconds and address-space cap512MiB; no automatic budget enlargement. Output counters make a partial completion explicit. Local working directory `/mnt/data/otter14_25`; this is not an external compute job.

## Outcome branches

1. Rank mismatch or invalid returned vector: preserve the exact small counterexample and stop dependent application; repair is a new logged run.
2. At least one strict integer-only separator: preserve a lexicographically first exact same-word certificate plus all rows; analytically explain why the real criterion passes and the outgoing-lattice integer fiber rejects. No generic or hard-basin extrapolation.
3. No separator: publish the complete negative panel, retain the exact evaluation lemma only, and do not extend the corpus. The next equality test is AOP-R56 for two roots or a separately selected many-root arithmetic condition, not another version of the same minimum.
4. Resource cap: preserve reached counts and partial output, mark unfinished, no claim of full panel coverage.

No run has been performed when this preregistration is created. Outcomes will be appended with source hash, counters and artifact identities.
