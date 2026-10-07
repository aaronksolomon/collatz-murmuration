# OTTER12 bounded mathematical controls

- Owner: OTTER12; CR12 active connected theory assignment.
- Record created before execution: 2026-10-06, America/Los_Angeles.
- Source: OTTER12-MR/R0 at commit 210e77be1763e9cc156d9c889d87aba77f3cb436.
- Environment: Python 3.12.14, standard library only; local managed execution.
- Command from the session scratch directory:
  python 2026-10-06-cr12-OTTER12-01-files/code/dyadic_order_controls.py
- No installation, paid calls, external model/job, or open-ended search.

## Domain, predicates and limits

1. Permutation controls: all permutations on 2 through 8 ranks; shifts 1 through u-1.
   At most 316646 permutation/shift cases. Check cycle count, the necessary
   inversion count/parity, and connectivity of inversion edges modulo gcd(u,z).
   Seek explicit controls showing count/parity/connectivity alone are not sufficient,
   and verify the elementary two-chord interlacement test for disjoint adjacent swaps.
2. Local arithmetic pairs: odd anchors m from 1 through 31; odd X,Y in [m,255].
   Fewer than 131072 unordered anchored pairs. Compare the exact normalized
   ordering to the Diophantine inversion formula and its forced valuations.
   These are local arithmetic controls, not candidate cycles.
3. Rational cyclic controls: all binary exponent words of lengths 1 through 12,
   at most 8190 words before rotation/period pruning. Keep positive least-period
   rational cycles with minimum greater than one. Seek a concrete nonintegral
   cycle satisfying the zero-defect rank-rotation signature, and record exact
   values; no extrapolation or cycle-exclusion claim from this finite domain.
4. One explicitly declared static integer set {11,17,19,89,137} tests the loss
   incurred by replacing exact successor equality with ordinal matching.
   It is not asserted to meet the full prior carrier or to be a cycle.

All arithmetic is exact (integers and Fraction). Terminal counters, failures,
and compact controls are written to results/order-controls.json. A failure
halts instead of widening the domain. Intended runtime is under one minute;
interrupt if unexpectedly long and preserve completed output.

## Intended evidence and interpretation

Analytic proofs remain the mathematical argument. The finite work is used to
produce small non-firing and insufficient-summary controls, and to detect
index/sign mistakes in the new representation. Full recurrence, rational
closure, and actual integer-cycle realization are kept distinct.

## Outcomes

One execution completed successfully on 2026-10-06, America/Los_Angeles, in under one second of reported tool runtime. Terminal counters: 316646 permutation/shift cases, 40319 single-cycle cases, 146 two-chord cases, 115368 anchored pairs, and 8190 binary words (747 primitive necklaces, 190 positive profiles). There were zero failed identities. The 189 profiles with minimum above one contained 45 nonintegral zero-defect controls. Exact controls and counts are in results/order-controls.json. The bounded domains were not widened and no second execution was needed.
