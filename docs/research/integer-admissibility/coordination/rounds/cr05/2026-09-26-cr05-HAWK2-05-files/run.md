# HAWK2 CR05/05 — bounded reset and slope-envelope audit

Registered: 2026-09-26 08:36 -07:00 (America/Los_Angeles), before research execution. Owner: continuing HAWK2 under the explicit FLDR1-guided resume. Python 3.13.5, standard library only. This is not an LA4 graph replay; FOX2/IBEX3/COBR3 own the currently published independent return/gate audits.

## Fixed domain and predicates

1. Check the AF6 mechanical-root bracket by EXACT INTEGER inequalities on every positive coprime core row with 3<=u<=64 and u<n<2u. Compute D and the mechanical numerator rho. Verify
   `(6*rho + D)^u < 2^n*(2*rho)^u` and `2^n*rho^u < (3*rho + D)^u`.
   Check the original base horizon exactly, and b<=5 whenever 3n>=5u. Check only the elementary cutoff arithmetic 6912>6859 and 13*3^6=9477; do not claim a finite run proves the unbounded screen theorem.
2. On exactly four local mechanical rows `(65,41),(485,306),(29,18),(19,10)`, for every cyclic phase p and duration 2<=d<=min(12,u-1) with a_p=a_(p+d)=1, consider every legal single plateau length 1<=K<d. Derive ONE deterministic integer entrance from the standard exact odd-word cylinder with final state 3 modulo4, shifting by its period only to make the entrance positive and a unit modulo3. This is a constructed local trajectory, NOT a search through a row's candidate roots or an R1 witness.
   Verify every actual odd exponent, all original local rise/neighbour states, AF5's SAME f/h four-case table, the immediate-reset formula, and the forward/reverse unique-selector statements in their exact extreme cases. Retain representative long fixed-corridor examples. The `(19,10)` off-strip row is a control: AF5 does not need the no-111 hypothesis.
3. Verify the already published FOX2 open-pair control at entrances 1643 and4795 with weights 3/7 and4/7 on the fixed two-plateau profiles. Check the actual local endpoints 1171 and3415, f=1 and predecessor height0, and a noninteger hidden state. This shows why the remaining AF5-core case is NOT asserted deterministic. No full periodic Green/source statement or new open-lift theorem is inferred.

## Limits, command and stopping

One process, 45-second timeout, no dependencies or remote jobs. Hard caps: 4096 small rows, 100000 constructed local trajectories, 3000000 recurrence steps; integer intermediates at most 20000 bits. No root/record/cycle census, source-hull LP or large-state decoder expansion. Stop on assertion failure or cap; retain partial output, and register any correction before rerunning.

From this owned files directory:

```sh
python3 code/reset_slope_audit.py > outcomes/reset-slope-audit.json
```

Checkpoints: flush a completed small-row summary, then one summary per fixed local row, then the open-control certificate and terminal counters. Intended artifacts are the exact executed script and complete JSON-Lines output. Record SHA-256 and Git blob hashes after execution. Generated integer entrances establish only the local hypotheses being checked. These author computations are supporting evidence, not independent semantic review of AF5/AF6.

State: registered, not executed. No mathematical computation has run in this resumed HAWK2 block.
