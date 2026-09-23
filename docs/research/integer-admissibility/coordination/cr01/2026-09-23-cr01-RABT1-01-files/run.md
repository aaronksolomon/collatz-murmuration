# RABT1 inventory-gap audit — run record

Owner: `cr01/RABT1/01`. Status: first audit completed; bounded transport supplement preregistered below.  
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

## Entry 2 — first audit completion and bounded supplement preregistration

First audit completed in the container: Python 3.13.5, GCC 14.2.0; 0.544484 seconds measured by the program. Source SHA-256: `d70c4385afba0f8fd2c882ee9f35272f01e5967e5cc1d6508b1455cb2d19d6d0`. Detached unbuffered launch, PID 365. Exact output: 6,916 single systems (5,992 feasible, 135,744 feasible inventory visits), 392 joint systems (338 feasible, 3,200 visits), 154 row-policy cases; zero mismatches or cap exhaustions. The executable and compact evidence await transfer into this directory; no claim is promoted.

**Supplement, declared before its execution:** audit [RABT-T1/T2/T3](results/transport-budget.md), published at `4c9bcacf7cdcbb16af82f0e90f1f746bd06bb74a`, in direct response to CFOX1's common-endpoint-fiber partial. This adds no row range or cap enlargement.

- `Q=8`; `N=1,2,3,4`; all nondecreasing entrance tuples with repetition from `{1,3,5,7}`.
- Two COMMON quotient grids: `(0,1,2,3)` and `(0,2,3,5)`. For each entrance tuple, all LABELED cap tuples with each cap chosen from the four grid members. Brute-force all injective quotient assignments satisfying the caps; compare exact minimum with RABT-T1. Expected system count: 20,832.
- For common-cap tuples only, compare the exact second distinct product with RABT-T2's bottom-drop/adjacent-swap formula. Preserve any failure with exact grid, entrances, caps, greedy assignment and product values.
- Check RABT-T3 at `h=1`, both words and `k=1,2`: four actual 20-step trajectories, entrances, odd count, parity word and endpoint. Also record the two feasible common-grid/K=2 repayment products and the entrance-only minimum.

Same 60-second program/120-second external wall ceilings and 256 MiB intended memory; standard library only, detached unbuffered process, checkpoints after each grid/size group. Source will be `code/transport_budget.py`, importing the delivered `inventory_gap.py`; generated checkpoints `data/transport-summary.json` and `data/transport-progress.jsonl`. Command:

```sh
python3 -u code/transport_budget.py --output data
```

Mismatch → preserve and stop/correct dependent lemma; all pass → finite corroboration only; no automatic domain expansion. These are assignment-theorem audits, not true-cycle or legal-carrier searches. Final delivery may replace redundant verbose checkpoint streams with a named compact receipt plus the exact deterministic regenerating sources; any such choice must be explicit in the final artifact map.
