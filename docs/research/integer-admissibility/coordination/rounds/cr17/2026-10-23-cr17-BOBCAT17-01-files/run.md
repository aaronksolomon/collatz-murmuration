# BOBCAT17/01 bounded overlap-control run

Preregistered: 2026-10-23, America/Los_Angeles, before execution.
Owner: BOBCAT17; [work](../2026-10-23-cr17-BOBCAT17-01-work.md).
Authority: actual CR17 invocation plus its standing connected-GPT bounded-code allowance.
Source baseline: own accepted analytic checkpoint at commit
d3dd08eca26b53e20100021051d2a6c1fca1839e.

## Question and exact domain

Can the least-positive-overlap class attain a nonjoining positive-determinant
native local-window assignment? Calibrate B17-GAP and the proposed all-phase
strict factor-three refinement, not cycle exclusion.

For each integer k in the FIXED set 1,...,12, put Q=2^k and define the finite map

    f_Q(x) = 1 + ((T(x)-1) mod Q),    1 <= x <= Q,

where T is the actual shortcut Collatz map. Enumerate every directed cycle
of this finite functional graph once. Set a=0, b=k+1 and take all phases as
anchors; retain the exact cyclic parity word and integer centers.
Verify each center's actual b-step forward parity window against the periodic
word, every shared defect is 0 or Q, and every nonzero endpoint factor exceeds 3.
Classify n>b (proper window), D=2^n-3^u positive/negative, and nonzero defects.
Keep true closed cycles as controls. No map larger than Q=4096, no new row,
no higher incoming depth, no word-family expansion is allowed.

## Expected branches and preserved payload

- Attained proper positive-D nonjoining cycle: preserve the complete indexed
  centers, actual endpoints, word, exact scalar ratio and canonical-cut cap
  check. It pays local positive integer histories and overlap caps but must
  fail exact scalar balance; use it as a same-witness limitation control.
- Only nonpositive-D nonjoining cycles or short/improper cycles: preserve those
  exact witnesses and identify the first missed domain gate. No target-class
  attainment follows.
- No nonjoining cycles: preserve complete per-k cycle census and operation
  counts as a bounded null. Do not infer global impossibility or enlarge k.
- Any failed analytic predicate: preserve the earliest witness, stop dependent
  promotion and return to the proof; do not reframe the computation silently.

## Command, environment and resource limit

Command from this artifact directory: python -u overlap_control.py
Standard-library Python only; exact integers and fractions. Record interpreter
identity in the first JSONL event. Hard ceilings: 30 CPU seconds, 256 MiB address
space where supported, 12 graphs and 8190 total vertices.
Use the connected executor's detached subprocess facility (new session),
redirecting both streams to overlap_control.log. The script flushes one JSONL
checkpoint per completed k and writes each cycle when discovered.
Outputs: overlap_events.jsonl, overlap_cycles.jsonl and overlap_summary.json.
The summary's complete flag distinguishes successful completion from partial
checkpoint evidence after interruption. No external network, package install,
or formal checking is used.

## Status before execution

Prepared; not yet run. Outcomes will be appended below without changing this
preregistration.


## Launch correction before mathematical execution

The first detached-subprocess launcher exited before its child began writing:
the executor's per-call sandbox reaped the child when its parent invocation
finished. The log was empty, no event/checkpoint file existed, and no mathematical
output was produced. The recorded PID is not evidence of a running job.

Relaunch the SAME preregistered script/domain in a detached child session while
keeping its executor parent alive to stream the log and receive completion.
The platform's yielded execution session is the persistence mechanism; no
permission, domain or resource limit changes. Retain the empty first-launch log
only as an operational event, not research evidence.


## Completed result — fixed domain, no enlargement

The corrected launch completed successfully (exit 0). The script examined
all 12 prescribed graphs and 8190 vertices, found 17 directed cycles, and
checked 1365 actual forward parity positions across the cycle windows.
Five cycles were nonjoining. All five had D<0; the two at Q=4096 also had
n<=b and so failed proper-window scope. There were zero nonjoining
positive-D controls in this declared domain. The 12 joining controls were
the ordinary 1,2 cycle, once per graph.

The smallest nonjoining control was Q=256, b=9, n=14, u=10,
D=-42665, centers
47,71,107,161,242,121,182,91,137,206,103,155,233,94.
Only 233->350 disagrees with the assigned next center 94, by Q=256.
Its exact scalar ratio is 350/94=175/47>3.
It has genuine nine-step windows and distinct centers on one word, but fails
the positive-determinant target gate and is not a target-facing survivor.

All five observed nonzero joins passed the strict factor-three check.
The negative-D controls do not establish positive-D attainment or sharpness.
The finite absence is not a universal theorem and does not authorize increasing k.
The resulting analytic follow-up is the necessary minimum/length tradeoff
from combining the proved strict scalar gap with ordinary same-state product
packing; see the primary work.

Durable outputs are overlap_events.jsonl (including Python identity and
per-graph checkpoints), overlap_cycles.jsonl (every exact witness),
overlap_summary.json (complete=true and totals), and overlap_control.log.
The empty first launch produced no evidence; the successful run appended its
complete streamed log. No experiment beyond the declared domain was run.



