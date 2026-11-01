# AGATE2/04 fixed-family closest-return check — preregistration

Owner/date: AGATE2, 2026-11-01 America/Los_Angeles. Authority: actual maintainer resume and SR02 direction02. This file is published **before execution**. Analytic source: AGATE2/04 CNR3/CNR4, initial commit `7d5305821285488612ce26779f5677b58896b2dd`. It does not purport to computationally verify the Laurent-based universal CNR2 theorem.

## Exact question and fixed population

Check the all-time and first-descent closest-return formulas, native path, earliest minimizing time, peak and exhaustion status for exactly these starts:

- For each integer r in {2,3,4,5,6}, and multiplier s in {1,2}, take k=s*2*3^(r-1), t=(2^k-1)/3^r and X=1+4^r*t. There are exactly ten such starts. No sorting/filtering by observed precision, random selection or search is permitted.
- One formulation control X=7, whose supplied analytic whole orbit is recorded in CNR3.

Expected family claims: all ten full orbits reach 1 and repeat 2; true closest error (X+7)/8 at earliest time 3 with two odd sources; first-descent time 2 and excursion error (X-1)/4; peak (3X+1)/2 at time 1; first time at 1 equals 2r+k. The X=7 control has first descent at time7, excursion error2, all-time closest error1 at time8, and peak26.

## Command, resources, censoring and preservation

Use only Python standard library, isolated startup:

`python -I -S verify_closest_benchmark.py --output-dir output`

Limits: 11 starts, at most 1100 native transitions per start, 10000 transitions overall, integer bit length at most2048, 10 seconds wall/CPU time and 256MiB address-space limit. No multiprocessing, package installation, external model, Lean/Lake or paid job. Do not expand any bound after an adverse result. A launch/runtime defect may be corrected once at the same mathematical population and limits, with both versions/logs preserved and the correction disclosed.

At every actual transition record the exact integer state until the **first repeated state**, not merely first descent. For these supplied positive paths a repeated state exhausts every future distinct state. Distinguish returning to X from entering a different cycle. If any resource or bit limit fires, retain that partial path and mark it **CENSORED**; its finite minimum gives only an upper bound on E_* and a lower bound on positive Q_*. Do not label a censored path all-time.

Preserve all states (decimal strings), input parameters, endpoint residual, earliest closest time, number of odd sources to that time, exact row ratio 2^n/3^a, first descent, excursion closest error, peak and earliest peak time, first1 time, repeated state/time, actual update counts and status. Rounded logarithmic H/P/Q values are secondary displays only; exact integer distances and powers are authoritative. Preserve code SHA-256, source/input specification, per-case JSON records, streamed events, compact summary and final receipt. All paths/code/outputs will be attached and the compact receipt and checker published in the owned repository directory.

## Adverse and null outcomes

A formula mismatch is a failed claim, not a reason to replace the start. Stop and preserve the offending actual path; diagnose before further claims. An exact return to X is recorded explicitly even though the source family predicts none. If all claims pass, the result is only fixed-control support for CNR4's separate analytic universal proof. It supplies no evidence that uniform all-start all-time Q->0 is true, no counterfamily with Q bounded away from zero, and no calibration-row cycle exclusion.

Outcome is pending at publication. No native computation has yet run in this AGATE2 invocation.
