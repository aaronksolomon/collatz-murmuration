# MAPLE04 / 06 — bounded exact root-gate check, preregistration

## Before execution

- Owner: MAPLE04; date 2026-10-12, America/Los_Angeles.
- Authority: active authorized FR04 research; local AGENTS permits bounded
  directly supporting numerical experiments after preregistration. No
  installation, paid call, external job, resource expansion or Lean execution.
- Exact question: can the explicit numerical scalar x=2^74−5 used by the
  accepted local FJ construction satisfy the **required** canonical-height
  and high-floor gates long enough to attach to its late history?
- Scope: this one fixed scalar and its unique ordinary positive odd Collatz
  trajectory. No root interval, sixteen-class enumeration, source population
  or cycle search is performed.
- Source: [MAPLE04/FJ](../2026-10-12-fr04-MAPLE04-04-work.md), full reviewed
  draft blob 625cff7c784666e52ad38b636fc253e636ed36d8; adopted FR03 C2–C4,
  blob d8d37cefd34418db592c8c6b9101618cac0e3e46.
- The fixed row is u=137528045312, z=80448749305. At phase j, compute
  U_j=floor(jz/u), E_j=sum of actual exponents and L_j=j+U_j−E_j
  by integer arithmetic.
- Predicate: stop at the **first** observed L_j<0 or X_j<2^71.
  The unique actual trajectory would then fail an explicit adopted target
  gate before the late phase a≥2^36. The below-root event is recorded
  only as a diagnostic; no minimum-root assumption is used.
- Alternative: if no gate fails by the bounds, the result is inconclusive.
  It does not prove a head attachment. No additional root or expanded run
  is authorized by this registration.
- Resources: at most 10000 positive odd transitions; stop if observed state
  exceeds 4096 bits or elapsed loop time exceeds five seconds. One standard
  Python process, no workers, standard library only; outer process CPU
  limit ten seconds and memory limit 256 MiB. Files should remain under
  20 MiB. The actual environment/version and elapsed time are returned.
- Evidence: all visited integer states, literal exponents, accumulated
  exponents, exact mechanical U and canonical heights in CSV; machine-readable
  result and code/trace hashes in JSON; full stdout in text.
- Verification planned: an independent bounded replay of the returned
  finite certificate, with the same source predicate and resource envelope,
  using direct divisions rather than the generating valuation trick.
  It may check the published first48 formula and independently derive the
  terminal height/floor comparison. It does not extend the search.

## Exact generating command

Run from repository root:

```bash
python3 docs/research/integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-MAPLE04-06-files/root_gate_check.py --output-dir docs/research/integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-MAPLE04-06-files/results
```

The outer invocation applies the stated CPU/memory limits using the shell's
ulimit before that command. The source is
[root_gate_check.py](root_gate_check.py). No mathematical experiment has
run as of this preregistration.

## Outcome

Pending execution. This section will be followed by an append-only dated
execution receipt, result links, counters, first failing gate or inconclusive
boundary, and independent check.
