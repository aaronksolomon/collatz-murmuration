# IBEX10/01 run record — SC-1

Preregistered 2026-10-02 12:40 -0700 (America/Los_Angeles), before any research
code execution. Owner: IBEX10, continuing claim in
[IBEX10/01](../2026-10-02-cr10-IBEX10-01-work.md).
Status at registration: authorized portable-tier exact check; not yet run.
Final status: completed; isolated-startup replay passed, initial operational
failure preserved below. No further execution is authorized by this record.
No central job, external service, dependency installation or paid call.

## Milestone M2 and theory baseline

The complete analytic [SF/R0 control](results/smooth-content-family.md) was
published in commit `c2f7c41ef6c23cb065755207ba93431cb0859185`.
It supplies coprime near-critical rows, full-lattice neutrality failure,
unbounded support/exposure and simultaneous large positive rational states.
Independent review remains pending. This run checks one explicit finite
instance, not the asymptotic continued-fraction construction or a whole zero fiber.
KITE10/01 was last read at blob `b5149bd28db7899ae18713f30bc6dd9373ff3708`
(initial claim only). The active independent branch continues while a precise
KITE10 proposal is not yet published at that cutoff.

## Domain and deterministic input

One row only: `u = 10007`, `n = (3**u).bit_length()`, `z = n-u`.
Check coprimality and the strip; do not silently substitute another row on failure.
Let `p=ceil(u/3)`, `q=floor(2*u/3)`, and take all temporal indices
`p <= t <= q` with `floor(t*z/u)-floor((t-1)*z/u) == 1`.
These specify the SF/R0 bottom antichain. Inspect its full parent and, only
as required by SF2.8's deterministic choice, the parent missing its first cell.
At most two templates are tested; no subset/filter enumeration is authorized.

Predicate: exact legal profile, ambient-bottom coordinates, the common
`2**A * 3**B` cell divisor, total mass below `gamma*D`, exposure above `D`,
nonzero canonical endpoint after the specified two-template choice, the full
rational cyclic recurrence, and SF3's all-phase inequalities. Record support
and bottom count against the numerical floors 1867 and 934. The finite instance
need not exceed `2**71`; report that numerical comparison rather than assuming it.
The single closest row is a finite arithmetic control, not evidence by itself
for the asymptotic criticality sequence in SF4.

## Command, environment and hard limits

Implementation: [code/check_smooth_content.py](code/check_smooth_content.py).
Original command from this directory:

```text
python3 code/check_smooth_content.py --output evidence/sc-1.json
```

Available environment: isolated Linux working container, Python 3.13 standard
library, one CPU process, no network/dependencies. The implementation imposes
30 CPU seconds, a 30-second alarm and 256 MiB address space. Tool execution
uses a 40-second outer timeout. Maximum row size `u=10007`, `n<=20000`, at
most 2500 selected cells, at most two parent templates, and at most 100000
explicitly counted construction/verification loop visits per invocation. No broad
search, parallelism, cap-splitting or automatic retries on a mathematical failure.

Before execution the script was saved and published. It emits a compact
checkpoint after parent construction and a final exact certificate, with
terminal counters. On timeout or failure, preserve the checkpoint/error;
no nonexistence conclusion follows. Code execution had not started at the
original registration. Routine file/hash/format validation is not research execution.

## Evidence and outcome routing

Artifacts: the code above, `evidence/sc-1.json`, and the parent-construction
checkpoint at `evidence/sc-1.checkpoint.json`. Exact witnesses are reproducible
from the row, interval and wrap rule; long integers are identified by bit length
and SHA-256 of their lowercase hexadecimal representation, avoiding huge raw dumps.

Pass: publish the certificate as finite corroboration, retain candidate status
for SF/R0 pending independent semantic review, and continue to the zero-sensitive
connector/KITE10 audit. Failure: preserve the exact first failed assertion and
repair or withdraw only affected claims; no replacement search in this run.
A nonintegral parent is an intended scoped control, not a cycle discovery.

## Outcomes

The original registration carried no mathematical result. Both actual attempts
and the final mathematical scope are recorded below.

### Attempt 1 — operational failure, preserved

The published checker (`b4fbbb2f23635b169a130f5cdb71af73641e3aa6`, script SHA-256
`6aec900a86d8e78dae043fffb1ac8e3a334aba860f839e451d7586093e450cd1`) exited 1:

```text
File "code/check_smooth_content.py", line 75, in main
    chosen = set(indices)
MemoryError
```

This occurred before the parent checkpoint and before a neutral-free or full-cycle
certificate was produced. The three completed index-construction loops account
for 23351 visits; no search over alternative rows or subsets occurred. A routine
environment check found default Python startup already reserving 413360 kB of
virtual address space, exceeding the subsequently imposed 256 MiB ceiling.
Python `-S` startup reserved 14332 kB. No mathematical assertion failure was observed.

### Isolated-startup replay registration — before replay

The identical input and unchanged script were preregistered for one replay with:

```text
python3 -S code/check_smooth_content.py --output evidence/sc-1.json
```

All numeric/resource ceilings in the implementation remained unchanged. Disabling
site startup avoided the preexisting virtual-memory reservation; no memory limit
was raised and no dependency was installed. This was a replay of the same single
row/two-template maximum, not a new search or a cap-splitting extension. Per-attempt
and aggregate loop-work are explicit below; only one distinct row candidate was
involved. No further replay is authorized by this entry.

### Attempt 2 — exact pass

The unchanged isolated-startup command completed in Python 3.13.5, with
81194 counted loop visits and 0.733829 CPU seconds. The parent checkpoint
was emitted at 71187 visits. The [terminal certificate](evidence/sc-1.json)
was published in commit `7b808244499f2c536c7cba10f235fdfe81481eea`.

The one tested row was `(n,u,z)=(15861,10007,5854)`. Its 1952-cell ambient-bottom
parent is legal and has common content `2^5284 * 3^3335`. Its mass is below
`gamma*D`, certifying that no nonempty subset, and hence no filter anywhere in
its full parent lattice, is neutral. The exposure satisfies `floor(E/D)=343`.
Only the first deterministic template was needed; no cell subsets were enumerated.

All 10007 rational odd transitions were checked exactly, including return to
the initial numerator. The reduced denominator is the nontrivial determinant
`D`; this is not a positive integer cycle. The floors of the minimum and maximum
rational odd states are 10931 and 33205. The finite example does not meet the
numerical `2^71` floor. The SF3 all-phase bounds pass. Asymptotic and arbitrary
fixed numerical floor claims remain analytic statements about SF/R0, not facts
established by this finite sample or a license to use an integer-basin theorem.

Aggregate counted work across both attempts is `23351 + 81194 = 104545` loop
visits. This exceeds the successful invocation's 100000-loop ceiling when the
operationally failed partial attempt is also counted; the published replay
registration did not widen the row/template search or the implemented per-invocation
resource caps. Distinct row candidates: one; evaluated parent templates: one;
filter subsets enumerated: zero. No broader-search conclusion follows.

Semantic consequences and the later failed integer transport are in
[IBEX10/02 M2–M4](../2026-10-02-cr10-IBEX10-02-rev.md#m2). The independent
KITE10 review and prior-overlap classification are separate from this finite
checker. No PC/R0 or PC/R1 computation was run under SC-1.
