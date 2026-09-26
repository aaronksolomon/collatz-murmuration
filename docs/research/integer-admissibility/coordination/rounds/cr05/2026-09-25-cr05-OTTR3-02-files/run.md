# OTTR3/02 bounded exact audit

Recorded before execution: 2026-09-25, America/Los_Angeles. Owner: OTTR3. Supports OTTR3/01 OT1–OT2, OTTR3/02 OT3, and the stated independent erosion review. Status: planned; no execution asserted yet.

## Domain and predicates

1. Enumerate all legal bridges for 3<=u<=10, n=u+z, 0<z<u, gcd(n,u)=1 and 2^n-3^u>1. Retain positive-rise bridges. Check original-anchor OT1 at every h=0,...,H+2 and q=2,...,u-1; check the q=1 first-rise premise. Compute the displayed local-rigidity residual full-interval graph, check c_j<=U_j, OT2's savings identity, and the exact original-anchor footprint/localized rank upper bound. This is geometric verification, not R1 witness enumeration.
2. For all core rows 3<=u<=100, check q -> binom(ceil(n*q/u),q) monotonicity for q=1,...,u-1. For b=1,...,64, check q0=ceil(b*u/n), its minimum-scale property, and the exact cubed entropy bound [C0*(b+3)]^3*2^(2*b)>=3^(3*b), corresponding to lambda_*=3/2. Test selected q,h,H values for the automatic-capacity consequence when C0>=u.
3. Exact canonical mechanical-root illustrations on (u,n)=(5,8),(17,27),(41,65),(306,485), using rho=sum 2^floor(i*n/u)*3^(u-1-i), D=2^n-3^u, M=rho/D. Compute b, q0 and C0. These are ceiling-level certificate diagnostics, not admitted-root or R1-survivor assertions.

## Execution contract

Environment: container CPython 3, standard library only, exact integer/Fraction arithmetic; no dependencies, network, paid calls or external jobs. Command from this artifact directory: `python3 code/audit.py --output results/audit.json`. Single bounded run, 45-second wall cap; no adaptive resource expansion. Checkpoints: print and retain counters after each domain block, then terminal assertions and result JSON. On timeout/failure, preserve partial output and report incomplete coverage rather than extend silently.

Planned artifacts: [code](code/audit.py), [results](results/audit.json), [terminal output](evidence/terminal.txt). Evidence is an author-run audit, not independent proof or automatic promotion. Append actual outcome, environment, counters and SHA256 hashes after execution.
