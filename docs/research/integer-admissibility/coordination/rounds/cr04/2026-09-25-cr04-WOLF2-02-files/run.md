# WOLF2/02 — bounded cutoff and H5 coverage audit

Owner: `cr04/WOLF2/02`; [primary](../2026-09-25-cr04-WOLF2-02-work.md).  
Registered: 2026-09-25 07:57:21 -07:00 (America/Los_Angeles), before research execution.  
State: both preregistered phases complete; no additional execution planned in this contribution. This supports the analytic W5/coverage proof; it is not a root census or a search for a cycle or R1 survivor.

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

## Phase 1 completion

Executed exactly once on Python 3.13.5, from `2026-09-25T08:01:51.324529-07:00` to `2026-09-25T08:01:51.992798-07:00`, elapsed 0.66813 seconds. All 63,489 cutoff checks and all three fixed-row checks completed; nine explicit legal profiles checked; zero assertion failures. No changed bounds, retries or replacement search. Registration preceded execution. Code publication was `caec93c2b36821fd88d2e0931608c0fde6a80795`; output publication was `b01078ca12ed9bc46ff97a3604515c8b8259aa96`.

[Executed code](code/coverage_audit.py): SHA-256 `0dc9a65720b7fe0f58629a2cb6f372e0f1ccfeb2be41668a878f185e7b16b035`, Git blob `f5681ec18ae871a1ab71158d72ebaf0a6e94d8ca`. [Complete output](data/coverage-audit.json): SHA-256 `0d3d3d5ea1cd1ea06846d270ab716d151711cc8ebb6c916c65a4a05e85bce4ec`, Git blob `32c916d3986153094b6bd58397e7032d71b4c461`. Both published blobs match the executed local bytes.

The main H5 row `(24727,15601)` has `R=2428`, `M=1987`, histogram `(10193,5408)`, 4,858 original anchors, terminal interval `[11697,15600]` of length 3,903, and the sharp W2 limit `3*q1=57`. The displayed H5 subfamily has exactly `binom(1987,993)` profiles and affine dimension 1,986. Every named all-support sufficient global test passed; `68779` is one original candidate root in class `91 mod 108`, NOT an R1 witness.

The `(65,41)` control does NOT meet H5-GAP and its terminal corridor does NOT violate W2; those false predicates are preserved, not counted as a discrepancy. The `(485,306)` control meets the numerical gap test but remains below the declared full theorem's lower row-size hypothesis. No extrapolation from these controls is made.

## Phase 2 preregistration — changed histogram and all-core slope domain

Prepared: 2026-09-25 08:06:18 -07:00, before phase 2 execution. The analytic [W7/W8 proof and WOLF-GAP-R0 receipt](results/all-row-record.md) were published at `e1b3fd1a6f1f77a218c0e8b5ce46aed8e50bc05c`. This is a distinct, bounded check of the new record, not a relabeling of phase 1 evidence.

Domain: ONLY the three fixed core rows `(n,u)=(3585,2048),(4095,2048),(24727,15601)`. The first two exercise slopes above the old `8/5` boundary and are not asserted to satisfy the near-critical global-screen hypothesis. No extra rows or parameter search.

Predicates: build W7-SCHED and the NEW histogram `c1=R+floor((R-1)/2)`. Construct first, last and alternating coordinate selections in its `R-1`-cell hypersimplex. Check exact legality, complete rise set, original anchors, terminal gap, common histogram, all interior original-corridor lengths three/four, and the one long terminal corridor. Check the exact mechanical numerator, `4*m_mech<2^e`, `d>3*r`, source count/dimension, and literal W8 sufficient screen/window tests. Require all W8 tests only on rows satisfying `u*D<=3^u`; keep any false preliminary tests on the other rows as negative controls, not failures of W7.

Command: `python code/all_core_record_audit.py --output data/all-core-record-audit.json`. Standard library only; it may import the already published phase 1 integer horizon helper without re-running phase 1. Code is published before execution. One invocation, at most 45 seconds, at most 15,601 odd phases in any row, no root or LP search, no installs/external jobs. Checkpoint each completed row and preserve any failed assertion with exact partial output. Expected artifacts: `code/all_core_record_audit.py`, `data/all-core-record-audit.json`; append terminal receipt after execution. This does not upgrade author checks into independent review of W7/W8.

## Phase 2 completion

The preregistration was published at `6d67f0fe29ce9598e3c399da344f48f2caf370a9`; code was published at `ec726782b152becfd69abde87d2f29e55d4719de` and checked byte-for-byte against the local executable before execution. Exactly one Python 3.13.5 invocation ran from `2026-09-25T08:08:02.743779-07:00` to `2026-09-25T08:08:03.284389-07:00`, elapsed 0.54034 seconds. All three original fixed rows and nine explicit profiles completed with zero assertion failures. No failed execution, retry, enlarged domain or replacement example.

[Executed phase 2 code](code/all_core_record_audit.py): SHA-256 `b2f3f7b99ac8222a37216a7024330cd675f78110fbd3f7fdf354e443522e2d12`, Git blob `e6f3618ec6f541e621f34174996dd29e4fb96f52`. The imported helper retains phase 1's code hash above; phase 1 was not executed again. [Complete phase 2 output](data/all-core-record-audit.json): SHA-256 `6eb084d96ec3c04bb29c91fa919027b9aed3c4e1ddd6b050aad7dd098a156f64`, Git blob `a8a502e19a32b479f6e5dfaf6019d589cc545ec8`, publication `5669614b28f8348af86945192f38501969781ca8`. Published bytes match the local output. A GitHub head-race rejection during output publication was reconciled without rerunning research or changing any artifact bytes.

The two above-8/5 rows verify the broader construction and uniform rejection horizon, but their displayed candidate class and several sufficient preliminary screen tests fail; these remain negative controls. No false-predicate-to-nonvacuity inference is made. At `(24727,15601)` the NEW record has histogram `(11960,3641)`, `R=2428`, source subfamily `binom(2427,1213)` and affine dimension 2,426. The same 3,903-edge terminal interval violates the exact W2 limit 57. All W8 sufficient gates and the displayed original candidate-root test pass on this near-critical row.

The six row-phase instances and eighteen profiles across both phases are evidence for their separately declared records. The infinite supply, uniform-in-row rejection and all-profile screen arguments remain analytic claims requiring independent semantic review. No cycle enumeration or claim of a nonempty full R1 relation was made.
