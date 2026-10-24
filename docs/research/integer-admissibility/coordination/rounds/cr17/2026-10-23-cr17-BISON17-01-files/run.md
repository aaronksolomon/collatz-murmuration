# BISON17/01 bounded exact fixture — preregistration and run record

**Owner:** BISON17; CR17 standing connected-research authorization after verified invocation.  
**Work:** [BISON17/01](../2026-10-23-cr17-BISON17-01-work.md), B17.1–B17.4 r1, blob 4ece43675876a15005a40dda9a8821829895df95.  
**Status at registration:** not run.  
**Purpose:** exact substitution of one fixed instance of the analytic joint-hull/forced-descent construction, not a row or word census.

## Frozen domain and predicate

Exactly one row (n,u)=(65,41), bracket (p,q)=(19,12), outgoing depth b=1 and incoming observed depth k=1. Form only the two explicit extremizer words in B17.1. The candidate root is the member of B17.17's CRT class immediately below the upper rational root.

Check the exact common-fiber positions and numerators, positive rational cyclic profiles and root minima, hull width versus M_drop, shared rational residue class, native integer incoming/outgoing states and their joint affine interpolation, true next exponent, later descent, first mismatch with the specified upper word, and the canonical-guard failure at the analytically specified depth. All arithmetic uses integers and fractions; decimal renderings are illustrative only.

## Command and limits

Command from this artifact directory: python -u validate_fixture.py fixture.json

Python 3.12 standard library only; interpreter identity recorded in output. One deterministic fixture, no seeds, two 65-step rational profiles, at most 65 actual forward steps before the first mismatch plus the fixed short observation/descent checks. No row/parameter enlargement, external calls, installations, model jobs or Lean checks. Expected duration under one second; ceiling 10 seconds and 256 MiB.

Connected execution uses the platform process runner with unbuffered progress. The script writes fixture.json at initialization and after each completed stage; interruptions leave a stage-labelled partial record. Final output preserves inputs, exact fractions, words, checks, native states, counters and interpreter.

## Declared outcomes and preservation

- **Attained:** if the exact width exceeds M_drop, verify every predicate and retain one explicit native integer survivor plus its certified later failure. Append the result to the existing work; no broader search.
- **Nonfiring bound / no chosen representative:** preserve the exact width and failed inequality. The general conditional theorem is unaffected; do not change the fixed row/depth after seeing the result.
- **Contrary arithmetic:** preserve the smallest failed identity and stage, restrict the affected analytic claim, and examine that precise formula before any rerun.
- **Execution failure:** preserve stage/status and report absence of computational evidence; analytic proofs retain their separate status.

Exact code and compact JSON evidence are delivered beside this run record. This fixture is supporting candidate evidence, not independent mathematical acceptance or a new finite exclusion.

## Outcome

Pending execution.


## Completed execution — 2026-10-23 America/Los_Angeles

**Status:** completed, exit code 0. Python 3.12.14, standard library only. The exact command above ran once through the connected process runner with unbuffered stage progress and persisted partial JSON checkpoints.

**Counters:** one predetermined fixture; two rational profiles, 130 rational transitions; first actual upper-word parity mismatch at physical index 3. No parameter or row enlargement. The original proof stands independently of these substitutions.

**Outcome:** attained. The class is m=19 mod 288; its selected interior representative is m=595. The native observed path is 793 -> 1190 -> 595 -> 893. Its actual continuation from 595 is 595 -> 893 -> 1340 -> 670 -> 335, with next accelerated exponent 3 and a smaller next odd state. The canonical deadline is violated by prefix length 4. Exact hull endpoints and the joint interpolation coefficient are in fixture.json.

**Nonfiring subtest preserved:** the optional subunit formal-return-gap condition does not fire on this fixture: the gap is 14304053971943379585/4611686018427387904 > 1. The forced-descent certificate does fire; no inference from the nonfiring bound or larger-row computation was made.

**Durable artifacts:** [validate_fixture.py](validate_fixture.py), code blob c367ca83bd499ed0103dc6c3dfee4699823727b6; [fixture.json](fixture.json), evidence blob 459f881defc90d2d71ca6c83caa4549745212251. All named artifacts were read back from main and verified against the local source/result. Evidence remains candidate supporting computation pending Codex reproduction or independent verification.
