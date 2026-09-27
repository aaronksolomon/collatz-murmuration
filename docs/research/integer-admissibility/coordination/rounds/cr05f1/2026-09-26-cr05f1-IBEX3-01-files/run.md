# IBEX3/01 — bounded depth-two outer-return audit

Registered: 2026-09-26 21:10 -07:00 (America/Los_Angeles), before research execution.  
Owner: [IBEX3/01](../2026-09-26-cr05f1-IBEX3-01-work.md).  
Environment: local CPython 3, standard library only; no installation, external jobs or paid services.  
Status: planned; outcomes will be appended after execution.

## Domain and predicate

Single row only: `(n,u)=(65,41)`. Global height `H<=2`, positive-rise branches, terminal gaps `g=1,2,3`; the mechanical singleton is checked separately.

Construct the declared `IBEX-H2-P2-OUT/R0` graph independently from the literal recurrence. For each root/terminal pair in the broad Green envelope, determine the root-forced first rise, then enumerate chronological rise states and every nonincreasing local corridor completion. Original first-generation successor and predecessor restrictions act on the SAME local completion. Add the second propagated successor condition from each original anchor: the second actual `OddNext` height must stay in `[0,H]`, and every local support profile crossing that phase must have that height.

The comparison intentionally omits common histogram and other global R1 screens. Therefore an empty graph is sufficient to exclude any depth-two relation whose support conditioning contains these conditions. A nonempty graph is only an outer periodic control and must be preserved for shared-resource lifting.

## Exact arithmetic and limits

- `m_t=floor(65t/41)`; rational Green propagation uses Python `Fraction`.
- Root window: `ceil(m_mech/4) <= x <= floor(m_mech)`, further filtered only by the original root/terminal congruences and unit terminal requirement. This is an outer superset, not a replacement candidate set.
- At most 1000 root/terminal pairs.
- At most 20000 graph nodes, 250000 tested state transitions and 2000000 local deterministic corridor profiles.
- One primary execution, at most two corrected executions if an assertion or implementation defect is diagnosed; no row/height/root-range expansion.
- Wall time target under 45 seconds per execution.
- Preserve all complete returning paths and the first local reason each rejected transition fails.
- Independently verify CW1 is present before the added propagation and absent after it; this is a control, not a new theorem.

## Command and intended artifacts

Run from the matching files directory:

```text
python3 code/depth2_outer_return.py --output evidence/depth2-outer-return.json
```

Publish the exact checker and complete or losslessly packaged output. A positive/negative computation does not replace the analytic soundness inclusion in the owner contribution.
