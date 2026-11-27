# MICA2 bounded signed-gap pilot — preregistration

Status: preregistered, 2026-11-26 America/Los_Angeles; no new search yet. Owner MICA2; active LR02 allowance. Fixed controls passed in a minimal connector-derived source tree using unchanged evaluator blob `56e62dadf9e3809afb478493cf2896d322008c88`, unchanged check_controls blob `4cc94f882fe17c467980359622b3a5c3bb9`, unchanged word_alignment blob `ff5af6a797d56c6e8182ecc01c69b54d6bae902f`, and exact initial definitions through affine_for_parity_vector from cycles.py blob `8295b66ac1773c2700456e985a1833ed8fe13f25` (extract blob `8fb64ef34708486c2141e3295b218c456a85667a`). Python 3.13.5 standard library; no authenticated local Git/network. Control replay blob `867546150f315ad42b8e3f5dafe0f6d9bd7fcb15` exactly matches the frozen controls.jsonl blob.

## Domain and discriminator

For one actual trajectory with two length-n windows at offsets i and i+k, test descending start and first return to the initial odd count. For a strict lower-count excursion let d_j=u-u_{i+j}, Z_j=x_{i+j}-3^{d_j}x_{i+n+j}. Predict (1) Z cannot cross positive again after becoming negative; (2) first negative crossing only at a common odd step or a count-recovery mismatch with 0<Z<3^{d-1}; at depth two this means Z=2 or 1; (3) when the returned miss stays nonnegative, the root relative error strictly decreases. A strict upper-count excursion from a descending start with theta>1/2 should strictly worsen error and preserve descending order. Require full original and returned native words and survival/distinctness; explicitly label failure cases (e.g. 41/40's known crossing before the tail enters 1/2).

## Pilot design and limits

- Batch 0 (measured): three fixed seeds 11750041759, 41, 108; rows (485,306), (62,39), (8,5) respectively; first 96 shifts each, no search past n+96 steps. Measure elapsed time and exact counters.
- Batch 1: at most 17 seeds 11750041759+j, -8<=j<=8, 96 shifts each for (485,306); at most 64 deterministic random seeds in [3,4095] from Python random.Random(2601126), plus 41 and 108, 64 shifts per seed per row (62,39), (8,5). No enumeration of a basin or exhaustive search. Seeds deliberately biased toward small starts/known control for interpretable contrasts. Stop a path at first <=2 (but retain that terminal state for failed predicates). No independent word edits, no external calls, no installs.
- Each start offset with count u and X>Y inspects at most 32 shift steps to its first return, only when first shift is a strict excursion. Record counters for count matches, examined excursions, completed returns by sign/depth, crossings and eligibility. Check recurrence exactly on every inspected nonnegative-depth prefix. Stop at 12,000 initial offsets, 15 seconds for the measured batch, 45 seconds total subsequent batch or 32 shifts per excursion, whichever comes first. Flush counters after each row/batch; at most one selected example per row for each of (depth>=2 lower nonflip, lower flip, upper nonflip, incomplete crossing), prioritize eligible least-address endpoints; keep at most six pairs total. Store seed, offset, length and exact paired prefix, gap/depth trace; selection is structural, not best-score sampling. Evaluate selected full words via frozen evaluate.py, keep exact records in owned witness shard; no substitute score. If no sign reversal, preserve counts and an explicitly unjoined depth-two CRT family separately. If crossing before survival failure, do not count as eligible. If an eligible reversal occurs, verify exact replay, compare both R and delta and ask a noncoauthor to inspect the full join.

Command from root: `python3 OWN_FILES/excursions.py --evaluator SHARED/evaluate.py --output OWN_FILES/pilot.jsonl --requests OWN_FILES/requests.jsonl`, then `python3 SHARED/evaluate.py OWN_FILES/requests.jsonl --output OWN_FILES/witnesses-01.jsonl`. Platform equivalent bounded attached execution with output flushed and checkpoints per batch. Control replay validated before this preregistration. Outcome and actual bounds appended below after execution; nothing inferred from a missing witness.



## Outcome — 2026-11-26

Completed within preregistered bounds, using Python 3.13.5 in a minimal
connector-derived package (not a full checkout; GitHub network/DNS unavailable
from the shell). No evaluator changes. All assertions and five frozen controls
passed; reconstructed control file matched Git blob
`867546150f315ad42b8e3f5dafe0f6d9bd7fcb15` byte-for-byte. No independent
review of new claims yet.

| Batch | Row | Offset checks | Count matches | Excursions examined | Eligible returns | Least eligible returns |
|---|---:|---:|---:|---:|---:|---:|
| measured | 485/306 | 97 | 1 | 1 | 0 | 0 |
| measured | 62/39 | 7 | 1 | 1 | 0 | 0 |
| measured | 8/5 | 64 | 15 | 7 | 6 | 2 |
| bounded | 485/306 | 97 | 1 | 1 | 0 | 0 |
| bounded | 62/39 | 467 | 85 | 40 | 26 | 26 |
| bounded | 8/5 | 2496 | 526 | 220 | 189 | 32 |

Total 3,228 offset checks; repeated observations across batches are not unique
witnesses. Bounded 485 sample: 16 of 17 attempted seed trajectories too short;
the sole matching window is the ONYX control, repeated from measured batch.
Neither excursion completes within the horizon. This sample is underpowered
for 485/306; absence of a returned crossing is not an exclusion.

Bounded 62/39: 13 crossings, none with eligible return; 26 complete eligible
returns include eight depth-two lower and one depth-two upper. Bounded 8/5:
32 crossings, 14 lower flips, six lower flips eligible and least, with 31
incomplete excursions. Six contrast records selected, ten evaluated window
records, including exact least and lifted alternatives where applicable.
Maximum recorded row-batch elapsed time <0.006 seconds (search only).
The upper-excursion trace stores original x-y at offset zero and the normalized
swapped-role gap from offset one; the recurrence assertion explicitly accounts
for the initial swap. Do not infer a crossing from that reporting convention.

Remote artifact blobs verified equal to local outputs:

| File | Git blob SHA-1 | SHA-256 |
|---|---|---|
| [excursions.py](excursions.py) | a774ffc94fb7e551cf13a3cb9d3b8165155e8e4f | 0ffe4ff2fc3f7db48867c95017d638ec7deeaaf95f53d208c93917990e768a70 |
| [pilot.jsonl](pilot.jsonl) | c28ba79e290ddc95a51927a5999c68264d0b6418 | 0332ddfb8a241f06c6c25b3dcbef33e857495f31c826fc12248cb32895cabf5a |
| [requests.jsonl](requests.jsonl) | 197d1d75619f6658aa249fe06f837c4fcba3f2f8 | e8d0e5fc022d39230a60b274673131284b0bb5624429b995f71d900f63ba9645 |
| [witnesses-01.jsonl](witnesses-01.jsonl) | 3030ecdf62e954dce1336c94d8743ce633eb8402 | 3dac289bb7a2ad532eab766c0e7945c95ce34bf59140a168971786c90dab7136 |

The witness shard is the unmodified shared evaluator output, not a bespoke
score table. Concurrent main write conflict during transfer was retried without
touching peer files. All four artifacts are available on main.
See [MICA2/01](../2026-11-26-lr02-MICA2-01-work.md) for proof candidates,
scope, peer challenge and next discriminating test. Clarification to its §5:
the 8/5 witness does not satisfy/test CH2-B's 485 quarter-alignment hypotheses,
and therefore does not contradict that result.

