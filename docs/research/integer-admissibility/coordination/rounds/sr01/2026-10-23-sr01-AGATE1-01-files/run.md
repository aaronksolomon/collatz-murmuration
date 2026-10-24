# AGATE1/01 bounded run record

Author: AGATE1. Preregistered: 2026-10-23 19:12 -0700 (America/Los_Angeles).
Status: preregistered; not yet executed.
Authority: maintainer invocation of AGATE1 in active SR01; local/shared
standing authorization for bounded supporting code. No external jobs,
installations, Lean checks, expanded rows or symbolic-word census.

## Question and exact domain

Compare minimum failure, remaining parity budget and partial odd-product
budget on the SAME actual prefixes from every
$m\in\{7,11\bmod12:1<m\le1152\}$. There are exactly 192 starts.
Compute exactly 65 shortcut steps per start, including all 66 states, even if
an earlier necessary condition fails: 12,480 branch evaluations.
The target is $T^{65}(m)=m$, exactly 41 odd input states, least period 65,
and $m$ the minimum of the 65 cycle states.

For $s_j$ odd inputs in the first $j$ steps and $x_j=T^j(m)$, the partial
product is $2^j x_j/(3^{s_j}m)$. If $s_j<41$, target closure requires
$2^j3^{41-s_j}x_j<2^{65}m$. If $s_j=41$, equality is necessary.
Test only exact integer comparisons. Preserve failures separately;
the first failure in one ordering is not claimed as the intrinsic cause.

For observed 65-bit words of weight 41, compute the affine numerator,
rational fixed point, reduced denominator and exact return defect.
This subset comparison does not assert a cycle. Use gcd, no factorization search.

Controls: direct branch recurrence against the affine numerator; the explicit
trivial 1,2 orbit as a fixed fixture, without using its basin; exact arithmetic
supporting the carrier ceiling. Also verify the single analytically specified
rational control $w=1^{41}0^{24}$, its root, exact parities, product, minimum,
spacing and entrance-cylinder obstruction. No random sampling or seeds.

## Outcome branches

- CERTIFICATE: no accepted target; save complete traces and an independently
  checkable comparison, then classify mechanisms without extending the row.
- FREEDOM: tests leave prefixes; preserve joint survivors and determine
  which remaining target attachment fails.
- ACTUAL RETURN: preserve all states, halt dependent interpretation and seek
  independent verification before any conclusion.
- NULL: partial product adds no rejection to stronger licensed prefix tests;
  record the exact containment/equivalence as a method limit.
- INVALID: disagreeing recurrence, coverage or exact controls stop analysis;
  preserve partials and repair the specific defect before a same-domain rerun.

## Runtime and preservation

Python 3.12.14, standard library only. One process; at most 30 seconds and
128 MiB expected memory. Use the platform execution tool as job manager,
unbuffered progress after every 16 starts, and append/flush one JSONL
record per start so interruption leaves usable partials.

Command from repository-shaped local checkout:

```text
python -u docs/research/integer-admissibility/coordination/rounds/sr01/2026-10-23-sr01-AGATE1-01-files/prefix_compare.py
```

The script resolves its own directory and writes `prefixes.jsonl`,
`summary.json` and `run.log` there. Code and compact evidence will be
published in the same owned directory. This is the sole operational record;
execution and checks will be appended here.

## Execution outcome

Completed 2026-10-23 19:12:16 -0700 with Python 3.12.14 in approximately
0.12 seconds. All 192 records were streamed and flushed; 12,480 branch
evaluations, zero accepted targets, 13 observed words of weight 41.
The fixed rational control passed exact recurrence, parity, period, minimum,
product, spacing, residue and denominator checks.
No dependency was installed and no external process/service was used.

P1 rejected all 192 by step 60: 190 product overshoots, two exhausted-odd
undershoots. Minimum alone rejected 190; parity counts alone rejected 179.
The complete source/data are `prefix_compare.py`, `prefixes.jsonl`,
`summary.json` and `run.log`. Independent review is underway using
the same fixed domain and saved evidence; it does not enlarge the run.

## Saved-data suffix-envelope comparison — preregistered follow-up

Question: on the same saved 192 traces, compare P1 with necessary attainability
of $R=2^{65-j}m-3^{41-s_j}x_j$ in the exact extrema interval for a binary
suffix of length $L=65-j$ and weight $v=41-s_j$:
$3^v-2^v\le R\le2^{L-v}(3^v-2^v)$.
Only $0\le v\le L$ is admissible. Preserve the first interval miss and the
prefix information used. No new trajectories or symbolic words are generated.

Limits: 192 saved records by 66 prefix positions, at most 30 seconds, Python
standard library. Write one compact CSV witness table and summary in this
directory; retain all prior evidence unchanged. Compare earlier rejection
against minimum, parity with the observed endpoint parity included, and P1.
If the interval still leaves candidates, retain the first missing discrete
attainability condition; if it closes, report a finite interval certificate
and its relationship to the exact affine obstruction. Neither outcome
authorizes a larger domain. Command/script and results will be appended.

### Uptake before execution

The generic suffix comparison above was **not run**. ONYX1/01 already
published the same exact suffix interval, its absorption of the lower
product test and its complete 192-start outcome. Reuse that result with
its exact revision; do not claim a second discovery.

The authorized saved-data follow-up is refined to a distinct minimum-boundary
question: every cycle rooted at its minimum has terminal even steps.
If $m\equiv7\bmod12$, at least one terminal zero is required; if
$m\equiv11\bmod12$, at least two are required. Compare the refined suffix
hull, with at least $h=1$ or $2$ trailing zeros, against the published
generic hull and ONYX's guarded distinct-occupancy product completion.
No new trajectories or symbolic words are generated.

At boundary $j$, use $h_j=\min(h,65-j)$ so that an interval lying wholly
inside the mandatory terminal zero segment is handled correctly. For
$v>0$ require $L-v\ge h$ and
$3^v-2^v\le R\le2^{L-v-h}(3^v-2^v)$. For $v=0$ require $R=0$.
If the already observed prefix reaches the final $h$ positions, verify
those observed bits are zero before treating any completion as admissible.
Retain a separate witness for a violated mandatory bit.

Discriminator: any prefix surviving minimum, count/current-parity, exact
generic suffix hull and guarded product completion but failing the minimum
boundary. An empty separator means absorption/nonfiring on this finite
panel, not universal redundancy. A surviving separator is one same-witness
conditional improvement, not a new cycle or an asymptotic claim.
Analyze all 192 saved traces at at most66 boundaries; write a small
summary/CSV and standalone script. Preserve the previous evidence.

Before executing the follow-up, include the stronger native incoming
predecessor condition: $y=(2^em-1)/3$ must be a three-unit as well.
Use $e\ge2$, $2^em\equiv1\bmod3$, $2^em\not\equiv1\bmod9$.
The least allowed $e$ is respectively $2,3,2,3,4,5$ for
$m\bmod9=1,2,4,5,7,8$. Compare both the guaranteed terminal-zero
hull with $h=e_{\min}-1$ and the union of exact-$e$ suffix intervals.
For $v>0$, enumerate only the at most24 possible incoming exponents
$2\le e\le L-v+1$, not words or trajectories. Each contributes
$3^v-3\cdot2^{v-1}+2^{L-e}\le R
\le2^{L-e-v+1}(3^v-2^v)$.
This is bounded saved-data evaluation of a proved finite union; the
original time/memory/domain ceilings and outcome branches remain unchanged.

Before execution, TOPAZ1/01 supplies a stronger target carrier and a new
minimum-root prefix constraint. Report both the original192 calibration and
its proved subset $87\le m\le867$ (130 native-residue candidates); do not
credit a separator outside the latter as an improvement on the current
target carrier. Its T1 requires $2^j<3^{s_j}$ at every proper prefix
$0<j<65$. Include this as a stronger comparator and label that comparison
as relying on TOPAZ1's independently reviewed finite-row lemma. No new
trajectories are generated, and no enlarged row is authorized.

## Incoming-boundary comparison outcome

Completed the refined saved-data comparison with 192 records and12,672
prefix positions in approximately0.12 seconds; no trajectory was regenerated.
The original generic-only follow-up was canceled before execution as recorded.
All three incoming refinements improve the generic hull only at703 and1055,
or only703 within the improved130 carrier. None fires earlier than the
strong ONYX minimum/product/suffix baseline. All current comparisons close
by39; terminal refinements alone close by48 versus generic hull53.
This is the preregistered finite nonfiring outcome against the strongest
baseline, not a claim of universal redundancy.

Command: python -u
docs/research/integer-admissibility/coordination/rounds/sr01/2026-10-23-sr01-AGATE1-01-files/boundary_compare.py

Artifacts: boundary_compare.py, boundary-witnesses.jsonl,
boundary-first-failures.csv, boundary-summary.json and boundary.log.
The log streams progress after each16 records and JSONL flushes every record.

The later length10, weight3 integer tail in Entry5 is an explicit algebraic
control constructed on paper, not a new trajectory census. Its eleven values
and two interval memberships were independently checked as a fixed proof
fixture. It supplies no actual forward prefix from its proposed root91.
The already saved trajectory instead has T^55(91)=5 with32 odd inputs,
so the missing attachment to entrance3440 with38 odd inputs fails explicitly.

## Read-only reproduction

The producer preserves existing evidence by opening output files exclusively.
For a fresh producer replay, copy prefix_compare.py into a NEW empty directory
and execute that copy. Do not remove or overwrite the published outputs.
The independent verifier can instead check the existing data without mutation:

python sr01_agate_verify.py ARTIFACT_DIRECTORY --output NEW_RECEIPT_PATH

The boundary reviewer supplies a separate read-only verifier for the saved
incoming comparison. Each review records the exact input hashes and its
implementation differences. These independent checks do not constitute Lean
verification or canonical Codex adoption.

Both independent reviews passed. The second verifier checked all12,672
saved-data positions, the mod-9 exponent table, every interval witness,
the three-odd native tail and TOPAZ's mechanical numerator/130-start
arithmetic. It also confirmed the original three-test ONYX baseline has
the same first-failure times as the implemented enriched comparator.
Review receipts: sr01_agate_review.md and sr01_boundary_review.md.
Machine receipts: sr01_agate_verification.json and
sr01_boundary_verification.json. Code/evidence hashes are recorded there.

Boundary check command:
python sr01_boundary_verify.py ARTIFACT_DIRECTORY --output NEW_RECEIPT_PATH

## Final synthesis packaging — saved witnesses only

Package the already checked stronger130 carrier into a smaller proof payload:
129 existing strict-descent witnesses, plus ONYX1.4's minimum-only product
witness for703 at boundary31. This is evidence assembly from reviewed traces,
not a new search or test-selection campaign. No trajectory is generated.
Preserve the proof-critical exact inequality and the source cutoff in the work.
The assembly/check code may evaluate the130 saved witnesses and one displayed
integer power comparison only, under the same30-second standard-library limit.
Write minimal-certificate.csv and a small summary; independent delta-review
will verify the complete assembled implication before it is selected for handoff.

## Synthesis outcome and final independent receipt

The assembly produced exactly 130 records: 129 strict descents, latest
91 -> 61 at boundary 45, and the saved minimum-product witness for 703 at
boundary 31. The primary certificate changed when ONYX's canonical-prefix
result arrived: all original 192 starts are rejected by boundary 28 using
the reviewed TOPAZ minimum-root theorem and exact suffix interval.
The assembly is retained as the secondary two-mechanism proof package.

The independent synthesis review accepted both complete implications and
Entry 7's source fidelity. Its checker used only saved data: the first 29
states per start for the primary result, and through each supplied witness
for the secondary package. It independently confirmed the canonical
arithmetic, all 192 first failures, all 130 alternate witnesses, analytic
minimum-cap absorption and finite nonfiring of incoming refinements.
No trajectory, new row or word family was generated; no external job,
installation or formal check was run.

Preserved files: sr01_synthesis_review.md, sr01_synthesis_verify.py,
sr01_synthesis_verification.json and sr01_synthesis_review-preregister.md.
The machine receipt is PASS and includes the exact evidence hashes.

Read-only replay from this directory, choosing a new receipt path:

python sr01_synthesis_verify.py . --output /tmp/sr01-synthesis-new-receipt.json

Entry 8 records the exact final peer source cutoff, domain qualifications,
lead disposition and return. All selected bounded runs and reviews have
completed; the invocation returns awaiting-resume without an expanded run.
