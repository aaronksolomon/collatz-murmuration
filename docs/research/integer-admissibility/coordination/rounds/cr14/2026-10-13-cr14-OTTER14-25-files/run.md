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

## Appended outcome — one execution, complete

Preregistration commit `c358c1dfb76d2e613160b8800b85e46052e9091c` was verified before execution. Executed [check_rank.py](check_rank.py), SHA-256 `990d5c2f728e3a5c610bc344a37cdc5eb15e3d5212b4854be331b4bec573ed6c`, Git blob `dfcb77954bcda79d4977a46b7c44eb570e79217d`, unchanged source published at `ff6b6fe581c7edf98f6c8ff96318d9e2ed1b8a3c`. Observed elapsed time 1.111209 seconds, Python3.13.5/Linux; all arithmetic predicates used integers/Fraction, not floating-point values. The 45-second and512-MiB limits were installed by the script. No new packages, research retries or altered bounds.

A completed:240 seeded grids,18,433 grid points completely enumerated,2,384 signed-moment targets compared, zero mismatches. B completed:1030 fibers (240 triples,790 quadruples). Every fiber had both real and integer moment feasibility. Exact joint dispositions:117 real rejections (55 triples,62 quadruples),7 additional integer-product rejections (2 triples,5 quadruples),906 minima below1 undecided for integer equality (183 triples,723 quadruples). No moment-only added rejection and no integer minimum equal to1. The saved original product/moment/outgoing/cap assertions passed, as did every returned integer vector and rank boundary certificate.

Lexicographically first separator: free indices(1,8,11), attaining integer tuple(107,857,107), normalized minimum176136551225159/176130073433015>1, while real infimum24502463708523202604036767660781267/24504124273172443637752212674303360<1. The stronger exposition in [work /25](../2026-10-13-cr14-OTTER14-25-work.md) uses the other three-free separator(2,4,10), whose attaining tuple(95,425,91) retains all-state distinctness and three-coprimality. Its direct exact proof and real interpolation are in O25.3–7, with cap arithmetic clarified in [handoff /26](../2026-10-13-cr14-OTTER14-26-int.md). These follow-up hand equalities use only a discovered panel row, not a new search or population.

Full raw outputs, retained locally and attached in the current conversation:

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| panel.csv | 212654 | d27c026372a3c43d40448f3a0c7c011b3b7d5b539e4555236540058c1cfa138a |
| summary.json | 4260 | 78049ba357d24a124e9efc9960e102bac2820f1a661b6b2ffbb451e9bd60d813 |

The complete CSV is not claimed committed. The exact repository source regenerates every row; the JSON elapsed time is naturally nondeterministic. All seven separator tuples and their rational products, both-negative/undecided counts and original source pins are preserved in the work file. Supporting probe evidence is not independent mathematical acceptance or a hard-domain theorem.

Late independent receipt [BISON14/39](../2026-10-13-cr14-BISON14-39-rev.md), blob `c59457eea00259e7ef7f8396f85ef3a40ea76dea`, accepts the parent lattice minimum and the /25 rank lemma at their pre-experiment source revisions, but explicitly does not audit this numerical panel or subsequent finite certificate. Preserve that review boundary. No additional finite panel is commissioned by this outcome.
