# WOLF2/01 bounded research run

Registered: 2026-09-25, before 07:31:38 -07:00 (America/Los_Angeles), before research execution; publication commit `16d1ca4565e023f96f5e5c8c633da07f18da9e18`.  
Owner: `cr04/WOLF2/01`; supporting [primary](../2026-09-25-cr04-WOLF2-01-work.md).  
State: completed; source and output published and byte-verified. No dependencies or external jobs.

## Domain, predicates and finite limits

1. Mechanical coding: all coprime core rows with `2 <= u <= 32`, `u < n < 2u`, `2**n > 3**u + 1`; all cyclic starts; all `1 <= q < u`. Verify at most `q+1` increment factors and physical length at least `floor(q*n/u)`.
2. Packing algebra: all ordered compositions of `d+1` with `1 <= d <= 12`; all `1 <= q <= d`. Verify `d > (number_of_blocks+1)*q` implies `sum(max(block_length-q,0)) > q+1`.
3. Actual local integer trajectories: rows `(n,u) = (5,3),(8,5),(13,8),(27,17),(65,41)`; every start phase `0 <= p < u`; every odd integer entrance `1 <= x <= 2047`; at most `min(40,u-1)` odd transitions. Stop at a repeated state or when the actual gap is smaller than the mechanical gap (a rise). On every nonrepeating nonincreasing prefix verify the exact flat-mechanical upper envelope, the strict rational bound `X_t < 2*x + 2*t/3`, and the factor-collision entrance lower bound whenever its trigger is nonempty. These are local trajectories, not positive cycles or R1 witnesses.
4. Longer exact cylinder controls: rows `(65,41),(485,306)`; phases `0,1,2,7,13`; lengths in `8,16,32,64,128` restricted to `d<u`; three fixed drop schedules: none, one unit drop at the middle, and drops of sizes `1,2,1` at quarter/middle/three-quarter. Construct the least positive entrance giving the requested gap word and odd endpoint by exact modular inversion. Verify actual transitions, report repetition separately, and check the same bounds on nonrepeating paths. No open-ended root search.
5. One fixed screen-separation calibration: row `(2024,1277)`, height-one profile with 147 isolated early singleton plateaus and one plateau of length 490, total rise 148 and positive support 637. Deterministic placement: choose the first legal long-run start in `[650,750]`; greedily select earlier singleton starts with an allowed mechanical rise and a separating zero. Check exact legality, physical counts, G1/G17/G18 and the G25 height test at class `91 mod 108`; test W1/W2. This is ONLY a comparison with the named per-profile global screens. Do not assert the candidate root is in J, old mean-source gates, or full R1 admission.

## Execution

Environment: preinstalled Python 3, standard library only; arbitrary-precision integers and `fractions.Fraction`; no floating-point predicate decisions. Record exact version in output.

Command, run from this artifact directory:

```text
python3 code/corridor_audit.py --output data/corridor-audit.json
```

Numeric bounds are the fixed lists above. Stop on the first assertion failure and preserve the exception; no automatic domain expansion. Resource ceiling: one bounded invocation, 45 seconds; a correction may rerun the identical registered domain with the error disclosed. Checkpoints: one completed JSON section per phase, atomically rewritten after each phase. Intended evidence: source, compact machine-readable phase counters, exact fixed-profile certificate, source SHA-256 and terminal receipt. Mathematical claims remain author proofs pending independent review, regardless of audit success.

## Completed outcome

Execution: Python `3.13.5`, 2026-09-25 07:33:29.089546 through 07:33:30.001537 -07:00. One invocation, original domain, no assertion failure or rerun. The initially entered registration header said 07:36, an incorrect manually supplied timestamp; this metadata repair records the actual observed pre-execution clock bound and publication order. No predicate, code or numerical limit changed.

| Phase | Terminal counters | Outcome |
|---|---|---|
| Mechanical coding | 134 rows; 37,161 distinct factors; 68,736 cyclic windows | zero discrepancies |
| Packing algebra | 8,190 compositions; 90,114 tests; 8,511 collision triggers | zero discrepancies |
| Local actual trajectories | 75,776 entrances; 140,580 nonrepeating nonincreasing prefixes; 20,170 active entrance-bound tests | zero discrepancies; 68,751 rise stops, 4,556 repetition stops, 2,469 horizon stops |
| Long cylinder controls | 120 prescribed exact paths; 4,310 active entrance-bound tests | zero discrepancies; zero repeated controls |
| Fixed profile | `(n,u)=(2024,1277)`, histogram `(640,637)`, rise 148, change 296 | G1/G17/G18/G25 pass at the stated scope; W1 has 886 flat starts versus capacity 14; 489-edge flat interval violates W2's 26-edge bound |

The exact G18 checks avoid logarithmic approximation by raising the entropy inequality to the integer physical count and cancelling common powers. The output supplies the exact mechanical-root rational, physical counts, plateau positions and counters. No full R1 witness, root-window membership or all-row exclusion is claimed.

## Artifacts and byte verification

- [Executed source](code/corridor_audit.py): published before execution at `59ebbb10cbd464c3cc02c6bd5b448d3fe9e40052`; Git blob `a626b11417c9dfc67c36f252ae9f89dd9c71e9ae`; SHA-256 `4aba27a016e2134996a1e5c2ce595d3ecf7d709ec7790c29c16c4f3f6db85499`.
- [Complete checkpoint/output](data/corridor-audit.json): published at `3ac985e6a45bba60926a290b537086cb0412984f`; Git blob `08ce73e2f257fd75a9edeb7e58b665dadbd67261`; SHA-256 `0e59f7ac02088073c094ef03cb847a3f6ff11c0251df0899df86cdfaea350147`.

Both published Git blob hashes were compared with the executed local bytes. These are same-author checks, not independent semantic review or canonical promotion.
