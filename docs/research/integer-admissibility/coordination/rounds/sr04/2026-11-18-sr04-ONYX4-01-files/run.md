# ONYX4 bounded native construction run

Status: preregistered before execution, 2026-11-18 America/Los_Angeles.
Owner: ONYX4, claim token c76e615b90c6b07997fd1e46c038e9bb.
Source baseline: 9c868d2354c4e097cb36152c05dbd34fb3a4b304; initial direction ed3139fe328f45124197d709fad35d371e1d5483.
Authority: active SR04 connected-researcher bounded-code allowance.
Environment: Python 3.12.14, standard library only; no installation or external model.

## R1: first odd-run construction

Question: does the simplest native entrance family x=2^a q-1 already join
the complete 485/306 signature to the small-entrance automatic-quality interval?

Domain fixed before execution: odd q=1,3,...,1023, and a=99,98,...,1,
in that order; retain x>2 satisfying D^10*x <= 2^4850,
where D=2^485-3^306. At most 50,688 starts and 24,583,680 native
transitions; at most 90 seconds; terminate at the first verified target.
This is a bounded generating-family test, not an entrance census or proof of
nonexistence. A prefix with a odds is native because
T^j(2^a q-1)=3^j*2^(a-j)*q-1 for 0<=j<=a.
No tail word, tail count, return or survival is presumed.

Predicate: replay all 485 actual steps; count odd source states; require count306,
all486 states>2, nonzero error E, and exact E^10<x^9.
Record exact entrance, endpoint, states, word, extrema, error, count and
integer comparisons. Record any exact return separately as a contradiction
requiring audit of the prior, never silently discard it.

Controls: replay the published forced-rise witness id275 and verify its saved
word/count/endpoint; its quality must fail the strict 0.1 test.
Command from repository root:
`python -u docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-18-sr04-ONYX4-01-files/native_probe.py`

Operation: platform exec session (equivalent asynchronous managed process);
progress is flushed and appended to progress.jsonl every completed q and on
every material outcome. The first accepted witness is written immediately to
witness.json; summary.json records terminal state and counters.
No only-in-memory evidence; no external research calls.
A 90-second ceiling is enforced inside the loop.

Outcome tree:
- Target attained: preserve witness, stop search, commission independent exact
  replay and semantic review, then analyze prefix/correction/scale mechanism.
- Exact closure: preserve same evidence and pause closure-dependent conclusions
  for independent contradiction audit.
- Family complete without target: preserve odd-count range and closest-count
  cases; examine the exact remaining tail dependency analytically. No domain
  expansion or universal entrance lower bound.
- Resource stop/invalid control: preserve partial counters and last checkpoint;
  invalid control halts all claimed conclusions, resource stop is partial only.

## Outcome

R1 completed with early success at (a,q)=(94,23), after 1,054 retained
entrances and 511,190 native transitions; elapsed producer time about0.107s.
Status: target_found, not exhaustive. The declared panel was not expanded.
The exact saved witness has n=485, u=306, all486 states>2, y<x, and E^10<x^9.
The published negative-quality control id275 passed before the search.
Artifacts: witness.json, summary.json, progress.jsonl, native_probe.py.

Independent saved-evidence replay (no new search):
`python docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-18-sr04-ONYX4-01-files/independent_verify.py`
Reviewer /root/onyx4_witness_audit reconstructed all steps and the affine
numerator independently. Receipt: independent-verification.json;
semantic disposition: independent-review.md. No recovery-envelope census
was rerun or needed by this witness.

## R2: fixed arithmetic and supplied-path mechanism checks

Preregistered after R1 and before execution. This is saved-evidence validation
and finite theorem-hypothesis arithmetic, not a new seed search.
Question: check the determinant-one endpoint-gap / closest-window corollary,
the exact coefficient-gap inequality, and two missing-hypothesis controls.
Also independently replay the supplied AGATE4 first-descent witness; this
replaces the contemplated first-descent search.

Inputs fixed: ONYX4 start 23*2^94-1 at485; AGATE4
start 417*2^63-1 at485 (work blob 9dfbee1472904c646717dc2d819354d2dfcf63d2);
smaller controls x75,n5,u3,p3,q2 and x13,n4,u2,p1,q1.
At most 979 native steps plus exact integer powers and comparisons; 10seconds;
Python standard library. No seed enumeration, randomness, installation or
resource expansion. Output: mechanism-verification.json.
Command from repository root:

    python -u docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-18-sr04-ONYX4-01-files/mechanism_verify.py

Favored: exact row inequality positive, both supplied targets obey gap and
unique-window minimum, controls demonstrate necessity of stated guards.
Adverse/invalid: preserve failure and pause only the affected lemma.
The general theorem is analytic and independently reviewed; these fixture
checks do not prove it over the full population.

### R2 outcome

PASS. The coefficient-gap integer margin is positive; both target paths obey
the endpoint dichotomy, coincide in first numerical/coefficient descent, and
have unique closest return at485. The two adverse controls fail exactly the
omitted hypothesis. AGATE4's endpoint and first-descent claim were reproduced.

Implementation accounting deviation: the script replayed the ONYX4 fixture
once more to compute the minimum odd source, so it executed 1,464 native steps
rather than the preregistered 979. This added no entrance, parameter or search;
the original code and receipt are preserved, and no repeat run was launched.
Actual runtime was below one second. Artifact: mechanism-verification.json,
with code SHA-256 and all exact predicates. The analytic result remains
independently reviewed; finite fixture success is not used as its proof.



