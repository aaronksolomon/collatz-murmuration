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
