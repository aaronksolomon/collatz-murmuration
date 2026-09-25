# COBR2/01 bounded supporting execution

Created: 2026-09-25 07:42:03 -07:00 (America/Los_Angeles).  
Owner: `cr04/COBR2/01`; active authorized CR-04 invocation.  
Environment: local container, Python 3.13.5, standard library only. No dependencies, paid services, external jobs or model calls.  
Status: Run 1 completed; Run 2 registered before execution below. Results remain candidate evidence; full R1 admission must be audited clause by clause.

## Run 1 — two half-mixture defects with one cyclic integer system

**Question/predicate.** Can the local span-two half-mixture close one cyclic common-source witness rather than merely an independently chosen integer corridor? A half-mixture of two two-step blocks with denominator exponents `(2,K-2)` and `(4,K-4)` has affine transfer

```math
Y=(9X+13)/2^K,\qquad K\in\{5,6\}.
```

This is an auxiliary defect transfer, NOT a Collatz transition. Ordinary links use the exact accelerated odd map. Search simple cyclic integer traces with exactly two defect links; expand the two defects with opposite branch choices to obtain two candidate legal profiles of the same row and histogram. Their equally weighted mean, not either word's individual trajectory, is the proposed source. Filter canonical rooting, coprime positive core, common all-rise record, common original-anchor tuple, and the original one-generation support predicates. Failing candidates are retained only as scope diagnostics.

**Numeric limits.** Candidate defect entrances are positive odd units `X <= 100000`; retain only `nu_2(9X+13) in {5,6}`. From each defect exit follow at most 2000 ordinary odd steps, stop at state 1, a repeated state, or state above `10**9`. Consider at most 10000 distinct simple two-defect cycles. No claim about states outside this panel, no open-ended extension. A consequential discriminator may terminate the panel early; report the terminal counters.

**Command.** `python code/two_defect_probe.py --max-entrance 100000 --max-steps 2000 --state-cap 1000000000 --max-cycles 10000 --output data/two-defect-probe.json` from this artifact directory.

**Arithmetic/evidence.** Integer/Fraction arithmetic for all cycle, word, height, root, histogram, and modular tests. Any entropy screen using an approximate logarithm is merely a diagnostic until separately certified. Save exact witnesses and compact stage/rejection counters. No output is to be called a full R1 survivor unless every retained original gate has been checked against its authoritative source.

**Checkpoints.** End of candidate graph construction; end of bounded cycle checks. Save `data/two-defect-probe.json`; deliver exact code plus this record and a concise result section. No asynchronous execution or external dispatch.

## Run 1 outcome — completed

The executed [code](code/two_defect_probe.py) and original [JSON output](data/two-defect-probe.json) are retained. There were 1,562 permitted defect entrances and 53,422 ordinary-walk iterations. Stops: 1,561 at state one; one on a repeated state; no step or state cap reached. There were **zero simple two-defect cycles**, so NONE of the downstream canonical/root/support/global-gate filters was exercised. In particular, the unused partial screening routine is not evidence that the full R1 gate set was verified.

The exact domain is the registered panel, not all roots or all R1 records. The result does not exclude repeated-state hybrid walks or cycles with another defect constant. Its purpose is to distinguish easy local port constructions from a globally closed candidate. Wall time reported by the run was approximately 0.051 seconds.

## Run 2 — complete recurrence structure of the bounded defect graph

Registered: 2026-09-25 07:58:00 -07:00 (America/Los_Angeles), before execution.

**Discriminator.** Replace the simple-two-defect question by the exact strongly connected components of the SAME finite entrance panel. This tests whether Run 1 missed repeated-state or longer hybrid closures, and isolates a compact recurrence certificate instead of enlarging the numerical range. Also build the analogous graph allowing both constants 13 and 17 to test whether the second arithmetically permitted defect changes the obstruction.

**Domain.** Vertices are tagged defect choices `(X,b)` with `X` a positive odd unit at most 100000, `b in {13}` for the first graph and `b in {13,17}` for the second, and `nu_2(9X+b) in {5,6}`. An edge goes to any permitted defect entrance reached from the first defect's exit by zero or more ORDINARY accelerated odd steps. In contrast to Run 1, do not stop merely on reaching the source entrance; continue ordinary dynamics until state one or an ordinary repeat. Tags at the same integer entrance are alternative choices, not different actual states.

**Limits.** At most 2000 ordinary steps per tagged exit and state cap `10**9`, exactly as Run 1. No enumeration of all cycles. Use finite graph reachability/SCC analysis and extract at most ten representative cycles per graph, with at most 10000 vertices per extracted cycle. Stop and report incomplete graph coverage if a state/step cap is hit. Every sample is only an auxiliary integer trace unless independently lifted and checked against all R1 clauses.

**Command.** `python code/defect_graph_audit.py --max-entrance 100000 --max-steps 2000 --state-cap 1000000000 --output data/defect-graph-audit.json` from this artifact directory.

**Evidence/checkpoints.** Save per-graph vertex/edge/stop counts, all recurrent SCC vertex sets (compact if possible), exact sample state traces and their expanded `(n,u,gcd,D)` data, plus the exact code. Record the maximum observed state and path length. This is finite, exact standard-library computation, not an expanded external run. Mathematical consequences require the C6 transfer and an explicit coverage statement.

**Run 2 outcome.** Pending execution.
