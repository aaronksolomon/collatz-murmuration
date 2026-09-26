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

### Completion appended after execution

The registered command completed with all assertions passing: 816 retained rows; 18 independently brute-enumerated rows; 8,140 binary strings examined, of which 3,240 were legal; no failed invariant and no resource expansion. These are terminal counters, not an estimate. The first-failure field is null.

Delivered repository artifacts: [exact checker](code/height_one_language.py), [bounded summary and provenance](outcomes/height-one-language-summary.json), and [analytic result and review receipt](../2026-09-25-cr05-COBR3-02-work.md). The code was published at `25a78294303219ec3e0f90ecbc66314082440f34` and the summary at `89271111c08f5bcc10982f3f6685e6b8bec2ca73`.

The full raw JSON is local-only at `/mnt/data/2026-09-25-cr05-COBR3-01-files/outcomes/height-one-language.json`, with 11,395 bytes and SHA-256 `43e99d77ac22af68a60dcdb7419f5fe9f31b3b35de797c6f9f4f8b84608d3cf3`. Every row is preserved there as `[u,z,v2(count),v3(count)]`, with the residual cofactor checked as one, so the exact DP count is recoverable without a floating-point conversion. The registered command reproduces the full raw JSON. This summary does not claim that the full raw output is stored in the repository. No compressed output is asserted as delivered.

Checker SHA-256: `d11feba83d3abda2becd0a12d70f349ac41dbad5c5a6ae29ac4de19ac1e4655e`. The later HL2 window formula was not part of this bounded run; its evidence is the separate analytic proof and it requires independent semantic review.
