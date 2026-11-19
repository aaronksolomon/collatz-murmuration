# TOPAZ4 fixed native-edit verification

Preregistered 2026-11-18, America/Los_Angeles, **before implementation/execution**.
Owner: TOPAZ4. Standing authorization: active SR04 and the shared connected
researcher compute contract. Class: bounded construction verification and
saved-control replay; no population census, optimization, installation or
automatic expansion. Governing work: [TOPAZ4/01](../2026-11-18-sr04-TOPAZ4-01-work.md),
initial published commit `9f599afa677e8205262632a18da57443e528dfb5`.

## Exact domain and questions

1. Read only supplied 485/306 witness ID 275 from
   `data/sr-sawtooth-returns/witnesses.json`, input blob
   `bacfd2520af8260280ea1443d162e58a28c8bcd2`. Replay its 485 steps.
   Form exactly three deterministic single adjacent swaps: the first `10`,
   first `01`, and last `10` occurrence in that saved word. Deduplicate if
   positions coincide. For each changed word calculate its least positive
   native entrance, replay the 485 actual steps, and verify the exact affine
   equation, counts, positivity, source difference and T4-B's gap.
2. Construct exactly the two words in (T4.10), using the least positive
   `t = inverse(3^306 mod 2^177)`. Replay both full paths; verify the common
   endpoint, first merger at time 3, source gap one, signed/root identities,
   survival, and exact quality discriminator `E^10 < x^9`.
3. Construct the fixed word `1001000000` followed by 304 ones and 171 zeros.
   Its normalization candidate is eight zeros, 306 ones, 171 zeros. Replay
   two explicitly fixed reduction schedules: odd rank 1 then rank 0, or
   rank 0 then rank 1 then rank 0 (ranks start at zero; reduce the whole
   available multiple of `2*3^rank`). Compare resulting words, actual
   sources/endpoints, residue invariants, total source decrease (predicted
   141), and native admission of every intermediate word. This tests
   overlapping reductions, not only disjoint swaps.

No other starts, edit positions, signatures, random seeds or horizons are
authorized by this manifest. All exact predicates use integer arithmetic.
Displayed logarithmic values are descriptive floats only.

## Outcomes and successors

- Favored: exact checks pass. Preserve exact sources, words, endpoints,
  parameters, code and compact receipts; the general proof remains analytic.
- Adverse: any asserted formula or native predicate fails. Preserve the first
  full input and failure, stop that dependent check, and correct the affected
  theorem in a successor entry before additional research.
- Null: a duplicate selected swap or coincident normalization schedule is
  recorded, with no replacement or enlarged domain. No source-scale optimum
  or target absence may be inferred.
- An unexpected qualifying 485/306 witness is preserved and fully checked
  against survival and `E^10<x^9`; it is never rejected from its label.

## Operation and preservation

Command from repository root:

```bash
python -u docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-18-sr04-TOPAZ4-01-files/verify_native_edits.py
```

Python standard library only; one process, at most 45 seconds internally,
at most 20 path replays of exactly 485 steps, and under 10 MiB outputs.
Platform `exec_command` is the connected-run execution mechanism; it returns
an interactive session if needed. The script prints/flushed progress and
appends each completed case immediately to `verification.jsonl`, with a
final `verification.json`. Partial records survive failure or interruption.
Neither verifier calls any existing generator or launches a missing-data run.

Status at preregistration: **not run**. Actual interpreter, source hashes,
counters, results and publication receipt will be appended after execution.

## Phase 1 outcome

Completed on 2026-11-18. Python 3.12.14, standard library only.
Script SHA-256: `7e37efbe18cb1acd31a0321884ceececaec80bbc901707ba8d8d8ae5c2086d9d`.
Input SHA-256: `60c0ddda27f63ab360c27fa465d0ac8e3ad464fd923a005f0c9de1026caa5636`.
Status **PASS**: 12 fixed path replays, 5,820 native transitions, three
adjacent swaps, one actual full-row merger pair, and two normalization
schedules. Both schedules decreased the same source by 141 and preserved
the same endpoint. No qualifying high-quality control occurred. Elapsed
script time was approximately 0.017 seconds; this is not a search-efficiency
claim. Exact records are in [verification.json](verification.json) and
the streamed [verification.jsonl](verification.jsonl).

## Phase 2 preregistration — supplied peer witnesses only

Added before implementing or running this phase, after the material peer
publications. This is a new fixed saved-object discriminator, not an automatic
expansion of Phase 1. The peers have settled target existence; the question
here is their position in TOPAZ4's actual local-edit components.

Exactly two entrances and claimed endpoints:

- AGATE4 W1: `417*2^63-1 = 3846146139368441511935`, endpoint
  `3842216467152293957969`; source work blob
  `9dfbee1472904c646717dc2d819354d2dfcf63d2`.
- ONYX4 W1: `23*2^94-1 = 455561934457019941162877714431`, endpoint
  `455096479164449038872094717496`; source work blob
  `663c9b1745befaf9d47ccdf95ddd53786953b6aa`.

For each supplied integer, reconstruct exactly 485 native steps without a
producer import; verify the endpoint, 306 odd sources, all 486 states above
two, nonzero miss and `E^10<x^9`. Compute the exact word, its gap residues
modulo `2*3^i`, its symbolic normal form and that form's least native source.
Test the specific prediction: each target is already normal with no initial
zeros, hence its residue class and its small-entrance edit component are
singletons. Record the actual outcome if that prediction fails; do not add
neighbor searches or replacement witnesses.

Command from repository root:

```bash
python -u docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-18-sr04-TOPAZ4-01-files/verify_peer_normal_forms.py
```

Ceilings: two path replays, 970 transitions, 15 seconds internally, standard
library only, under 2 MiB outputs. Append each completed receipt immediately
to `peer-verification.jsonl`; retain final `peer-verification.json` and exact
word/entrance parameters. Favored: verify attainment and singleton components.
Adverse: preserve any failed target predicate or normalization discrepancy
and correct the affected assertion before uptake. Null/non-firing: record
available reductions without executing a broader search. Phase 2 status at
this preregistration: **not run**.

### Phase 2 outcome and one saved-word discriminator

Phase 2 completed: **PASS**, exactly two path replays and 970 transitions.
Both published integers pass all target predicates, and both words are
already normal with zero initial zeros. Their residue classes are singleton.
Script SHA-256: `d7f0d92dfb0f0bdd7625bdc4ff58dca13697f7acda07fc5c3d807811e79c71f1`.
Elapsed script time approximately 0.004 seconds. Exact receipts are in
[peer-verification.json](peer-verification.json) and
[peer-verification.jsonl](peer-verification.jsonl).

Before the following additional saved-data calculation: read only the two
already recorded parity words and compute their longest contiguous run of
ones. Compare with the analytically derived necessary length 144 for a
small-source single-zero relocation. No path replay, new integer source,
new word generation or neighbor search occurs. One standard-library command,
under one second, writes `run-length-check.json`; a maximum at least 144
would leave that edge class unresolved, not trigger a broader search.

## Phase 3 preregistration — five supplied phases and two forced neighbors

Added before implementing or executing this phase. Source: AGATE4/01
section 6.4, work blob `62f48cece05ee65e5bff161dc5c6dc8f1866dc4f`,
plus the already accepted T4-A/C/D formulas. This closes one new fixed-cut
discriminator identified by that material peer checkpoint.

Let $x=3846146139368441511935$, $y=3842216467152293957969$.
Replay exactly these seven selected length-485 paths:

1. $(8x-1)/3$, expected endpoint $(8y-1)/3$ (phase -3).
2. $4x$, expected endpoint $4y$ (phase -2).
3. $2x$, expected endpoint $2y$ (phase -1).
4. $x$, expected endpoint $y$ (phase 0).
5. $(3x+1)/2$, expected endpoint $(3y+1)/2$ (phase +1).
6. $(8x-1)/3-1$, the forced $100\to001$ neighbor of case 1.
7. $4x+1$, the forced $001\to100$ neighbor of case 2.

Cases 6 and 7 must share the respective selected endpoint of cases 1 and 2,
and merge at shortcut time 3. Record exact sources, endpoints, words,
odd positions, affine numerators and rational roots; test 306 odd inputs,
all states above two, source below $2^{100}$, nonzero miss and $E^{10}<x^9$.
Compare words against the prescribed phase rotations of the saved W1 word.
Calculate gap residues and the zero budget left after their sum; the
predicted component sizes are 2, 2, 1, 1, 1. Check the maximum odd run in
all seven words is below 144. No other words or neighbors are generated.
Do not infer preservation of first descent from the phase designation;
record actual first-descent clocks and minima separately.

Command from repository root:

```bash
python -u docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-18-sr04-TOPAZ4-01-files/verify_phase_components.py
```

Ceilings: seven path replays, 3,395 transitions, 15 seconds internally,
one process, Python standard library, less than 3 MiB outputs. Each case
is flushed to `phase-verification.jsonl`; the full receipt is
`phase-verification.json`. Any failed parity, endpoint, target or component
prediction is retained and stops dependent uptake. A null or adverse
outcome never triggers an expanded search. Status at this preregistration:
**not run**.

### Phase 3 outcome

Completed: **PASS**, seven fixed path replays, 3,395 transitions, seven
exact target predicates and two actual mergers first occurring at time 3.
The five supplied phase component sizes are exactly `2, 2, 1, 1, 1`;
the two additional vertices have maximum odd runs 64 and 62. No domain
expansion or candidate search occurred. Python 3.12.14, standard library.
Script SHA-256:
`aef885b0b410ac9730100ec4f593f198eb7c85ccc8f1413ff9a26bffd137ced9`.
Saved-input SHA-256:
`3c7697a2dd6a0c29a8fd242fe7ddea87944264f4d5f46aba1abf6aa14d607520`.
Elapsed script time approximately 0.007 seconds. Exact entrances, endpoints,
parity words, odd positions, rational roots, quality margins, minima and
first-descent clocks are retained in
[phase-verification.json](phase-verification.json) and the streamed
[phase-verification.jsonl](phase-verification.jsonl).
