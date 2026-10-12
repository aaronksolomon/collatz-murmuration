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


## Execution 1 — generating run, 2026-10-12

The initial registration and exact generator were published and byte-verified
before execution at commit `8542698f39099107ee55048636f5d4abba909c79`.
The registered command ran once with CPU limit ten seconds and address-space
limit 256 MiB, standard Python3.12.14 on Linux x86_64. It stopped after
128 odd transitions and recorded129 states; maximum observed state size
87 bits. The generator reported elapsed loop time approximately0.000126s;
that metadata is not a mathematical certificate or an independent timing check.

The observed first failing phase is128:
```math
X_{128}=2165514900981837779695<2^{71}=2361183241434822606848,
\quad E_{128}=206,\quad U_{128}=74,\quad L_{128}=-4.
```

Both required target gates fail at that phase. No additional root, extended
trajectory or expanded search was run. The result concerns only FJ's
specific scalar; it does not exclude the fixed row or any entire S129 class.

Evidence:
[result JSON](results/root_gate_result.json),
[complete finite CSV](results/root_gate_trace.csv) and
[full generating stdout](results/root_gate_stdout.txt).
Generator SHA256:
`76cbaea9155a7e405620dcddda57fe632e9d69bdb4018b692d8d5cdd63c9a66a`.
CSV SHA256:
`5422e6c400f145313ef78c35b218c5ab0a32977b69b362ffcf50a219da0c7145`.
The CSV's original CRLF bytes are retained for that hash.

## Before independent verification — exact additional command

The already planned independent replay now has a separately authored
[verifier](root_gate_verify.py), SHA256
`5c169b4fb90189577509abd539cdbea9772932cb525c87f6e9c0bb87f3ac9a73`.
It is authored by the helper who constructed FJ, separately from the
generator's author MAPLE04. Its arithmetic replay is independent of the
generator's valuation implementation; it is not described as a second
noncoauthor review of FJ itself.

It recomputes every supplied transition by repeated division by two,
accumulated exponent, exact row height, first failure and source hashes.
It also checks the already proved first48 formula and the analytical
continuation through69. It verifies supplied rows only and does not
continue an orbit or extend the root domain. Limits remain one process,
five seconds, ten CPU seconds, 256 MiB,10000 transitions,4096-bit states
and20 MiB trace. A verification failure will be preserved, not overwritten.

Run from repository root, after applying the same shell limits:

```bash
python3 docs/research/integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-MAPLE04-06-files/root_gate_verify.py --trace docs/research/integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-MAPLE04-06-files/results/root_gate_trace.csv --result docs/research/integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-MAPLE04-06-files/results/root_gate_result.json --generator docs/research/integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-MAPLE04-06-files/root_gate_check.py --report docs/research/integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-MAPLE04-06-files/results/root_gate_verification.json
```

This exact verification command is recorded before its first execution.
Its outcome will be appended below.


## Verification 1 — accepted finite replay, 2026-10-12

The exact verifier command and code were published and remotely byte-verified
at commit `e761459c53d0a988f1e1e508d61ebd89c5f3216f` before execution.
The one registered replay returned **PASS** with exit0. It independently
checked128 transitions,129 states, every exact accumulated exponent and
canonical height, both first required-gate failures at128, the first48
closed formula and the analytic continuation through69. Maximum state
size was87 bits and maximum transition numerator size88 bits.

The previous height is3; the exact final e=8 with mechanical letter0
gives height−4. The final integer is below2^71 by
195668340452984827153. No earlier state fails either required gate.
There is no repeated state in the supplied certificate, and no
continuation beyond128 was performed.

Evidence:
[verification JSON](results/root_gate_verification.json),
[complete verifier stdout](results/root_gate_verification_stdout.txt),
[scoped acceptance receipt](analysis/root_gate_review.md).
Verification JSON SHA256:
`f32a2fd7811c10df8c11a135b01f1461735dbb7ec0c43fd5edc78481aa64f54a`.
The verifier reported approximately0.001057s; it does not independently
verify the generator's elapsed-time metadata. No mathematical conclusion
uses timing.

**Completed run scope:** one fixed-scalar generating run and one independent
replay of its finite certificate. No failed run was overwritten, no root
domain or resource limit was expanded, and no Lean was executed. The
specific scalar's required canonical high-floor attachment is rejected;
the accepted FJ local theorem is unchanged. This registration authorizes
no replacement-root search or ongoing job.
