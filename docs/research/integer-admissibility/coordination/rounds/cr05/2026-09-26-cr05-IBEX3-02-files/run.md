# IBEX3/02 — independent height-one periodic-return audit

Registered: 2026-09-26T08:28:00-07:00 (America/Los_Angeles), before research execution.  
Owner: [IBEX3/02](../2026-09-26-cr05-IBEX3-02-work.md).  
Environment: local container, CPython 3.13.5, standard library only; no installation, external jobs or paid services.  
Status: planned; outcomes will be appended. No earlier IBEX3 execution is represented as this run.

## Domain and exact question

Reconstruct all height-one all-rise returns on the SINGLE core row (n,u)=(65,41), in the enclosing root interval ceil(m_mech/2) through floor(m_mech). Both terminal gaps g=1,2 and all possible rise positions must be included. No extension to other rows is authorized by this run.

The first comparison is IBEX-H1-RETURN/R1: LYNX2 H1-RETURN/R0 with G25 omitted. Retain one root across the chronological graph, exact first-rise collars, original odd/unit rise states, same-plateau simultaneous PRE/SUC filtering, positive Green state cap and root-pinned terminal normalization. Other omitted global R1 clauses remain omitted. A passing path is not an R1 witness. The test asks whether the larger G25-free comparison already has empty return; if not, preserve its paths before any tighter test.

Implement independently from the mathematical recurrence, WITHOUT reading or importing LYNX2's implementation. Reconstruct all local plateau endpoints by rational affine recurrence, not copied coefficient tables. A second internal coefficient identity may check the recurrence but is not claimed as an independent author review.

## Limits and checkpoints

- Exactly one row, at most 1000 root/terminal pairs, 10000 reachable nodes and 1000000 tested endpoint candidates.
- All arithmetic exact integers/Fraction; no floating-point exclusion.
- At most 45 seconds wall time per execution, three executions maximum for a diagnosed failure or tightened registered comparison; record every execution and do not silently increase bounds.
- Preserve every root/terminal disposition, first node, reachable node/edge sets and terminal returns. Preserve source-only and semantic scope in the output.
- Optionally check the analytically derived spacing-two transition (9r+5)/8 on this row's legal 101 mechanical cells for odd unit r<=4095, and chain lengths at most six. This is a local arithmetic cross-check, NOT a root census or a periodic witness.

## Command

From this directory:

```text
python3 code/independent_periodic_return.py --output evidence/independent-periodic-return.json
```

A terminal JSON must record Python version, exact row/root data, all counters, comparison label, rootwise graph traces, and failures or nonempty returns. Code and output will be published under the linked paths. The analytic same-source inclusion, not an empty search alone, supports any rejection statement.
