# RABT1 CR-03 corridor audit

Owner: `cr03/RABT1/01`. Shared model: `CR03-R0` at `32d5e452228f845071ddcc066934bcf8dd2f1ed1`. Candidate proofs: [corridor-allocation.md](results/corridor-allocation.md), first publication `f4be7bc`. Status: preregistered; no research execution yet.

## Frozen domain and predicates

1. Enumerate every canonical legal bridge in every positive coprime core row with 5<=n<=17, via the complete mechanical one-position deadlines. Group by the complete unaugmented all-rise record, treating R=0 separately. Check the corridor-count bijection. For every narrow record (all positive-hidden-length corridor endpoint spans <=1), check the adjacent-level group factorization and its predicted number of legal completions against the enumerated group. For each boundary pattern attained by that group and each pattern obtained by changing ONE first/last height to any height between its corridor endpoints, compare the bounded-sum feasibility/cardinality and coordinate projection formulas with direct filtering of the complete group. Stop if total elementary checked patterns reaches 200000; report the finite group checks as partial if that ceiling is reached.
2. Independently test the interval-capacity criterion on all height sets {0,...,H}, 0<=H<=3; 1<=number of rows<=3; row masses in {1,2} with total<=4; every choice of nonempty integer interval for each row; and every nonnegative height supply vector with that total. Compare the interval inequalities to explicit sums of all possible row allocations. No Collatz realization is inferred from this table-only audit.
3. Check the predecessor parity consequence and uniqueness on adjacent heights for every positive odd unit state <=511, each mechanical increment 0 or 1, each anchored height 0..6, and candidate predecessor heights 0..6. Compare mod-nine tests with explicit positive odd unit predecessors and parity formula.

No seed-feasibility census, cycle/root search, external model, network service, randomness, dependency installation or domain enlargement. These are self-checks of analytic geometry/arithmetic, not empirical proof of a zero-only premise.

## Execution and preservation

Python 3 standard library, exact integers. Internal wall limit 45 seconds, external limit 60 seconds, intended memory <256 MiB. Detached unbuffered subprocess; JSONL progress flushed at each row/height phase and a summary written on completion/failure/timeout. Reproduction from this directory:

```sh
python3 -u code/corridor_audit.py --output data
```

Exact source will exist before execution. Delivered evidence will be `data/corridor-audit.json`; `data/progress.jsonl` is a compact checkpoint stream. The summary records Python identity, source SHA-256, terminal counters and any first discrepancy. Launch stdout/stderr is redundant local-only. No full repository tests.

## Outcome routing

Any mismatch: preserve complete inputs and stop dependent checks; correct the analytic claim before continuation. Agreement: supporting finite self-check only; independent proof/reproducibility review remains required. Timeout/counter cap: preserve partial counts and tested domain; no automatic rerun at larger resources. No full-R0 strictness witness found by a non-feasibility audit is not a negative theorem.

## Terminal receipt

Pending execution and evidence delivery. No generated evidence is claimed present yet.
