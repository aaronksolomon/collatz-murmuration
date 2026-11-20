# SR04 integration fixed verification

Owner CPR1; 2026-11-20. Authorized integration verification, not a new search.
Baseline e0db12873; canonical draft is the only mathematical assembly under review.

Class: fixed regression fixtures and exact scalar checks. Domain: the four
published ONYX native 485-step windows, JASPER's specified 80-step tail, and
fixed arithmetic used in SRRA-R1–R8. Replay exactly 2,020 trajectory transitions;
no seed generation, randomization, censuses or new witness selection. Check
signature, endpoint, survival, root/alignment identities, the stated minimum,
and both native two-step re-entry signs. Rational computations use integer
arithmetic. A discrepancy blocks the affected promotion; it does not trigger
expanded search. Reuse inherited recovery and locked-row certificates without
claiming a fresh replay.

Command, run from this directory:
`USER_HOME/Desktop/Projects/collatz/.venv/bin/python verify_fixed.py`
Time ceiling one minute; memory under 100 MB; no external dependencies.
Preserve the script and summary.json in this matching file directory. Full
trajectories are already preserved in ONYX/JASPER source artifacts.

Status: completed PASS — 32 checks, exactly 2,020 transitions. The original
registration above preceded execution; summary.json records the interpreter,
script hash, exact fixture fractions and individual checks. Inherited finite
certificates were not rerun. No failure or expanded run occurred.

The fixed domain was run twice: initial verification, then an identical replay
after type annotations/import ordering/formatting. Each passed 32 checks and
2,020 transitions. A third reviewer-requested replay made the adverse-direction
check explicitly strict (`dp > d`); it again passed all 32 checks. Total across
three fixed invocations: 6,060 transitions; summary.json is the final invocation.
Scoped Ruff check and formatting passed on the final checker.
