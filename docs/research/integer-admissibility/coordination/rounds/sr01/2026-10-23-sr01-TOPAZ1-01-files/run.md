# TOPAZ1/01 fixed-row structural controls — run record

Preregistered: 2026-10-23 19:13 -0700 (America/Los_Angeles).
Owner: TOPAZ1. Round: SR01, frozen direction blob
`a7704e0af9b3ec60204eafd8dfa064523b47983d`.
Source baseline: `022564f16b79aeb146034bd3c2564b576944de62`.
Authorization: active assigned connected research; bounded supporting code under
the shared and local coordination contracts. No external jobs, installation,
Lean, trajectory basin, symbolic-word census or additional parameter rows.

## Question, exact domain, and limits

Compare Archimedean rational periodic geometry, exact denominator arithmetic,
and positive integer prefix admission on (n,u,z)=(65,41,24).

The declared numerical family consists only of:

1. the mechanical bridge L=0;
2. every legal singleton bridge L_t=1 at one t in 1,...,40 and zero elsewhere;
3. the grouped word 1^41 0^24, equivalently L_t=floor(24t/41).

Legality means L_0=L_41=0 and L_(t+1)<=L_t+a_t, with
a_t=floor(24(t+1)/41)-floor(24t/41). Rooted odd positions are
j_t=floor(65t/41)-L_t. No other words are generated. There are at most 42
profiles and 2,730 rational phase coordinates under this declaration.

For each word preserve the exact word, bridge, all 65 translation numerators,
common reduced denominator, minimum root, odd-coordinate spacing, and all 65
least positive forward-cylinder addresses. Check the first address exceeding
1152 and the first prefix admitting no element of the complete carrier
{m:1<m<=1152, m=7 or11 mod12}. This is finite-word admission, not a trajectory
search; at most 42*65*192 membership comparisons. Preserve all surviving
carrier elements at each prefix. Preserve full-lap residual and least period
only if a final carrier element actually remains. Also compare every legal
singleton to the mechanical word using the predicted unit numerator change.

Fixed scalar arithmetic: D=2^65-3^41, mechanical numerator/minimum ceiling,
the exact AOP-R2 bound at m=1153, and the inequalities 2^19<3^12 and3^41<2^65.
No factoring or unbounded search. No randomness. Python 3.12.14 standard
library; exact integer/Fraction arithmetic. Wall ceiling 30 seconds; output
ceiling 2MB; no more than the listed family. Stop on invalid identity or
unexpected integer return and preserve all completed records.

## Discriminators and routing

- MECHANISM: an integer cylinder fails while rational positivity/product/spacing
  survives. Retain the same word and first failed attachment; explain by exact
  residue-height incompatibility, not a correlated statistic.
- FREEDOM: a word survives all proper capped prefixes. Retain its full prefix
  record; examine exact final closure without increasing the family.
- DOMAIN: different denominators or admission depths occur among nearby legal
  bridges. Preserve exact pairs; distinguish residue arithmetic from real size.
- NULL: all tested denominators are unchanged, or a proposed spacing conjunction
  already fails. Report that fact without treating the control as a survivor
  of an untested conjunction. The general algebraic law remains separate.
- INVALID/ACTUAL RETURN: preserve the exact failing identity or complete actual
  states; suspend dependent assertions for independent audit. Do not expand.

## Execution and evidence

Command (from the repository source mirror):

```bash
python -u docs/research/integer-admissibility/coordination/rounds/sr01/2026-10-23-sr01-TOPAZ1-01-files/controls.py
```

Use the platform managed execution session; every completed word is immediately
written and flushed to `controls.jsonl`, and progress goes to stdout and
`controls.log`. `summary.json` is final summary, not a replacement for records.
On interruption these record lines remain valid partial evidence. Exact code,
records, summary and this record will be published in the matching owned pair.

Status: preregistered; not yet executed.

## Completed primary run

Execution completed successfully on 2026-10-23; Python 3.12.14, standard
library only. Managed execution returned exit 0 without an outstanding session.
All 25 profiles and their 1,625 phase/prefix records completed within one second;
23 were legal singleton bridges. Every completed word was flushed to evidence.
The exact-product, phase/parity, distinctness, minimum-root, denominator and
singleton-unit identities all passed. All 25 passed spacing at least two.
No full-prefix carrier survivor or actual integer return was found in this
declared family. Reduced denominators were D, D/29, and D/19.

The fixed scalar calculation gives the necessary integer minimum interval
[87,867] and the 130-start carrier in the work file. Raw evidence remains
`controls.jsonl`; `summary.json` and `controls.log` give summary/progress.
These are candidate evidence pending independent review; no new row or family
has been authorized by the completed run.

## Independent saved-evidence validation — preregistered

Reviewer `/root/independent_review` authored `verify_controls.py` without
importing the generator. It reconstructs the same 25 controls from zero-gap
edits, solves the affine fixed points by propagating 0 and 1, checks rational
states directly, lifts prefix addresses by their two dyadic extensions, and
checks each saved carrier intersection by actual parity filtering. It verifies
the fixed summary, integer interval/progression and named table rows. This is
validation of the exact saved domain, not an expanded search. Bound: 30 seconds,
standard library, one process, output at most 100KB. It writes flushed JSONL
to stdout and does not overwrite original data.

Command from the matching artifact directory:

```bash
python -u verify_controls.py
```

The parent captures its complete output as `verification.jsonl`; terminal
acceptance/failure and exact checked hashes will be retained there.

Validation outcome: exit 0; 25 profiles, 1,625 rational phases, 1,625 prefixes,
all saved carrier intersections and summary/table checks passed. Complete
flushed output is `verification.jsonl`; its terminal line records exact input
and checker hashes. Generator inputs were not changed or rerun.

## Canonical-completion comparison on saved actual prefixes — preregistered

Question: does the proved minimum/canonical-root identification sharpen the
unrestricted formal-suffix envelope on already saved same-row traces?

Exact inputs: the 192 traces in ONYX1/01 `traces.jsonl`, Git blob
`363a1766658396c859903b03abfc8f4aa42e49b5`, and the matching AGATE1/01
`prefixes.jsonl`, blob `71cf378ffbe7ac0a984c415c93bc9963ec207868`.
Read their existing 66 states and 65 bits per start. Do not generate a trajectory
past any saved endpoint or use additional starts. Verify the two sources agree
and check each saved transition/parity/count directly before interpreting them.

For prefix length j with s ones, define c_t=floor(65t/41). The formal canonical
word fiber is empty if an observed odd position exceeds its c_t, or if s<41
and j>c_s, or the remaining count cannot fit. Otherwise the required full-word
tail is Dm−3^(41−s)*rho_prefix. Compare it with
2^j*(3^(41−s)−2^(41−s)) and
sum_{t=s}^{40}3^(40−t)*2^c_t. Preserve the first shape failure and first interval
failure separately. Compare the combined rejection with the previously recorded
unrestricted suffix interval and descent/product witnesses. Report both the
original192-start and derived130-start scopes without changing either coverage.

Branches: complete rejection gives a fixed-row canonical-completion certificate;
strict improvements identify which earlier bound changed; equality/absorption
is retained as a null relationship; surviving prefixes are preserved with the
exact feasible interval and missing discrete/root attachment. Failure of source
agreement, recurrence or theorem guard halts interpretation. None authorizes a
larger row or word family.

Command from this artifact directory: `python -u compare_caps.py`.
Limits: at most192*66 prefix comparisons,30 seconds,1 CPU,Python standard library,
2MB output. Stream one exact per-start record to `caps.jsonl`, flush progress
to `caps.log`, and write `caps-summary.json` only on completion. Existing source
evidence remains unchanged. This is saved-data postprocessing and independent
source validation, not another trajectory census.

Disposition before implementation/execution: **canceled as duplicate**.
A material-checkpoint board refresh showed ONYX1 already undertaking this
same canonical-envelope comparison after reviewing TOPAZ1 T1/T2. No
`compare_caps.py`, `caps.jsonl`, or derived census was created or run by TOPAZ1.
Retain the analytic extrema/attainment audit and review ONYX1's eventual
evidence instead. The canceled preregistration is preserved for chronology;
it is not an executed run or a pending mandatory task.

## Cross-agent short-certificate replay — preregistered

ONYX1 has now published its canonical-interval certificate at work blob
`b62ea184e851bda89049a07c6a93de527a0ebc34` and an independent checker.
To validate the new adoption of TOPAZ1 T1/T2, execute that existing checker in
its default short mode using only the first29 states/28 transitions of the
same192 saved traces. No `--full-evidence` option, new implementation, producer
run, trajectory generation or source alteration is planned. This is a replay of
the peer's independently authored checker, not a claim of a third independent
implementation.

Exact inputs: `verify_cylinders.py` blob
`277481055eb37af34fd7abbbdf8200c29a3dfc66`, `cylinders.json` blob
`5acffd743a84c1e4d16de1f724128f15b68ff7c1`, and the already pinned ONYX1
`traces.jsonl`. The checker hashes its producer and run record as provenance
without executing the producer. Read those exact current files before execution.

Command from ONYX1's local artifact mirror: `python -u verify_cylinders.py`.
Limits:30 seconds,5,376 saved transition checks,standard library,stdout<=100KB.
Capture stdout in TOPAZ1's `onyx-short-replay.json`; leave all peer files
unchanged. Any discrepancy blocks uptake of the new28-step claim, not the
already checked complete65-step exclusion.

First replay attempt: exit 1 during JSONL parsing, before certificate validation.
The local source mirror had an extra trailing blank line introduced during file
transfer; this was not present in the published peer evidence. The complete
failure is preserved in `onyx-short-replay-failed.txt`. Removed only the extra
newline from each of the five local peer mirror files after confirming that the
resulting Git blob hash exactly matches its pinned published source. No peer
repository file or mathematical evidence was changed. Repeat the same default
short-mode command within the original limits after this input-copy repair.

Second replay outcome: exit 0, status ACCEPT; 192 starts, 5,376 transitions,
maximum first rejection 28, unique last candidate 223, and 62 boundary-zero
rejections. The tampered-transition control was rejected. Later states and bits
were not used and no trajectory was generated. The complete unchanged checker
stdout is `onyx-short-replay.json`, with exact source hashes. This is replay of
ONYX1's independent checker, not a new independent implementation.

## Joint canonical/incoming comparison — preregistered

Question: does T7's common completion stratum strengthen the independently
relaxed canonical and incoming tests on the same saved actual prefixes?

Inputs: ONYX1 `traces.jsonl`, Git blob
`363a1766658396c859903b03abfc8f4aa42e49b5`, SHA-256
`1b49edac9e47d060be872e53e4ebaa696a97c238f401d011b1892a17e63df578`.
Use only each original candidate and its first29 states/28 bits. The complete
192-member carrier, distinctness of starts, all saved transitions and bit
parities through that boundary are checked before interpretation. No new
state, trajectory, start, parameter row or word family is generated.

First evaluate the four exact T7 upper extrema at empty prefix for least
incoming exponents e=2,3,4,5. For canonical cap c_t=floor(65t/41), the full
maximal positions are min(c_t,25-e+t). These decrease coordinatewise with e,
so the least allowed e gives the largest upper endpoint within each native
m mod9 class. Save exact numerator, denominator, integer floor and the resulting
subcarrier; do not assert that its rational extremizer has that native class.

At each j=0,...,28, s ones and y=x_j, set N=65-j, r=41-s and
E=2^N*m-3^r*y. Reject infeasible canonical prefixes first. Compare (i) the T6
canonical interval, (ii) its intersection with the union of AGATE's unrestricted
exact-incoming-exponent intervals, and (iii) the T7 joint interval union.
Only e with 2<=e<=N-r+1 and 2^e*m mod9 in{4,7} are admitted. Preserve the
first rejection of each test, required numerator and all endpoint bands at
each relevant first witness. A pass is interval admission, not exact attainment.

Record original192 and derived130 scopes; retain any newly derived carrier
only after this complete inclusion argument and exact fixed arithmetic.
Report earliest-step gains, root-only gains, and maximum rejection depth.
A gain is finite strengthening, not a complexity bound; no gain terminates
the tested comparison. Either outcome authorizes no expanded domain.

Command from TOPAZ1 artifact directory: `python -u joint_caps.py`.
Limits: 30 seconds, one CPU, Python3.12 standard library, at most5,568
saved-prefix positions and25 exponent classes per position, <=2MB output.
Write one flushed record per start to `joint-caps.jsonl` and progress to
`joint-caps.log`; write `joint-summary.json` on success. Preserve partials.

Independent validation is also authorized within the same scope: the
noncoauthor reviewer may implement a checker using full-word position extrema
and fixed-root numerators instead of the producer's suffix recurrence.
Run it once for the same5,568 positions, <=30 seconds and<=100KB stdout,
captured as `joint-verification.json`. Any discrepancy blocks the affected
numerical uptake until explained; no new producer run follows automatically.

## Root-residue coupling — six fixed extrema, preregistered

The T7 comparison completed once with exit0: 5,568 saved boundaries,
eight earlier failures versus both canonical and separate-hull tests,
three additional boundary-zero exclusions (827,835,863), and maximum
depth28 still attained uniquely by223. Full progress is `joint-caps.log`;
exact first-witness bands are `joint-caps.jsonl`. Independent validation
is pending. No repeated producer run is planned.

A subsequent analytic audit identified a stricter attachment within the same
canonical/incoming language: the rational root residue r modulo9 fixes the
parity of q-p_39 because 2^e X=1+3*2^(p_39-q) modulo9. The previous extrema
were deliberately not claimed to attain a prescribed root residue.

Evaluate exactly six analytically specified maxima, one for each r in
{1,2,4,5,7,8}, with least allowed e from {1:2,2:3,4:2,5:3,7:4,8:5}.
Let q=65-e and let a be the largest integer<=min(61,q-1) with q-a even
when2^e*r mod9=4 and odd when it is7. Use positions
min(floor(65t/41),a-39+t) for t=0,...,39 and q for t=40.
The monotonicity proof, not a word search, selects these maxima.

Verify the six full numerators, their rational root residues modulo9,
the symbolic losses from the mechanical numerator, and their exact integer
floors. Derive the resulting necessary subcarrier from the original192,
preserving its comparison with130 and127. This computes six fixed finite
sums and integer filtering; it generates no orbit or phase history, searches
no word family and expands no parameter row. The existence/sharpness claims
are analytic and require separate noncoauthor semantic review.

Command: `python -u residue_caps.py` from this directory.
Limits: 10 seconds, standard library, one process, six sums of41 terms,
192 scalar comparisons,<=100KB stdout/file output.
Save `residue-caps.json` with exact positions/numerators/losses and source hash.
A discrepancy blocks interpretation; no automatic expansion follows.

Independent validation: the noncoauthor reviewer may write
`verify_residue_caps.py` using direct polynomial composition on the six
fixed words and the residue congruence, rather than importing the producer.
One execution,<=10 seconds, same six words and192 scalar comparisons,
stdout captured as `residue-verification.json`,<=100KB.

Primary six-extrema calculation outcome: exit0; all six position lists,
root residues and symbolic losses match, with ceilings867,856,846,835,796,766
for residues1,2,4,5,7,8 respectively. The necessary carrier has123 starts,
removing791,799,827,835,851,859,863 from130. This is candidate arithmetic
pending the preregistered independent validation and semantic review.

Independent T7 validation outcome: the frozen checker
`verify_joint_caps.py`, SHA-256
`088fb20c77b100c7091329d4e291d0e3e0b504e6c4c47b22a9eec19dd24eb355`,
ran once with exit0 and ACCEPT. It independently validated 192 starts,
5,376 saved transitions,5,568 boundaries and13,494 formal exponent bands,
every first witness and the full summary. It confirms eight earlier failures,
the127-start carrier and unchanged maximum28, last223. Complete process output
(including stderr progress) is `joint-verification.log`; the terminal stdout
JSON alone is `joint-verification.json`. No producer rerun or new trajectory
was used. This closes the numerical review for Entry6 at its fixed scope.

Independent residue validation outcome: `verify_residue_caps.py` ran once
with exit0 and ACCEPT. Its frozen SHA-256 is
`bf4313c3e3c41ec8f920c65e316e19eec1c76f9b9a116888aaa81aefa9b411b7`.
It independently composed the six prescribed formal words (390 coefficient
updates), validated all exact extrema fields and192 scalar comparisons,
and confirmed the123-start carrier and every listed removed start.
The complete stdout is `residue-verification.json`. No orbit generation,
word search, expanded row or producer rerun occurred. All selected runs
and their validation now have terminal outcomes; none remains pending.
