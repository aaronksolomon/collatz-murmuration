# RAVN10 LC-1 — one exact natural-offset construction certificate

Registered 2026-10-02 14:05 -0700 before mathematical execution. Owner RAVN10, active wave2/r1 within CR10 r2 portable authority. One process, standard library only, no network/dependencies/paid services/external dispatch. This is not a central experiment or a rerun of the GL grid.

## Scientific question and exact input

Validate one finite instance of the LC/R0 geometry and natural-offset nonattainment certificate in [07 work](../2026-10-02-cr10-RAVN10-07-work.md#m3): row n=1587,u=1001,z=586, ell=2, R the least positive integer with

(3*2^(R-1)+1)^u <= 2^(n+(R-1)*u),

so 2^R>=C=2/(2^(n/u)-3). Set H=2R+10 and L_t=min(floor(tz/u),H+a_(t-1)), endpoints zero. Put p=ceil(u/32), q=floor(31u/32), A={(t,ell):p<=t<=q and a_(t-1)=1}. Derive the actual upper closure V on this parent and B=V minus A. No parameter search or optional alternate input is authorized by this run.

This is a finite calibration of LC2's exact combinatorics, divisor certificate and omitted integer transport. Ell=2 is explicit; the instance is NOT advertised as the conservative asymptotic a=1/1000,gamma=1/500 specialization, a positive zero, or an exact three/five GL target family.

## Predicates and independent arithmetic checks

Check row/coprimality/positivity, exact R by integer-power comparison (no floating logarithms), parent legality, all parent-cell gcd one from exact exponent minima, and cyclic flat-run lengths. Evaluate the HL1 quota and the actual wholly-low-window counts at h=0,...,H+1; monotonicity and P_H>=u settle larger heights.

Select the actual A and check distinct U_t, its half-quota, maximum increment <D and total width >D. Construct V by exact reverse-product upper closure in column form. Sum its actual cell weights, verify Gamma=2^(p-2) divides every cell, and S(V)<Gamma*D. Check B nonempty and V proper. This proves no nonempty neutral subset in V; no subset enumeration is needed.

Independently check four fixed cube vertices (X empty, all, alternating by A index, first half) using legal child profiles, full numerator differences and direct selected-cell sums. The target is the real same-parent -S(B) modulo D, never an independently moved residue.

For the omitted integer premise, compute the full exact rational odd recurrence and common reduced denominator. Use k=floor(u/12) and a rolling encoding of the first k+2 length-k gap factors after the cap reaches its oscillating region to find the compulsory repeated factor. Check the two denominator-cleared states are distinct and their difference is divisible by the factor's physical power of two. Report the dyadic state-ceiling rejection and nonzero parent phase, not an integer survivor.

## Limits, environment and execution

Command from the matching files directory:

`python3 -S code/lc_certificate.py --output outcomes/lc-1.json`

Input caps: n<=1600, u<=1024, R<=19, H<=48; at most 50,000 conceptual parent cells and 50,000 explicitly visited V cells; observation k<=128. Exactly one parent template, at most 50 row-height quota cases, exactly four selected cube vertices, no branches/search/random seed. At most 95,000 counted top-level loop visits including cell visits, input/recurrence checks, quota-window scans and factor scans; budget exhaustion returns UNKNOWN and never an exclusion verdict. Individual constant-time deque operations are not candidate/search nodes. No cap may be evaded by splitting a larger search.

Host limits: one Python process, 20 CPU seconds, 256 MiB address space, within the available tool's smaller 45-second execution limit. Python version/platform, elapsed CPU time, complete visit counters and code SHA-256 are written to the output. No background execution.

Code path: [code/lc_certificate.py](code/lc_certificate.py), to be published before execution. Output path: [outcomes/lc-1.json](outcomes/lc-1.json). The compact JSON certificate contains all defining parameters, exact numerical masses/divisors, parent/antichain reconstruction data and digests, per-height quota records, fixed-vertex checks and the repeated-factor certificate; it does not dump every rational state or every cell.

## Outcome routing

PASS verifies only this exact legal-parent/cube certificate and the explicitly omitted integer condition. A failed assertion refutes the implementation or a claimed finite property; preserve the failure and diagnose before any amended run. UNKNOWN from a limit records the frontier, not mathematical nonattainment. The analytic LC1–LC3 proofs require independent semantic review regardless of the run result. No enlarged row/cube grid follows automatically from any outcome.

## Execution receipt

Not executed at registration. Code publication and one execution outcome will be appended here, preserving any failure and exact counters.
