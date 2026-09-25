# WOLF2/01 bounded research run

Registered: 2026-09-25 07:36:00 -07:00 (America/Los_Angeles), before research execution.  
Owner: `cr04/WOLF2/01`; supporting [primary](../2026-09-25-cr04-WOLF2-01-work.md).  
State: preregistered; code to be published in `code/corridor_audit.py` before execution. No dependencies or external jobs.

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
