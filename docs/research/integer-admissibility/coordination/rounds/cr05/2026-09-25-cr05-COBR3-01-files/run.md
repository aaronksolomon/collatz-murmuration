# COBR3/01 bounded verification: complete height-one legal language

Recorded before execution: 2026-09-25 22:21:48 -07:00 (America/Los_Angeles).

## Domain, predicate and limits

For integers 3 <= u <= 80 and floor(u/2) < z < u, retain exactly gcd(u,z)=1 and D=2^(u+z)-3^u>1. Set a_t=floor((t+1)z/u)-floor(tz/u). Count all bridges L_0=L_u=0, L_t in {0,1}, L_(t+1)<=L_t+a_t, with no fixed rise set or histogram. Test the proposed exact count C=2^(2z-u)*3^(u-z-1). This is a GEOMETRIC language test, not an R1 witness, integer-root search or zero exclusion.

Compute the exact count by a two-state dynamic program on every retained row. On rows with u<=12, independently enumerate all 2^(u-1) hidden binary strings, imposing legality directly; check count and injectivity of L -> (a_t+L_t-L_(t+1))_t. Check the exact identity 9*C^2*8^(u-z)=2^(u+z)*9^(u-z). Check a_0=0, a_1=1, a_(u-1)=1 and the absence of cyclic adjacent zeros, used in the analytic proof.

Hard limits: u<=80; z<u; brute force only u<=12; no stochastic trials, solver, installed dependency, external compute, enlarged sweep or cycle claim. Stop on the first failed assertion and preserve the failing row.

## Environment, command and evidence

Environment: local container; Python 3.13.5; standard library only; exact Python integers. Command, run from this files directory:

```text
python code/height_one_language.py --max-u 80 --brute-max-u 12 --output outcomes/height-one-language.json
```

Checkpoint: stdout plus the output JSON contain terminal row count, total enumerated strings, every row's parameters and counts, invariant-check status, and first failure if any. The intended evidence is a finite differential check of an independently supplied analytic formula; successful execution is not an independent semantic review or proof of all-row behavior.

## Outcomes

Pending execution. Code and result will be linked after the bounded run; no completed run is asserted here.
