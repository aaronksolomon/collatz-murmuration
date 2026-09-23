# RABT1 inventory-gap audit — run record

Owner: `cr01/RABT1/01`. Status: preregistered; not yet executed.  
Authority: assigned connected-GPT theory round plus standing bounded-code authorization.  
Baseline mathematics: [work Entry 2](../2026-09-23-cr01-RABT1-01-work.md), commit `da612b09fac63f3cf41622a2877cbf52d82b0813`. This is one bounded audit/calibration, not a legal-bridge or cycle search.

## Domain and discriminator (frozen before launch)

1. Exhaustively compare the proposed top inventory and first product gap against all feasible sorted inventories for: modulus `Q in {2,4,8}`; each odd residue `1 <= r < Q`; two allowed-grid policies (all positive members; omit multiples of three); the first eight allowed grid members; group size `q in {1,2,3,4}`; every nondecreasing cap tuple chosen with repetition from those eight members. Feasible inventories are q-element subsets obeying the sorted caps. Predicate: exact minimum/second-distinct product or feasibility disagrees with the analytic greedy/predecessor prediction.
2. Check two disjoint residue groups (`Q=4`, residues 1 and 3), both policies, sizes 1 or 2 per group, caps from each group's first four members. Compare combined exact minimum/first gap against the Cartesian-product inventory list.
3. Calibrate only the constant-cap outer model on nearest-upper core rows: `2 <= u <= 128`, `n = bit_length(3**u)`, `0 < n-u < u`, `gcd(n,u)=1`, `2**n-3**u>1`. For each grid policy, binary-search the smallest common cap `1 <= B <= 2,000,000` at which the minimum inventory product is at most `2**n/3**u`; report whether that target is below the next product, equal to the minimum, or beyond the first gap. This is NOT a claim that these domains pass GC/DX/RR or come from a legal carrier. No basin floor or presumed zero witness.

No randomness, installed dependencies, external services, external model calls, larger domains, or automatic follow-on searches. The optional grid exclusion of multiples of three follows directly from the product equation and will receive an analytic proof in the work return.

## Limits and execution

Python 3 standard library only; exact `int` and `fractions.Fraction`. Ceiling: 60 seconds measured wall time inside the program, 120 seconds external wall time, 256 MiB intended memory. Launch as a detached container process with unbuffered progress log; checkpoint after every modulus/residue/policy group and each row result. Failure/timeout preserves partial summary and first mismatch. No full repository tests.

Reproduction command, from this directory:

```sh
python3 -u code/inventory_gap.py --output data
```

Container copy will use the same directory stem under `/mnt/data/`. The program records Python identity, source SHA-256, counts, exact witnesses and completion/failure state. Files are generated only when needed; the final run entry will confirm which artifacts actually exist.

## Outcome routing

- Any disagreement: save exact caps/grid/feasible inventories or mismatched products; stop the dependent phase and correct the claimed lemma before further computation.
- All inventory checks agree: numerical corroboration only; proofs in the work file remain the theorem basis, pending independent review.
- Row gap hits: preserve exact row/cap/inventory/product witness; classify as strictness over unary constant-cap feasibility, not strongest-baseline or row exclusion.
- No row gap hits or cap exhaustion: preserve counters and first non-firing margin; no cap/domain enlargement. Analytic saturation RABT1-A remains useful independently.

## Artifact map

Planned exact source: `code/inventory_gap.py`. Planned generated evidence: `data/summary.json`, `data/progress.jsonl`; local launch stdout/stderr is redundant with these checkpoints and need not enter Git. No computation-derived artifact is claimed present at preregistration.

## Terminal entry

Pending execution and evidence transfer. Codex owns independent reproduction and any promotion.
