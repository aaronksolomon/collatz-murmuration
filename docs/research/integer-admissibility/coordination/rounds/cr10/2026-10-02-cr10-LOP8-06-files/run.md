# LOP8/06 fixed gate audit — preregistration

Authority: 2026-10-02 maintainer explicitly requests local consolidation, audits,
tests, generalization and initial pruning. Source baseline: 1fbd6958.
Registered before execution. No old census or accepted proof check is rerun.

One deterministic execution of code/audit_gates.py has two fixed phases:

1. Abstract boundary arithmetic: (G,H)=(8,9),(16,27),(32,81),
   D=7GH+1, J=min(G,H)-1; one or two binary-left and ternary-right
   coarse bits; bases 0,1,D,GH-1; fine weights GH*(1,6,36).
   Compare candidate intersection plus exact decoder with every subset in
   each fixed cube. Separately check the decoder for three fixed weight lists
   at every integer target from -1 through nine beyond their total width.
   These are abstract integer controls, not asserted Collatz parents.
2. FP/R1 head-only gate on (n,u)=(13,8),(27,17),(46,29),(214,135),(382,241).
   Calculate exact mechanical M, first displacement t0/j0, shared prefix
   cylinder and its sole possible integer representative in (0,M]. If one
   exists, verify its actual prefix and first displaced bit. No random chunks,
   LLL realization, selected asymptotic row sequence, full-family membership,
   licensed lower-window survival or cycle existence is inferred.

Limits: one process, standard library only; 100,000 counted subset/target/row/
trajectory visits, five fixed prefix rows, 60-second process CPU limit,
512-MiB address-space limit. No panel expansion, retries or network research.
Stream every phase/row and final counters to JSONL and log. Preserve failure
trace and partial records on interruption. Exact command, source hashes and
terminal disposition live in the sole operational manifest:
working_data/cr10-lop8-audit/manifest.md (local-only).

Outcomes: mismatch -> preserve witness and repair only affected claim/code;
all checks pass -> finite corroboration, never asymptotic proof; empty integer
window -> prune that row; candidate with wrong next bit -> retain first failed
family condition; candidate passes -> export exact root for later actual-family
membership, with no automatic follow-on run. Unavailable head or resource stop
-> explicit nonfiring/partial status. No central search follows automatically.

## Terminal receipt

Completed once, exit 0; 4,150 counted visits. All 48 abstract cube comparisons
and 689 decoder targets passed; five head-only integer windows were empty.
No actual continuation candidate or asymptotic FP parent was produced.
Exact compact streamed evidence: [gate-audit.jsonl](evidence/gate-audit.jsonl).
The operational manifest preserves the unsuccessful pre-process sandbox launch
and the successful detached execution; this was not a mathematical rerun.

Reproduction entry (same fixed panel, one output argument):

```bash
.venv/bin/python -u docs/research/integer-admissibility/coordination/rounds/cr10/2026-10-02-cr10-LOP8-06-files/code/audit_gates.py OUTPUT_JSONL
```

For local probes launch this command through the detached screen wrapper and
limits documented in the operational manifest; the command itself does not
authorize a new run. No third-party dependencies are needed.
