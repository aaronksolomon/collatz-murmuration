# OTTER14 / CR14 / 01 files — bounded exact C1 review

## Prerecord — before execution, 2026-10-10 America/Los_Angeles

- Owner: OTTER14, continuing immutable claimed lineage.
- Parent: [OTTER14/01 lead map](../2026-10-10-cr14-OTTER14-01-work.md),
  independent uptake of BISON14-C1.
- Source under review: BISON14/02, blob
  369f9f5f10d2cdee7209b6b6d0c685d2581aa940.
- Domain: exactly the displayed 17-state vector and its given exponent
  word, plus its claimed canonical rotation by 12. No search over other
  words, roots, primes, parameter rows or resources.
- Predicate: verify all actual 2-valuations and true indexed edges, exact
  product, canonical ordinary heights, exact mechanical numerator and
  every phase cap, tighter root cap and numerical minimum, same-word
  rational displacement signs, root endpoint defect, first-moment defect,
  two-block factor data and actual attached past-pin depths.
- Theory decision: independently accept or dispute the finite capped
  product survivor; identify its exact failures of the hard basin, endpoint,
  first moment and full-precision pins. A pass is finite evidence only,
  with no scalability or asymptotic inference.
- Falsifier: any mismatch in the claimed vector, counts, canonical heights,
  cap margins, factors, outgoing valuations or product disputes the
  corresponding exact C1 claim. Passing does not prove missing gates.
- Command from this directory: python c1_exact_audit.py
- Environment: existing Python 3 standard library only; no network,
  installation, external job or paid call. Script reports Python version.
- Bounds: one fixed 17-state case, at most 17*16 past-residue checks,
  integer/Fraction arithmetic only; expected under one second, hard shell
  timeout 10 seconds; memory ceiling 256 MiB.
- Artifacts: authored script c1_exact_audit.py and JSON stdout saved as
  c1_exact_audit.json. Preserve this prerecord; append outcome after run.

No research execution preceded this record.


## Outcome — completed fixed-case audit

The preregistered command completed successfully with exit code 0, Python
3.12.14; one case, no search or resource change. All C1 assertions checked.
Exact JSON is in [c1_exact_audit.json](c1_exact_audit.json); the independent
source is [c1_exact_audit.py](c1_exact_audit.py).

Additional fixed-case observations: the tighter canonical-root cap and
unique numerical minimum both pass. The first-moment defect is +120.
The row has eta<1/u by the integer comparison 2^(n*u-1)<3^(u*u).
The canonical root's required depth is 5; its pin is 128, even and unequal
to the assigned 47. Its attached depth is only 4. All-phase full-precision
occupancy fails. No basin, endpoint, scalable-family or exclusion claim
is inferred. No further numerical run is planned from this audit.
