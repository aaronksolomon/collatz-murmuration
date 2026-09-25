# WOLF2/02 — bounded cutoff and H5 coverage audit

Owner: `cr04/WOLF2/02`; [primary](../2026-09-25-cr04-WOLF2-02-work.md).  
Registered: 2026-09-25 07:57:21 -07:00 (America/Los_Angeles), before research execution.  
State: preregistered. This supports the analytic W5/coverage proof; it is not a root census or a search for a cycle or R1 survivor.

Timestamp-only repair before execution: the initially typed `08:03` was incorrect. The registration commit `aca51fdbb0db32fa42a27d6b63d2a9e240b29a81` records `2026-09-25T14:57:21Z`, hence `07:57:21 -07:00`. No domain, predicate, resource bound or intended evidence changed. No research execution had occurred at this repair.

## Domain, predicates and numeric limits

1. Check the deliberately coarse W5 integer inequality for every integer `2048 <= u <= 65536`: with `r=(u-9)//12` and `e_low=(3*r)//2`, test `2**e_low > 2**26 * u**15`. This is bounded evidence only; the dyadic-interval proof supplies the unbounded quantifier.
2. Independently reconstruct HAWK2's exact schedule/record at only three fixed rows: `(n,u)=(65,41),(485,306),(24727,15601)`. The first two are small controls, not claims inside the full H5 row domain. The last is the previously named large H5 row, not a newly searched row.
3. At each fixed row, construct deterministic profiles by choosing the first, last and evenly ordered `floor(M/2)` variable cells in the H5 hypersimplex. Check legality, complete rise set, original anchors, histogram, terminal gap and the long-corridor/fall count identities. Check the exact binomial source-population count and record hashes.
4. On the large row, verify `u*D <= 3**u`, exact H5-GAP, the mechanical numerator and integer horizon definitions, all-support sufficient bounds for G1/G17/G18 and the old zero-height/selected-prefix gates, exact root-loss bounds, and one integer `91 mod 108` in the ORIGINAL g=1 PS root window. This supplies a candidate root only, NOT a self-consistent integer tuple or a tuple-conditioned R1 source.
5. Record actual physical low-height counts and G1/G17 for the three constructed sources. The analytic `N_h <= n`, exact `chi=2R`, and entropy lower bound `EditEnt(1/16)>5/8` certify the whole family; no floating entropy comparison is permitted.

No other rows, parameter growth, dependencies, paid calls, external jobs, full root enumeration, LP optimization or propagation search are authorized by this run. Stop and record a failure rather than replacing the domain to get a favorable output.

## Command, environment, checkpoints and evidence

Command: `python code/coverage_audit.py --output data/coverage-audit.json` from this owned files directory. Python standard library only; integer arithmetic and exact rational comparisons. The implementation will report Python version, source SHA-256, timestamps, terminal counters and the complete small summary. Code is published before execution.

Resource bound: one invocation, at most 45 seconds elapsed; no dependencies installed; fixed rows of at most 15601 odd phases, cutoff checks through 65536. Checkpoints are the cutoff phase and each of the three fixed rows. Any failure is preserved with the completed counters. Publication/hashing/link checks are routine engineering, not additional research phases.

Intended artifacts: `code/coverage_audit.py`, `data/coverage-audit.json`, and the completed receipt appended here. The analytic infinitude argument uses the already proved upper-convergent supply in RABT1-SG3 and is not inferred from these three examples.
