# AGATE4 finite native-window run

Preregistered 2026-11-18 (America/Los_Angeles), before execution. Owner: AGATE4;
active SR04 standing bounded-code authorization. Source baseline
`bfc678963f4e0a87a70446de9f5117e6bb535c4a`; frozen direct blob
`e03941ba0186c4723d7916858ddfb6dde5c5a51a`.

## Question and exact domain

Test whether native odd-rich excursions supply a same-path 485-step window
with exactly 306 odd sources at an entrance below the automatic-quality scale.
Keep a secondary exact construction: prepend even steps to an actual segment
ending at its 306th odd source, provided total length can be 485. This does not
assume address uniformity or a return bound.

Phase 1 has four explicit positive integer seeds, in order:
27, 837799, 63728127, 670617279. These are merely selected integers; no recalled
stopping-time statistics are imported. Phase 2, only if phase 1 finds no witness,
uses x=c*2^a-1 for a in [64,72,80,88,92,96,97,98,99] and odd c=1,3,...,255,
retaining only x<2^99. Order is increasing a, then c. No new families or larger
panel are authorized by this run.

For each seed, follow at most 1455 shortcut steps, stopping at the first state
at most 2. Check all complete 485-step windows, and segments ending at their
306th odd source within 485 steps, with even padding to length 485. Each candidate
is replayed from its actual constructed entrance for all 485 steps. Required:
x>2, all 486 states>2, u=306, nonzero E, and E^10<x^9. All decisions use integers.
Also retain the exact test D^10*x<=2^4850, where D=2^485-3^306.

Ceilings: 2048 seeds, 1455 steps per seed, at most 3 million seed transitions,
120 wall seconds, Python standard library only, no installation or external model.
Stop the discovery panel at the first exact target witness. Saved-source replay,
independent verification, and algebraic analysis of that witness are separate
validation, not domain expansion.

## Outcomes and preservation

- Witness: preserve original seed, offset, padding, all 486 states, parity word,
  counts, extrema, endpoint, E and exact quality comparison; independent verifier
  must replay native arithmetic before a refutation is asserted. Next mathematical
  question is which admission/shape/recovery mechanism explains the example.
- Count crossing outside the guarded scale: preserve the smallest attained
  entrance and both bracketing counts; isolate failure of the height guard.
- No crossing/witness: report only this finite family, not a minimum entrance
  theorem. Continue the analytic arithmetic alternative and expose the missing
  same-source attachment/height implication.
- Resource limit/error: preserve completed rows and counters; no exclusion claim.

The script writes flushed progress JSONL and a result JSON in this directory;
platform execution sessions provide asynchronous monitoring if needed. Every seed
completion and any target witness are checkpointed. Command from this directory:
`python native_windows.py`. Interpreter identity is recorded by the script.

Status: preregistered; not yet run. Outcome will be appended after execution.

## Execution outcome

Completed with the first exact witness after 74 seeds, 41,670 seed transitions,
6,228 complete windows, and one full-signature window. The successful seed is
139*2^64-1, window offset one. Discovery stopped immediately; the panel is partial.
Python 3.12.14; recorded elapsed 0.03996433099746355 seconds. No resource limit hit.
Exact result and all 486 states: `result.json`; flushed seed trace: `progress.jsonl`.
Independent fixed-data checker: `verify_witness.py`; receipt: `verification.json`,
PASS on 27 checks. The checker imports no producer code. It verifies exact quality,
survival, first descent485, native least residue and seed parameters. No new search
was performed by validation. The ordinary-scale existence branch is attained;
next work is analytic mechanism analysis, with no domain expansion.

## Fixed-witness follow-on validation

The independently authored `verify_plateau.py` replays five algebraically
prescribed windows through W1, both immediate outer boundaries, and the q=1
native lift. This is saved-control verification, with no seed search. It also
checks all 484 proper-prefix coefficient inequalities and the full contraction.
`plateau-verification.json` reports PASS on 25 checks. Command: `python
verify_plateau.py`. The analytic statements and complete appended assembly
were independently accepted in `plateau-review.md`; exact reviewed hashes are
recorded there. The original discovery result and initial receipt are unchanged.

## Fixed phase/merger validation

The separately authored `verify_merger.py` replays exactly the two prescribed
entrances (8*x-1)/3 and (8*x-1)/3-1 from the saved W1. This is fixed-object
verification under the original validation scope, with no discovery panel,
domain expansion, producer imports, or external computation. Command:
`python verify_merger.py`. The `merger-verification.json` receipt reports PASS
on 35 exact checks, including first synchronized merger at step three, both
485/306 signatures, survival, strict quality inequalities, common endpoint,
and common canonical-cut data. The edited entrance is also four times the
original saved seed, giving the even-prefix completion identified in §10.

`merger-review.md` independently accepts the unconditional construction and
keeps fixed-cut isolation conditional on TOPAZ4 T4-A. The final mathematical
assembly through §§10–11 was independently accepted at SHA-256
`6d0b9e69b2413bb143ea7d5011182bdabd2d8c3b3aa2ed82a63da6c29ea1ecbb`;
the appended disposition is in `plateau-review.md`. The original `result.json`
remains byte-for-byte unchanged at SHA-256
`377f36e33cfbb473a88e587198ca19b8f124b4ec64542198d13dc01e33949505`.


## Pinned peer-proof verification

The later lead uptake checks three already supplied finite arguments rather
than running a new source panel. `onyx-geometry-review.md` independently
checks G1–G3, their exact row-power comparison and both displayed short
guard counterexamples. `jasper-envelope-review.md` independently checks
J4.14–J4.21, with eight fixed rational/integer comparisons reproduced by
the standard-library fragment printed in that review. It inspects the prior
finite checker/receipt without rerunning the 1,128,330-seed verification.
`quartz-transfer-review.md` is a semantic probability/Fourier review with no
new numerical execution. The three reviews pin the exact peer source blobs
and retain their native, conditional and finite-horizon scopes. No producer
output, saved native trajectory or earlier receipt was altered.


## Final native-scope checks and return

`topaz-components-review.md` audits the declared normal-form/component and
coordinated-edit proofs and inspects the owner's fixed-target receipts; it
runs no duplicate phase experiment. `jasper-endpoint-review.md` independently
checks J4.22–J4.25 and contains tested reproduction code for 23 fixed checks
on W1 and the two supplied short native/rational controls, with no search.
The existing ONYX4 assembled G4–G6 review was read at its pinned commit;
no new computation was needed for that uptake. `final-delta-review.md`
accepts the assembled mathematical scope through §13. These are fixed-source
validation and semantic review; the discovery domain was never expanded.
The invocation returns with no running experiment and no selected further
source panel. Exact continuation and source cutoffs are in work §14.
