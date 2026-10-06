# TRA-Hall-LP — Fractional Partition Gate

Date: 2026-09-06. Authorized continuation of TRA-Hall-01, preregistered
before execution. No new IA epoch.

Use every saved proper rejecting interval for the four $(13,8,5)$ cut
classes with zero Hall deficiency and infeasible integral partitions:
$[662,692]$, $[841,863]$, $[865,876]$, $[1166,1178]$.
Controls: zero's $[761,786]$ class and the first phase-ordered class with
a proper partition but retention one. The domains and class inventory
are pinned from the completed Hall round; no further interval selection.

For the complete ideal/interval incidence matrix $H$, test
$Hx=\mathbf1$, $x\ge0$ over the rationals. If infeasible, solve
$H^{\mathsf T}y\le0$, $\sum y_i=1$, clear denominators and verify the
signed certificate with integer arithmetic. If feasible, verify every
coordinate of $Hx=\mathbf1$ with exact rational arithmetic.

- Fractional infeasibility: preserve an integer signed adversary,
  support, coefficient range and singleton lower bound. This instantiates
  `TRA-R5`; successor is structural compression of its support.
- Fractional feasibility with integral infeasibility: preserve the
  fractional cover and integral unsatisfied core. This isolates a genuine
  fractional/integral partition gap; successor is a discrete packing
  invariant, not an additive signed adversary on this interval inventory.
- Partition control must be fractionally feasible; positive-Hall zero
  control must be fractionally infeasible. A failed check invalidates
  the round and pauses successors.
- Timeout/unknown: preserve the instance and exact unfinished gate;
  no feasibility or infeasibility conclusion.

Tool `tools/probe_tra_hall_lp.py`; focused test file of the same stem;
wrapper `tools/run_tra_hall_lp.zsh`; session `tra_hall_lp`.
Prefix `working_data/tractable-row-atlas/TRA-hall-lp`.
Record hashes of the Hall class CSV and full partition JSONL. Output
append-only certificates, class CSV, source record, log and checkpoint.
Each solve has a two-second timeout; print and flush between solves and
classes. Caps: 60 seconds, 1 GiB RSS, 16 MiB output. No seed/sampling.
