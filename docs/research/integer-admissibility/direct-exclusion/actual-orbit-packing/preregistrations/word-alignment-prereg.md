# Controlled word edits and native alignment

2026-11-15. Maintainer explicitly authorized this experiment after selecting
controlled changes to a word and joint measurement of its rational root and
native entrance. No external models. This is a behavioral construction probe,
not a cycle exclusion or a basin census.

## Domain and discriminator

Only the shortcut row (n,u)=(10456,6597). For each complete chronological word
compute its exact affine numerator, positive determinant D, native residue
modulo 2^n, and the positive native entrance x>2 minimizing relative endpoint
miss. Check both admissible starts bracketing the rational root; choose by
exact rational comparison, not floating precision. This optimizes endpoint P,
not a separately claimed global optimum of Q over lifts.

Measure entrance and root heights, their signed logarithmic gap, relative
endpoint error and Q_end, and alignment bonus -log2|1-root/x|. Exact rational
error orders candidates even when the bonus underflows. Retain root-gap bits
in that case; zero floating bonus is not an exact zero. Every selected witness
gets native step-by-step replay, minima, descent/recovery and actual trajectory
maps. The familiar precision gate is E*10^6<=x and E^10<=x^9; witnesses failing
it are not hard near-returns. The low odd-state gate (<1333000) is diagnostic
on all selected witnesses, necessary for any gated success. Do not discard
failed objects before learning how edits affect them. No cyclic-only restrictions,
external basins, theorem promotion or statistical independence assumption.

Primary question: can controlled word edits improve root/native placement,
and do changes to the root survive the concomitant change of entrance?
For every distinct parent/child record first changed parity, exact 2-adic
valuation of residue displacement, entrance/root shifts and exact improvement.
The first-parity/displacement relation is an implementation check of known
native-cylinder structure, not a newly discovered exclusion theorem.

## Fixed design and resource limits

Seed 2026111503. Single process, 180 seconds collection wall-clock, max 5000
word evaluations, 512 MiB memory ceiling. Stream full words and exact placement
as hexadecimal integers in JSONL, events/status every <=16 evaluations. Repeated
words may occur and are explicitly marked; distinct counts reported separately.
Stop gracefully at caps and preserve partial output. Detached screen launch;
source snapshot and one operational manifest under working_data/sr-word-alignment/.
Saved-data verification/rendering has no research search phase.

Seeds: four uniform fixed-count words; four rotations of a balanced mechanical
word; four random alternating-run words with 2,8,32,128 rise/descent pairs;
four rotations of the two-block word 0^(n-u)1^u; four rotations of
(10)^(n-u)1^(2u-n); and the previous exact-row forced-rise control (separately
labeled). Seed geometries are controls, not putative survivors of all priors.

Paired phase: 16 edits per seed, cycling adjacent opposite-bit exchange,
distant opposite-bit exchange, reversal of a segment, and rotation of the
whole word. Adjacent boundaries and other endpoints are seeded random draws.
All preserve n,u. Random comparator: 128 additional uniform fixed-count words.

Adaptive phase: retain one alignment incumbent per seed lineage to preserve
starting-family diversity. Eight generations, 12 proposals per incumbent,
cycling the same four edit types; keep the incumbent if no strict improvement.
All attempted proposals, not just accepted edits, remain in the record.
Total nominal evaluations: 21 seeds +336 pairs +128 uniform +2016 adaptive=2501.
No automatic broadening, multistart extension or new optimization objective.

## Outcome branches

- Hard precision success: exact native/affine replay and finite-gate checks;
  preserve the word, lift and actual trajectory. Identify trivial/repeated
  orbit behavior explicitly. No cycle claim unless endpoint equals start.
- Alignment improves but remains far from root: preserve lineage and rejected
  neighbors, separate increased root from decreased entrance and phase effects.
  Report attained gap and failures of gates. Export the concrete question of
  whether the same edits can preserve a small entrance; no extrapolation.
- Edits destroy constructed small entrances / no improvement: preserve paired
  examples and earliest changed parity. Distinguish predictable dyadic-lift
  damage from an unproved universal barrier. Stop at the stated sampling limit.
- Uniform words and all proposals remain poorly aligned: this sampler has not
  reached the difficult region. Report exact coverage and sampling bias; no
  support for exclusion or a universal precision law.
- Failure/resource cap: preserve partial data, diagnose implementation before
  interpretation. One repair/restart within the same 180-second/evaluation
  limits is authorized, with failed evidence preserved.
