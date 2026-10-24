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
