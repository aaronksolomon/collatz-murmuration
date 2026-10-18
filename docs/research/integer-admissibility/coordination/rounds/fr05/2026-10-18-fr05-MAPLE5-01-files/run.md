# MAPLE5/01 — bounded arithmetic verification record

Author: MAPLE5; 2026-10-18, America/Los_Angeles.
Status at prerecord: not run. This is a document-arithmetic check of an analytic
suffix-image lemma, not a trajectory search or evidence of cycle existence.

## Frozen discriminator and limits

- Domain: the 36 fixed pairs `(ell,Q)` with `27 <= ell <= 44`, `Q in {3,4}`;
  evaluate declared closed integer formulas only. No packet words, numerical
  roots, trajectories, valuations or head classes are enumerated.
- Predicate: verify image-height bounds, suffix lengths, CRT multiplicities,
  the claimed uniform low-Q deletion on lengths 37–44, the exact rational
  matching threshold and two explicit integer-power inequalities.
- Command: `python 2026-10-18-fr05-MAPLE5-01-files/verify_bounds.py` from `fr05/`.
- Environment: installed Python standard library (`fractions`, `math`, `sys`);
  report its version. No installation, Lean/Lake or external job.
- Limit: one execution of this fixed finite arithmetic checker, under 10 seconds
  and 1 MiB output. A failed check changes the analytic statement before reuse;
  it does not authorize a larger domain or a trajectory search.
- Expected outcome: all exact arithmetic checks pass. If not, preserve the
  first failed inequality/table row and correct the affected claim before
  publication. These checks are not independent semantic review.

## Outcome

Completed once with installed Python 3.12.14; exit code0. All36 fixed parameter
rows and explicit integer/rational assertions passed. On lengths37–44, the
combined Q3/Q4 source allowances were155363,111150,122590,134890,148092,
162239,177375,193545. The matching lower is exactly4049212059/4352, with
minimum930426 edges and230922 forced interedge gaps below196608. No packet,
trajectory, root or head census was performed. These are mechanical arithmetic
checks, not independent semantic review or formal verification.
