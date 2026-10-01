# OTTR9/01 bounded exact check

Preregistered: 2026-09-30 21:19 -0700, before research execution.
Authority: explicit parent assignment under maintainer-authorized local checks.
Source baseline and hypotheses: [owned work](../2026-09-30-cr09-OTTR9-01-work.md).

Domain/predicate: K=5,6 only; slope chambers $(1/3,3/8)$ and $(3/8,2/5)$,
represented by exact fractions 7/20 and 19/50. Generate B_K from D3 and
all downward ideals by its order. Keep parents restricting to RR62 P1/P2;
enumerate every contained downward child directly. Sum normalized D2 weights,
not shell recurrence bits. For one shared q modulo $3\cdot2^K$, impose
$q\bmod24\in\{14,22\}$ (respectively even/odd return depth), RR62 parent
q class, and all five residues $(2,4,q+1,q+2,q+4)$. Record exact witnesses
only as outward projection controls. Reconstruct B5 signatures independently
of RR63.3 hardcoding. Also report inherited B5 masses modulo 64.

Limits: <=10 cells; <=100000 checked configurations including mask/child/source
checks; <=60 seconds wall time; standard library only; no dependencies, deeper
layers, E1 run, external job or tests. Python 3.12.4 in existing `.venv`.
Internal counters/time guard abort on a limit. Output is a compact JSON
certificate, no raw search dump. Checkpoint is the sole small terminal output;
the tiny run needs no detached process.

Command from repository root:

```bash
.venv/bin/python docs/research/integer-admissibility/coordination/rounds/cr09/2026-09-30-cr09-OTTR9-01-files/code/check_mod64.py
```

Intended evidence: exact cell weights/order, B5 decoded rows, per-chamber
parent/source counts and a high-slope witness for each base row/lift. Zero
low-slope survivors is supporting evidence for the symbolic plus-difference
proof, not numerical extrapolation. Product-bound composition is analytic
and will be recorded separately in owned work.

## Execution outcome

Completed in the preregistered environment and command, exit code 0.
Internal elapsed time: 0.0072 seconds. Terminal counter: 2,928 checked
configurations (including candidate ideal masks), of which 80 were retained
parent/source configurations. Maximum carrier: ten cells. No cap reached.

K5: 8/8 source cases survive in each chamber. K6: 0/32 low-slope and 20/32
high-slope cases survive. Inherited B5 residues at modulus 64 match O9-C1.
The sole exact output is [certificate.json](evidence/certificate.json);
the exact source is [check_mod64.py](code/check_mod64.py).
Interpretation and separate product-bound scope are in the owned work.
No deviations, reruns, new dependencies or expanded search.

SHA-256 of delivered bytes:

```text
4f3e723a718949cea8a37e3d519b20102c9f7e95b6ee8bc68b8df378bfdff8a2  code/check_mod64.py
cd44712fc8f53396412648eec6f3e7605cd66a7da621f6bde17c7999b35e72d7  evidence/certificate.json
```

The checker source and emitted certificate were inspected by OTTR9. Independent
coordinator reproduction remains pending; self-inspection is not a second review.
Elapsed time is machine-dependent, so a rerun may change that one certificate
field without changing mathematical content.

Subsequent coordinator message: root independently inspected the checker and
certificate, confirmed the counts, and explicitly requested no rerun. This is
an independent code/artifact inspection, not a second execution.
