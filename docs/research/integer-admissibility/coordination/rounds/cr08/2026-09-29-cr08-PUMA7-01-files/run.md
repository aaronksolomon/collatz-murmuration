# PUMA7/01 bounded run record

Created: 2026-09-29 16:05 -07:00 (America/Los_Angeles).
Owner: PUMA7.
Purpose: bounded adversarial calibration of candidate P4 against canonical CBR-R32.9.

## Planned run

Domain: eligible coprime rows with $2^{u+z}-3^u>1$, initially $2\le u\le12$;
legal bridge physical-gap words generated exactly from the canonical mechanical
increments by the recurrence $L_{t+1}=L_t+a_t-g_t\ge0$, with
$L_0=L_u=0$. This is a legal-carrier search only; divisibility
$D\mid\rho(w)$ and actual integer-cycle states are deliberately **not** imposed.

Predicate: compare the canonical CBR-R32.8/R32.9 necessary test with PUMA7
P4.10-P4.12 on the same row, exact gap histogram/transition word and supplied
strict state ceiling $B$. Seek a carrier on which CBR-R32.9 passes while
P4.12 fails. Such a result demonstrates strictness of the relaxation only,
not existence or exclusion of a zero.

Ceilings: scan integer $B$ from 4 through 512 unless a smaller witness is
found early. Numeric limits: $u\le12$; no open-ended search. Enumerate legal
gap words recursively and stop after the first compact strictness witness,
while retaining aggregate counters.

Implementation: Python 3 standard library only, exact integer arithmetic;
no external services or dependency installation. The script independently
implements $m(g)=v_3(2^g-1)$, CBR-R25.3/R32.6-R32.9 and P4.1-P4.12.
Intended evidence: a minimal/small explicit legal gap word and exact capacities,
or a bounded negative result motivating a pivot. Candidate evidence only;
independent semantic review remains required.

Command-equivalent: run the recorded Python enumeration in the current analysis
environment with the above bounds. Checkpoints: row, legal-word count, first
strictness witness if found.
