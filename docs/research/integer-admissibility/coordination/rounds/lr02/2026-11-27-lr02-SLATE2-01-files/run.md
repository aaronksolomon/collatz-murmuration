# SLATE2 fixed-evidence verification

Created 2026-11-27 15:53 -0800 (America/Los_Angeles), before arithmetic execution.
Owner: SLATE2; LR02 independent review under CPR1/02. Source snapshot:
`014ca91db0179c8f70b1ef5cee4d52a3a6d04817`. This is saved-data replay and
proof-checking arithmetic, not a candidate search or a generator rerun.

## Fixed domain and discriminator

- Run the unmodified common `check_controls.py` on its five frozen controls.
- Re-evaluate exactly 24 existing `lr02-v1` records: the five controls, CHERT2's
  five, MICA2's ten, and RUTILE2's four. Compare every returned field, preserve
  observed/lifted versus least records, and count discrepancies.
- Reconstruct only the published complete joined histories for MICA2's
  157-to-19 reversal (length 8, shift 11), RUTILE2's 485/306 window pair
  (seed 75128138247, offsets 16 and 52), and its 62/39 pair (seed 6171,
  offsets 1 and 69). Verify overlap, counts, endpoint-inclusive survival,
  all combined sources, first return, scaled-gap signs and reported minima.
- Inspect fixed interior windows at shifts 7 and 8 of the 157 history,
  shift 12 of the RUTILE2 485 history, and shift 36 of the RUTILE2 62 history,
  using the unchanged evaluator. Mark the actual entrance/lift, changed count,
  first minimum, minimum odd source, suffix/endpoint, RU2 debt and strip.
  At most four derived window records; no scan for new candidates.
- Apply the original RU2 sparse envelope to these fixed windows, the three
  frozen native controls and CHERT2's two merge pairs, using only checkpoint
  sizes 16 and 64 plus the one-block comparison. Do not rerun `arrival.py`
  or `excursions.py` main generators. Check whether the envelope adds a
  proper exclusion or only preserves the known realized path.
- Check CH2-S/M and the corrected adjacent displacement on supplied CHERT2
  records; check the exact proposed two-ended ONYX residue and root cap by
  integer arithmetic only. Do not turn ZIRCON2's eight unrun requests into a
  new witness cohort.

The favorable outcome is exact reproduction and a precisely scoped common-object
composition; an adverse result is a mismatched claim/record or exposed identity.
An inconclusive crossing envelope is retained, not counted as a successful join
or exclusion. Finite replay cannot establish generator completeness, asymptotic
separation, or the imported finite recovery census.

## Limits and environment

Python 3.12.14, standard library, local connector-derived source snapshot.
The complete unchanged `collatz/cycles.py` and `collatz/word_alignment.py` are
available; no dependency installation or scoring fork. Git blob checks passed
for 28 retrieved source/evidence files before execution. Evaluator Git blob
`56e62dadf9e3809afb478493cf2896d322008c88`, SHA-256
`944deb66f85f934c7971078c83d565894c86ad144fb3be6d585a58d7862c19ae`.

Ceilings: 24 frozen records; four fixed derived windows; three supplied joined
histories of at most 521 transitions each; at most 20 fixed envelope comparisons;
120 seconds per command, 240 seconds total arithmetic; 2 MB new output.
Progress and partial JSONL evidence are flushed per record. Stop on any mismatch,
limit or unexpected domain. No workers, external models or paid jobs are invoked.

## Commands

From a checkout root:

```bash
python3 docs/research/integer-admissibility/coordination/rounds/lr02/2026-11-26-lr02-CPR1-01-files/check_controls.py --output docs/research/integer-admissibility/coordination/rounds/lr02/2026-11-27-lr02-SLATE2-01-files/controls-replay.jsonl
python3 -u docs/research/integer-admissibility/coordination/rounds/lr02/2026-11-27-lr02-SLATE2-01-files/verify.py
```

The short fixed-data commands use the platform execution session, with persisted
per-record evidence, rather than a detached search process. No long job is needed.

## Outcomes

Pending execution.

## Fixed comparator refinement (before its arithmetic check)

The independent semantic audit identified an already paid premise omitted by
the supplied distinct-odd comparator: after the lower excursion's first odd
departure, every outgoing state is nonzero modulo three. For the fixed RUTILE2
62/39 history at shift 36, evaluate exactly the product on the 32 smallest
distinct odd integers greater than its own minimum 47 and nonzero modulo three.
Compare the resulting debt upper bound with the already computed crossing strip.
This is one exact 32-factor proof check on existing evidence, no new trajectory,
candidate or envelope evaluation. Time/output limits remain unchanged. A rejection
by this stronger elementary prior absorbs the apparent gain over the supplied
three-bound comparator and must be reported as such.

## Completed outcome — 2026-11-27

All authorized fixed checks completed. The unchanged check_controls.py passed
and its five-record output matched the frozen controls byte for byte. verify.py
re-evaluated 24 stored records with zero field mismatches, independently checked
native states/affine numerators/addresses, reconstructed three complete existing
joined histories, evaluated four specified interior windows and made 17 envelope
comparisons. Its arithmetic elapsed time was 0.0616 seconds; the control command
completed in under one second. No candidate search, generator rerun, dependency
installation, external model job or finite recovery census was performed.

The exact outputs are replay-checks.jsonl, verification.json, fixed-windows.jsonl,
joined-histories.json and envelopes.json. controls-replay.jsonl preserves the
byte comparison. The corrected CHERT2 ordinary carry and the exact two-ended
ONYX congruence/root-cap prediction passed without evaluating a new candidate.

compare_fixed.py records the fixed 62/39 interior-window table from these outputs;
its identical arithmetic was executed before saving the path-portable script.
It gives X in [107680,116807], hence Z in [4891,14018], beyond the first-crossing
strip 0<Z<729. The literal supplied correction comparator did not reject the
strip. The subsequent independent semantic challenge identified an already paid
modulo-three restriction. refine_prior.py's one exact 32-factor check gives
debt at most 5.391070360109575, below the strip's 5.405463177005934 lower endpoint.
The apparent additional crossing rejection is therefore absorbed by this
stronger elementary prior. crossing-comparison.json and prior-refinement.json
preserve both comparisons and the exact rational margin.

To reproduce the two final fixed-data summaries after verify.py:

```bash
python3 docs/research/integer-admissibility/coordination/rounds/lr02/2026-11-27-lr02-SLATE2-01-files/compare_fixed.py
python3 docs/research/integer-admissibility/coordination/rounds/lr02/2026-11-27-lr02-SLATE2-01-files/refine_prior.py
```

All scripts create new outputs exclusively; use an empty owned output set when
reproducing, or preserve prior outputs before execution. No output is overwritten.
The internal auditors made read-only analytic checks and no arithmetic runs.
Generator cohort counts and inherited finite recovery remain source-reported;
record validity is independently verified here. See the main review for exact
claim, scope, prior and scientific dispositions.
