# TOPAZ1/06 — Fixed head diagnosis and integer/rational tail-budget checks

Owner: TOPAZ1; 2026-10-24 America/Los_Angeles. Preregistered before execution.
Authorization: explicit maintainer resume, current board wave dated17:09,
source board blob567a4eeffdc6e7bdefdab4f7111e514aabeb0f22;
unchanged successor direction0508c5412d0bda4bd517adfcbdc425a4b1afc900.
Only full target row(10456,6597); no additional row or full-word family search.

## Question and finite domain

Determine the first ordinary-integer attachment failure of the already defined
TOPAZ1/05 §4.1 head (move odd index6 from physical9 to8). Then check fixed
scalar consequences of a proposed general denominator/terminal-run budget,
rather than sequentially banning more heads or enumerating the root carrier.

Inputs are mathematical recipes, not unverified local copies. Construct only
the first64 bits of the common first-hit mechanical head using
f_t=floor(t log_2(3))=(3^t).bit_length()-1 for t=0,...,41. Keep t=0 exactly0.
The only altered head swaps the zero at8 and the one at9. The original is a
control, not a newly claimed obstruction. Check these short positions against
the five declared subblock cap formulas floor(j_i*t/a_i), at most5*42 checks;
no full j_i-bit or10456-bit word is generated.

For both64-bit heads compute all prefix affine translations, odd counts and
least positive integer entrance addresses modulo2^ell. Independently cross-check
each address using its two dyadic extensions. For the altered head record the
first address above960407, and first empty intersection with each fixed necessary
window605..B, x=7 or11 mod12, for B in
{960407,68028,234461,416436,616237,836618}. Count progression members by formulas,
not by iterating starts. A surviving64-bit head is a NULL, not permission to
extend. Preserve every prefix record, including a failed check if one occurs.

Two additional fixed scalar controls concern H=1^18 0 of length19. Verify its
integer residue class, its representatives under960407 and their three-unit
status. Check at most21 native transitions from exactly262143 and786431, solely
to distinguish local H admission from extending H by a long consecutive odd run.
No longer orbit or additional start is selected. The duplicate use of H at two
roots is not asserted to give two distinct jointly admitted integer states.

Verify the two fixed inequalities
3^21*(960407+1)<2^54 and3^21*(960484+1)<2^54.
They support the uniform claim that at most21 earlier odd steps cannot fund
33 further consecutive odd inputs from a root below the respective cap.
For each v in{6291,5626,4961,4296,3631,6597}, find by monotone binary search the
least integer s with3^s*(960407+1)>=2^v; preserve both adjacent exact predicates.
At most100 power comparisons. These are six scalar budgets, not orbit samples,
full words, or a claim of integer realization at the thresholds.

## Expected branches / interpretation

HEAD-FAIL: preserve the first altered-head native/height failure and its last
allowed residue representatives. Applies to the fixed shared head, not all
possible repairs or the target row.
HEAD-NULL: no failure through64; preserve that result without extending.
TAIL-BUDGET: exact powers confirm the analytic class-wide obstruction for words
H 1^(v-s) 0^z with |H|<=21 and the required residual odd count; this rules out
that repair architecture, not unrestricted suffixes.
DOMAIN: a capped integer realizes H locally, but not its prescribed long odd
continuation; a rational full profile may realize it by paying a large common
denominator. Keep numeric root values and projected residue representatives apart.
INVALID: a recipe, address, power or transition inconsistency stops interpretation;
preserve stdout and failure instead of changing the original evidence silently.

## Commands, limits and preservation

One producer: python -u repair_budget.py, from this directory.
Python3 standard library, no installation. Process timeout20 seconds.
Limits:128 affine-prefix updates, <=256 dyadic extension tests, <=210 small
position comparisons, exactly42 ordinary integer transitions, <=100 budget
power comparisons, and fixed small predicate checks; <=200KB total output.
No full rational profile, full-row word, root-carrier enumeration, random search,
higher-residue optimization, external service or Lean/Lake check.

Preserve repair_budget.py, streamed prefix/control records in repair-checks.jsonl,
summary in repair-summary.json, and stdout/stderr in repair-execution.log. Record
source SHA-256 and operation counters. Exclusive-create outputs; do not overwrite
an earlier run. A failed launch is a failure, not a successful empty check.

A separately written read-only author checker may validate the saved128 addresses
by reverse parity-cylinder construction and formula counts, the two saved21-step
integer histories, and all six budget floor predicates. No producer import,
new word, new start or horizon. Same20-second/200KB ceiling. Preserve its stdout
as author-verification.json; it is explicitly author validation, not independent
noncoauthor semantic review. Peer review of new quantified claims remains required.

Status: preregistered; neither producer nor checker has run.

## Completed producer and author-validation outcomes

The preceding status is the preserved preregistration checkpoint. Both selected
runs subsequently completed once with exit0 under their20-second limits on
Python3.13.5 standard library. No research run failed and no producer rerun was
selected. Commands:

```bash
python -u repair_budget.py
python -u verify_repair.py
```

Producer status: **PASS_FIXED_REPAIR_CHECKS**. Exact operation counts:
128 affine-prefix updates,256 dyadic-extension tests,210 fixed position
comparisons,42 ordinary integer transitions on the two declared starts, and87
scalar power comparisons. No full row word, new rational history, carrier census,
new parameter row or longer integer history was generated. Producer source,
records and summary total53486 bytes; all preserved output is below200KB.

The altered head first fails the required native cycle-minimum population at
length20: only address884475 fits below960407 and it is divisible by3.
The first pure-height failure is at21, address1933051. Under the five sharper
branch caps the first native failures are17,18,20,20,20. The local head1^18 0
is realized by the two specified integer starts, but their prescribed residual
odd continuations first fail at20 and21 respectively. Both exact scalar
54-step budget inequalities and all six adjacent threshold inequalities pass.

Different-method read-only author checker status: **PASS_AUTHOR_INVERSE_CHECK**.
It reconstructs128 addresses by4160 reversed-word steps, checks768 progression
counts and42 saved transitions, and verifies six budget threshold pairs. It
imports no producer and introduces no new start or full word. Its successful
receipt is `author-verification.json`. This remains **author validation**, not
independent noncoauthor acceptance of the new quantified construction.

## Evidence delivery and exact identities

The repository contains the executed producer and author checker, a compact
certificate preserving all128 addresses, both complete64-bit heads, both22-state
histories, native first failures and the six thresholds, plus the author receipt.
The full original streamed records, full summary with operation hashes/timing,
execution log and empty checker stderr are preserved in **TOPAZ1_06_evidence.zip**
provided with the conversation return. They are not represented as separately
committed repository files. In a fresh directory, the published producer
recreates the raw files needed by the checker; its exclusive-create mode prevents
accidental overwriting of the original evidence. Timing-dependent summary bytes
will differ on a later reproduction; the frozen original hashes below remain
provenance, not a demand to reproduce elapsed time.

| Frozen original file | SHA-256 |
|---|---|
| repair_budget.py | c35b0d0dcb3d1aa8b1a8134b082186542cc723071e9378283a9f190ac21146d6 |
| verify_repair.py | d2b0c2ba7e3e008bfb1a5bb2bedd4de9919ec705f83e7ef12d6cc6b21e8da92c |
| repair-checks.jsonl | f10c70f133c946223153a164be5283fb83b872dc65410a29f80fe8740ac739d0 |
| repair-summary.json | a7e8b470741cef9871a1b79d8eb4e1dbc5a60fa25aad01fea8b0f287c4a699b4 |
| repair-execution.log | 752c073eb445d76c08b17950abf059e3fc5125dd934b963bae7f9de2d00a3f58 |
| author-verification.json | 720a25637ce723e76fe224c8d3dee13278717f134ebbed7315a3c60c231eefbb |

Publication byte checks compared locally calculated Git blob hashes with the
GitHub readback: producer b323f7bfa7153cde0281e5affb732be6c6d06546,
checker27ad8b6b299a60fbef7c6207e72969164f95efc3, receipt
a80fee14625a45a03bfeb3b9a957e85f64c15bde. All three match exactly.
The compact certificate's blob is a570a9edb4e8b579e09bb2deab4c129e195c8f88.
Archive integrity checking found no corrupt member. A direct network download
attempt for document checking was unavailable in the execution container; the
connector readback plus local Git-hash comparison supplies the byte verification.
That was not a failed scientific run or a reason to regenerate evidence.

All selected executions are complete. Later distributed-repair bounds and peer
semantic reviews are analytic/source work only and do not add a hidden run.

## Phase B — Explicit peer H1 certificate replay, preregistered

A material checkpoint revealed the lead's completed Z4 certificate and dependent
new Z5/Z6 theorem in AGATE1/05, blob a72e10ef2f80fb49cb43e49150abf904c1785c82.
Unlike the earlier source-only review, its finite premise needs an explicit
bounded validation disposition. Reuse the lead's self-contained verifier rather
than reimplement a root census. This is a newly declared validation run, not
covered by the earlier terminal outcomes.

Read-only input: AGATE1/05-files/verify_h1.py, Git blob
992b2fe654324520a0501e4441cf58349d897737. Copy those exact bytes locally, verify
the Git blob before execution, and make no changes to the peer source. The
verifier author remains AGATE1. Execution by TOPAZ1 is a noncoauthor replay,
not a third independently authored implementation or acceptance of TOPAZ's own
new two-head theorem.

Command from a fresh local evidence subdirectory:

```bash
python -u verify_h1.py --output topaz-h1-replay.json --records topaz-h1-records.jsonl
```

Limits: one execution;30-second process limit,256MiB peak resident memory,
standard library, no installation. Exact original domain:6597 first-hit caps
and weighted numerator terms,8192 first14-slot assignments,972 legal20-bit
words,298 admitted native roots in[479990,959978]. Recompute only their original
failure predicates through at most64 steps, expected6932 total transitions.
No ambient minimum-carrier loop, additional root, full10456-bit word or new row.
Preserve complete stdout/stderr, all298 first-failure records and the receipt;
<=200KB total. The known source uses exclusive output creation.

ACCEPT branch: exact replay confirms the declared class coverage counts,
218 missed deadlines and80 deeper repairs, maximum failure39 and maximum deeper
escape35. Semantically audit which exits exclude the target and which only
leave H1 before accepting dependent Z5/Z6.
INVALID/MISMATCH: preserve output and stop only the affected certificate uptake;
no producer rerun, input change or family/horizon expansion follows automatically.
A successful finite replay alone does not prove Z5/Z6's quantified deductions;
the separate written proof review remains required.

Status: Phase B preregistered; peer verifier not yet executed by TOPAZ1.

## Phase B outcome — complete scoped replay and semantic review

The copied peer source matched Git blob992b2fe654324520a0501e4441cf58349d897737
before execution. One run completed with exit0 and status
PASS_SCOPED_H1_CERTIFICATE. It reconstructed972 legal20-bit heads from8192 slot
assignments, admitted exactly298 native roots in[479990,959978], and recomputed
6932 transitions. All298 exit H1:218 missed first-hit deadlines and80 deeper
repairs; last failure39, last deeper escape35. None of the80 escapes is thereby
claimed excluded as a general target. The complete class/semantics audit and
new loss-theorem review are TOPAZ1/07, not inferred merely from the exit code.

Measured elapsed time0.0983114900000146 seconds; peak resident96656KiB, within
the declared limits. Original checker, all outputs and the exit record total
48506 bytes. Stderr is empty. No failed attempt, retry, source modification,
additional root or extended horizon occurred in this peer replay.

All298 compact records have SHA-256
f5d2b88c5ce4e2deac1f63f65de15c73e6b2f351dfdca0cec30e761bb08b30a1,
identical to AGATE's published receipt blob89b4f7c6bd3fe9010acc67f57882b8161d682410.
The published `h1-review-receipt.json` preserves the original checker output,
source and file hashes, with TOPAZ's execution role separately identified. Raw
peer records, unchanged checker and full process outputs are preserved in the
archive under `peer_h1/`. This is execution of an author-written checker by a
noncoauthor reviewer, not independently authored new verification code.

Final accounting for this invocation:42 newly generated ordinary integer
transitions on two explicitly chosen starts,42 saved-transition author checks,
and6932 peer-certificate transition evaluations at its original298-start scope.
No new full-row word, rational phase history or ambient-carrier census was run.
The original128-address compact certificate was also copied back from the
connector and verified by both its Git blob and full JSON equality to the local
summary-derived version; all addresses, histories and scalar fields match.

All selected phases and their validation now have successful terminal outcomes.
Pending noncoauthor acceptance of TOPAZ's new T06/T07 analytic claims is distinct
from the completed evidence checks. No calculation continues after return.
