# RABT1 CR-03 corridor audit

Owner: `cr03/RABT1/01`. Shared model: `CR03-R0` at `32d5e452228f845071ddcc066934bcf8dd2f1ed1`. Candidate proofs: [corridor-allocation.md](results/corridor-allocation.md), first publication `f4be7bc`. Status: completed; exact source and evidence delivered, independent reproduction pending.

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

Preregistration committed at `fe3a407353082f77b1b7b7b32fe566104773d213` before execution. Exact source was created locally and syntax-checked, then launched detached as `nohup timeout 60s python3 -u code/corridor_audit.py --output data`, PID 533. Container directory: `/mnt/data/cr03/2026-09-24-cr03-RABT1-01-files/`; redundant launch log `/mnt/data/cr03-corridor-audit.log`. Python **3.13.5**, standard library only. The project default Python 3.12 was not falsely reported as this run's interpreter. Wall duration recorded by the program: 0.668679 seconds; completed without either resource/counter ceiling being reached. Memory was not independently measured; 256 MiB was the intended bound, not a measured peak.

**Run outcome:** 12 core rows; 4,085 legal profiles including 12 mechanical profiles; 4,024 positive-rise record groups; 4,073 positive-rise profile/table checks; 2,623 narrow record groups; 5,396 boundary-pattern count comparisons; 1,375 exact coordinate-range comparisons; 147,732 independently generated interval-allocation systems; 16,758 predecessor-height equivalence checks and 2,394 adjacent-height uniqueness sets. **Zero discrepancies.** These are finite author self-checks, not independent review, a seed-feasibility result, a cycle search or theorem promotion.

**Delivered artifacts:** [source](code/corridor_audit.py), [summary](data/corridor-audit.json), [checkpoint stream](data/progress.jsonl). No unavailable raw evidence is required for reproduction. The published proof's subsequent endpoint-notation and per-witness-rigidity clarifications do not change any audited predicate or frozen model clause.

Executed source SHA-256: `b2d4b0252f4d53fb7f2eb16070deb2c934995c983c1740cdf139b52c844b34bb`. Executed source Git blob: `627ecec7123879d8d9ab93d2b91e8959870fb5db`, equal to the connector-fetched committed blob. Summary Git blob: `f259baf10b34f34f3c012bece8a0cedd7a974efb`; checkpoints Git blob: `ccea8f6fc099adf033773086e1bf72685f53cb03`; both match local executed-output hashes. One manual summary-transport error in the n=12 row count was corrected before return by restoring exact executed bytes; no program result or aggregate counter changed.

Source publication `ab3731b`; final summary correction `7c7aefe`; checkpoints `a986568`. The last pre-write head `84802b56a15bd003591dd601fd1a84a1f3b355e7` is preserved by this owned-file-only update. No rerun, domain expansion, dependency install, external model or full repository test suite followed completion.
