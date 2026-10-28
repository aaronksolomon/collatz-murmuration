# Fixed certificate verification for canonical integration

Authorized by the maintainer's 2026-10-28 integration request. Baseline aa1296657.
Class: fixed certificate/scalar verification, not a new numerical search.
Run the existing AGATE1/06 independent E64 checker, AGATE1/05 H1 checker,
and QUARTZ1/04 static ratio checker, only at their hard-coded original domains.
No changed row, horizon, predicate, or native-start population. Reuse the
independent TOPAZ H1 proof review and historical small-row verification.
Each subprocess has a 45-second timeout; original internal ceilings remain.
Outputs: working_data/sr01-integration-20261028/; compact outcomes below.

The AGATE1/06 checker assumes Linux ru_maxrss KiB. On macOS the driver changes
ONLY its final resource comparison to divide the reported bytes by 1024.
Exact guarded text substitution is recorded in the driver; original source
bytes are unmodified. This is a portability correction, not a mathematical delta.
Failed checks block the affected certificate promotion until resolved.
Command: python3 -u docs/research/integer-admissibility/coordination/rounds/sr01/2026-10-28-sr01-CPR1-05-files/verify.py

The three original checks completed successfully (exit 0); E64 digest matched,
H1 coverage and failure counts matched, and all 2415 ratio comparisons passed.
Raw logs are local-only; the committed verification.json pins original code.

Additional fixed symbolic checks before promotion: independently recompute
SRAT-R3's five integer-power inequalities and SRNP-R8's width, supplied three
10-bit itineraries, four nine-bit same-endpoint hull pairs and return-ratio
comparisons. Domain is exactly the published three roots and fixed split;
no new starts, extensions or searches. Command: python3 -I -S
.../2026-10-28-sr01-CPR1-05-files/scalars.py. Limit: 30 seconds, fixed 6597
reference terms and 30 native transitions; no external packages.

The independent fixed scalars passed (scalar-verification.json). Also verify
SRSM-R5 directly on its unchanged 192-root carrier through exactly 28 steps,
using the printed deadline/interval formulas, not a broadened row search.
The scalar driver is extended with this finite certificate and the exact
product cap; at most 5376 additional transitions, the same 30-second ceiling.

Final fixed-domain extension: PASS; complete 192-root certificate reproduced,
5376 native transitions, 62 empty-prefix failures and unique last failure
(223,28). The final committed scalar-verification.json includes this scope.
No expanded research run or full test suite was performed.
