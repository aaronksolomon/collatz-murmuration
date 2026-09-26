# OTTR3/02 bounded exact audit

Recorded before execution: 2026-09-25, America/Los_Angeles. Owner: OTTR3. Supports OTTR3/01 OT1–OT2, OTTR3/02 OT3, and the stated independent erosion review. Status: planned; no execution asserted yet.

## Domain and predicates

1. Enumerate all legal bridges for 3<=u<=10, n=u+z, 0<z<u, gcd(n,u)=1 and 2^n-3^u>1. Retain positive-rise bridges. Check original-anchor OT1 at every h=0,...,H+2 and q=2,...,u-1; check the q=1 first-rise premise. Compute the displayed local-rigidity residual full-interval graph, check c_j<=U_j, OT2's savings identity, and the exact original-anchor footprint/localized rank upper bound. This is geometric verification, not R1 witness enumeration.
2. For all core rows 3<=u<=100, check q -> binom(ceil(n*q/u),q) monotonicity for q=1,...,u-1. For b=1,...,64, check q0=ceil(b*u/n), its minimum-scale property, and the exact cubed entropy bound [C0*(b+3)]^3*2^(2*b)>=3^(3*b), corresponding to lambda_*=3/2. Test selected q,h,H values for the automatic-capacity consequence when C0>=u.
3. Exact canonical mechanical-root illustrations on (u,n)=(5,8),(17,27),(41,65),(306,485), using rho=sum 2^floor(i*n/u)*3^(u-1-i), D=2^n-3^u, M=rho/D. Compute b, q0 and C0. These are ceiling-level certificate diagnostics, not admitted-root or R1-survivor assertions.

## Execution contract

Environment: container CPython 3, standard library only, exact integer/Fraction arithmetic; no dependencies, network, paid calls or external jobs. Command from this artifact directory: `python3 code/audit.py --output results/audit.json`. Single bounded run, 45-second wall cap; no adaptive resource expansion. Checkpoints: print and retain counters after each domain block, then terminal assertions and result JSON. On timeout/failure, preserve partial output and report incomplete coverage rather than extend silently.

Planned artifacts: [code](code/audit.py), [results](results/audit.json), [terminal output](evidence/terminal.txt). Evidence is an author-run audit, not independent proof or automatic promotion. Append actual outcome, environment, counters and SHA256 hashes after execution.

## Outcome — completed 2026-09-25, America/Los_Angeles

The pre-execution manifest was published at `2badf4ae6280300b10bccff85a5591dca5f500c6`. One execution completed under the declared bounds, exit status 0, all assertions passed; measured script time 2.423135 seconds. Actual environment: CPython 3.13.5 on Linux, standard library only. No scope or resource expansion occurred.

Terminal counters:

- Geometry: 13 core rows, 8,934 positive-rise legal profiles, 52,026 anchor-height tests, 394,086 raw-budget tests, 446,112 localized footprint tests, and 25,224 savings-cut tests.
- Composition: 1,264 core rows, 81,866 monotonicity pairs, 80,896 minimum-scale/exact entropy tests, and 1,406,223 selected automatic-capacity instances.
- Mechanical-ceiling examples: (u,n,q0,C0)=(5,8,4,35), (17,27,6,210), (41,65,7,792), (306,485,12,125970). Each has C0>=u, so the unrestricted HC capacity using that mechanical ceiling is all-scale vacuous. This is NOT rejection of the row or evidence of an admitted R1 root.

Artifact publication: code at `6cf749677b329f99caf2769a4d84c0b515408c15`; JSON results at `3270715d22610d2434674f53598f69b40f1ccfa5`; terminal at `cf1fc27088c837ac9dd0645f3c588887594ea73e`. Subsequent authenticated file reads verified each published blob SHA against the exact locally executed/delivered bytes:

| Artifact | Git blob SHA | SHA256 |
|---|---|---|
| `code/audit.py` | `ce297461c0fff2ec2f4bece38ed41696ff26845b` | `9920487a3ce4b69555d8b523ef352efb34b0ade5e00c5e04c780dddf1de83f30` |
| `results/audit.json` | `bdc76924d6df20f2bbba7292e9c0256e2895d084` | `adcb66932f556a2589bda7333d7700167d13db9d024a3c4475e2e9534649f381` |
| `evidence/terminal.txt` | `c2baee334ca8c76b6fbcdabf659119aeca7db1b5` | `adc37045230269542b840ec08dee43fa21662e4f8a39ed549bea2e019cae23e9` |

The recorded exact arithmetic supports the analytic proofs and checks the stated finite domains only. It is not independent review of OT1–OT3 and not a test of every frozen R1 gate. The run is complete; no continuing process is asserted.
