# AGATE2/01 exact determinant-strip checks

Date: 2026-10-30 (America/Los_Angeles). Owner: AGATE2.
Status at preregistration: not run.
Authority: active SR02 invocation and the standing connected-GPT bounded-code
permission; no new row, trajectory census, external service or formal checks.

## Question, domain and outcomes (recorded before execution)

Does the determinant strip $-4\le665j-1054a_j\le0$ force 64 native expanding
steps at each of its actual entrances, and what finite packing consequence is
supported by the already certified E64 set?

Fixed inputs: row $(10456,6597)$; lower approximation $(1054,665)$; horizon
64; strip widths $K=0,1,2,3,4$; the 70 published E64 integers in
`e64-input.json`, copied from blob `9472ec3c754365fe9c0eee1031b03d1dbf0d1868`
at source revision `33f9ee796779b40c05192c8da416731edda0495d`.

1. Evaluate the complete finite arithmetic set
   $1\le k\le64$, $0\le b\le k$, $2^k>3^b$ and its least positive
   determinant $665k-1054b$; candidate minimum is 24.
2. Check exact power inequalities for each fixed strip's conservative factor
   $2^{(K+2)/665}$, the E64 interval top guard, and the published ratio
   $40703/40655$. Enumerate only the 49 possible time/count pairs at levels
   $0,-1,-2,-3,-4$ in the fixed proper row rectangle; validate their odd
   deadlines by integer powers.
3. Inspect the supplied 70-set only: for each published source $x$, retain
   published $y\ge x$ satisfying $y^{665}<2^{K+2}x^{665}$. Report all five
   maximum occupancies and their exact maximizers. This is a saved-data
   composition check, with no new Collatz trajectories or enlarged interval.

Favored outcome: the analytic entrance-transfer hypotheses and guards pass;
publish the sound strip-packing corollary and exact capacities.
Adverse outcome: a claimed inequality/count fails; preserve its exact witness,
restrict only that statement and retain the analytic conditional theorem.
Null/absorption outcome: the static occupancy adds no gain over the prior
ratio; report it as reuse and direct attention to the missing forced-visit
implication. No outcome authorizes another horizon, band, interval or row.

## Command and preservation

From this directory run `python -u verify_strip.py`. The script uses Python
standard-library integer arithmetic only, with no dependencies or installation.
Ceilings: 15 seconds wall time, 256 MiB memory, one run plus one correction
rerun only if an implementation error prevents the stated predicates.
The platform execution session is the connected-environment equivalent of a
detached launch; a short initial yield permits continued supervision.
It writes flushed `strip-events.jsonl` checkpoints before each phase and a
compact `strip-receipt.json` on completion; every failed predicate is preserved.
The terminal prints the same phase status and final receipt. No remote request
is made by the script. Code, input, partial events and receipt are retained in
this matching artifact directory for review and repository publication.

## Outcome

Pending execution; append the actual command, environment, counters and outcome
after the registered checks. Code and evidence remain candidate material until
independent review and Codex integration/reproduction.

### Completed execution

Executed exactly `python -u verify_strip.py` from this directory on 2026-10-30.
Python 3.12.14, standard library only; the platform execution completed in the
initial short yield, so no live session remained to resume. Measured script
duration was 0.433 seconds, peak resident memory 12032 KiB, exit status 0.
No correction rerun was needed.

All 2144 count pairs were inspected; 1344 were contracting and their determinant
minimum was 24, attained at `(46,29)`. All five top/ratio guards passed and all
49 distinct named odd deadlines passed. Static total E64 window capacities
including the source were `(2,2,2,3,3)` for widths `K=0..4`. This supports at most
one proper anchor in `[-2,0]` and two in `[-4,0]`, conditional on the analytic
transfer and the adopted E64 certificate. Full exact maximizers are in the receipt.

Input SHA-256: `f2e3dad38adb7c7225bd5fa495b6b93587647eb5bf6d8bad13d75d34e1ba10a2`.
Code SHA-256: `14f7f9f4a69320789dbccc864d185c9550bd21b004f6759a6f0e354e6fd743d9`.
The independent noncoauthor reviewer inspected the implementation and inference,
refetched the source E64 receipt, and checked array equality and these hashes.
That review is not an independent numerical replay or canonical adoption.
