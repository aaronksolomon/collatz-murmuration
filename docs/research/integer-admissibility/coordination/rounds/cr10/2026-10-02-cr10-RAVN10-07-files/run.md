# RAVN10 LC-1 — one exact natural-offset construction certificate

Registered 2026-10-02 13:58:43 -0700 before mathematical execution (verified Git commit time; corrected from the approximate original header). Owner RAVN10, active wave2/r1 within CR10 r2 portable authority. One process, standard library only, no network/dependencies/paid services/external dispatch. This is not a central experiment or a rerun of the GL grid.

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

Code path: [code/lc_certificate.py](code/lc_certificate.py), published before execution. Output path: [outcomes/lc-1.json](outcomes/lc-1.json). The compact JSON certificate contains all defining parameters, exact numerical masses/divisors, parent/antichain reconstruction data and digests, per-height quota records, fixed-vertex checks and the repeated-factor certificate; it does not dump every rational state or every cell.

## Outcome routing

PASS verifies only this exact legal-parent/cube certificate and the explicitly omitted integer condition. A failed assertion refutes the implementation or a claimed finite property; preserve the failure and diagnose before any amended run. UNKNOWN from a limit records the frontier, not mathematical nonattainment. The analytic LC1–LC3 proofs require independent semantic review regardless of the run result. No enlarged row/cube grid follows automatically from any outcome.

## Execution receipt — 2026-10-02 14:03 -0700

**PASS, one execution, no failure/retry or limit termination.** Registration commit `e9b8f15a31bda068abf8742239d76da25908f3c9` is dated 13:58:43 -0700. The original header's 14:05 estimate was inaccurate and is corrected above; registration preceded code publication and the actual run. Code was published at `55bec0735670e8f549e8719c4ff88903c4fa8915`; Git blob `826e7e3a8625ae3d1209ea95c5f5e58691fa4771` matched the local bytes before execution. Code SHA-256: `f79b433d94bf942ef27a52ef9a105a780f8a8a5bcbb2c6d0bdef912ee90c42ae`.

The runtime output completed at 14:01:06 -0700 (local file timestamp). Python 3.13.5, Linux x86_64, elapsed CPU 0.123289631 seconds. Total counted visits **93,520** under the 95,000 cap: 32,008 upper-closure cells, 37,121 sliding-window vertices across 36 quota cases, 1,001 rational odd transitions, four fixed cube vertices, and the remaining exact construction/legality/numerator/factor checks listed in the certificate. The complete parent has 33,552 conceptual cells. No subsets or alternative parents were searched.

Exact results: R=12,H=34,ell=2; p=32,q=969; A has 549 cells versus tau_ell=997, satisfying the full half-quota. Parent cell gcd is one and its longest cyclic constant-height run has two vertices. Every tested numerical HL1 quota and its actual low-window count passes; the finite P_H>=u monotonicity gate covers all larger heights. This finite row is not the asymptotic small-gamma example, and its quotas happen to be nonfiring; that limitation is not concealed.

The interval contains 2^549 proper nonempty filter vertices. Its exact masses satisfy

- 29D < S(A) < 30D;
- 60D < S(B) < 61D;
- 90D < S(V) < 91D;
- every increment is below D (maximum about 0.074606D).

Thus its mass range contains exactly 30 positive determinant multiples. Every V-cell is divisible by the certified Gamma=2^30 (the exact common cell gcd is 2^31), and S(V)<91D<Gamma*D. Consequently NONE of the 2^549 vertices is neutral, without enumerating them. Four fixed vertices additionally passed independent numerator/cell-mass comparison.

The repeated-factor certificate uses k=83 odd transitions, starts 60 and 101, and physical length 132. Their rational states satisfy the ordinary envelope below 2^47 but their denominator-cleared difference is a nonzero multiple of 2^132. The parent cofactor equals D>1. This is the explicit inherited integer-transport rejection, not a positive-zero or full-prior survivor.

Output publication: commit `3360b2bf58ac05853caa1ef0a7c9e39696b2c831`, Git blob `b17c295d9352c8a94d078cb327f8b4f77e6d1051`, read back and matched to the compact certificate bytes. The published JSON is an exact compact certificate extracted from the runtime JSON: it omits reconstructible parent/antichain arrays and duplicate fixed-vertex masses, keeps their digests and the exact numerical fields, and stores the full quota table compactly. No numerical field is rounded or altered. The checker regenerates the complete data from the published fixed input.

Full runtime output is local-only at `/mnt/data/ravn10-resume/lc-1/outcomes/lc-1.json`, 33,909 bytes, SHA-256 `ae1ce983a1901383f10b675776dda3e215e01cc210281b0efe8dd461900e46b5`. Its absence as a second large repository JSON does not hide an extra experiment; the exact compact certificate and self-contained checker are the portable evidence. Computation remains candidate evidence pending independent source/evidence review. No job continues after this receipt.
