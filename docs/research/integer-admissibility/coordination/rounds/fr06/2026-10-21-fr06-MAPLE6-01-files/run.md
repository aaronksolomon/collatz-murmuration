# MAPLE6/01 bounded exact arithmetic record

Author: MAPLE6, under the maintainer's explicit takeover instruction of 2026-10-21.
Authority: active FR06 connected-researcher bounded-code allowance; no external model, paid job, installation, trajectory search or Lean check.
Status at preregistration: not run.

## Question and frozen finite domain

Test the single local integer-admission architecture in OAK6/01, Git blob
`4a1989096189f62fbab512e8091819f03276d2bb`: every marked source has a
literal suffix of 29 exponent-2 edges immediately before a maximal run of
47 exponent-1 edges. Parent sources are FR04-C1--C7 at
`7a71a7c90c2973d10769afacb71fe3ffbb05c642` and FR03-R1/R4 at
`d8d37cefd34418db592c8c6b9101618cac0e3e46`.

Compute the least positive integer satisfying the necessary weaker pair
`X == 1 (mod 3^29)`, `X == -1 (mod 2^48)` and the stronger maximal-run
pair `X == 1 (mod 3^29)`, `X == 2^48-1 (mod 2^49)`.
Compare both representatives with the strict height-zero envelope `2^76`
and the strict all-selected-height envelope `2^85`. No source root,
trajectory, literal-history repertoire or selected-length panel is enumerated.
Two tiny analytic controls `(m,r)=(1,1),(1,2)` check the same formulas.

Predicate: a least positive representative at or above an envelope proves
that exact local pattern has no source below that envelope. A representative
below it leaves a candidate; it is not sufficient for original selection,
phase/head/clock or global integer admission.

## Outcome branches

- Above `2^85`: exclude this restricted local pattern at every genuine selected
  source, and reject every integer lift of OAK's marked endpoints. Next:
  retain arbitrary incoming histories and ask for a target-covering repertoire
  bound; do not infer whole-length exclusion.
- Between `2^76` and `2^85`: reject the height-zero OAK architecture only;
  identify the first possible height and retain that as a candidate class.
- Below `2^76`: preserve the exact representative. The analytic CRT modulus
  still gives at most one height-zero source across all marked labels. Test
  that one candidate's prescribed histories analytically; no automatic search.
- Check disagreement/error: preserve partial output, stop this certificate,
  repair the arithmetic proof before any further execution.

## Execution and preservation

Command: `python -u docs/research/integer-admissibility/coordination/rounds/fr06/2026-10-21-fr06-MAPLE6-01-files/check_partial_cylinders.py`.
Environment observed: Python 3.12.14, standard library only.
Limits: three fixed CRT instances; at most 60 seconds and 64 MiB; no expansion.
The connected platform's command process is the execution equivalent. The
script streams and flushes each completed case to `cylinder_check.jsonl`, then
writes `cylinder_check.json`; partial JSONL survives interruption. The complete
code and compact evidence are to be published in this matching artifact folder.
No independent test suite or formal verification is claimed.

## Outcome

Pending execution.
