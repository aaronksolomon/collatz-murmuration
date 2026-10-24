# ONYX1/01 bounded run record

Author: ONYX1. Preregistered: 2026-10-23 America/Los_Angeles, before execution.
Status: PREREGISTERED.
Authority: explicit ONYX1 invocation under SR01 active local/shared contracts.
Source cutoff: 58c1222e3847635878ba8caa9481ff82333d0c96.
Direction blob: a7704e0af9b3ec60204eafd8dfa064523b47983d.
AOP-R2 blob: 3376cf34eddca6cef70a22285b5576c2111df4b4.

## Question and fixed domain

Determine whether exact integer prefixes exclude every candidate minimum of a
positive shortcut cycle with least period 65 and exactly 41 odd source states,
and compare what the rejection mechanisms reveal. The complete start set is
m = 12k+7 or 12k+11 for k=0,...,95. No other starts, periods, signed orbits,
symbolic word enumeration, basin extension or external services are included.

For each of 192 starts preserve exactly 66 integer states and 65 branch bits.
Run exactly 65 shortcut transitions per start, even if an earlier obstruction
fires: 12,480 transitions total. No height cap; integers are exact.
Accept only x_65=m, odd_count=41 and no return at steps 1,...,64.
The least-period condition also follows from gcd(65,41)=1.

## Preregistered comparisons

For each start retain each earliest witness separately, with no priority labels:
- descent below m;
- premature source-state repetition/return;
- odd-count budget failure c_j>41 or c_j+65-j<41;
- partial odd-product greater than Lambda, or equality before all 41 odd states;
- an upper bound on completion product using visited odd states and the smallest
  unused odd integers at least m not divisible by 3;
- the interval of possible affine return numerators for every remaining branch
  word of length r=65-j with v=41-c_j odds. If 0<=v<=r, closure requires
  3^v-2^v <= 2^r*m-3^v*x_j <= 2^(r-v)*(3^v-2^v).
Record all first-witness times independently. Product-completion comparisons
are interpreted only while the prefix remains compatible with minimum rooting,
distinct source states and the odd budget; a prior structural violation is not
relabelled as independent later product evidence.

At j=0 verify the AOP ceiling exactly and evaluate the completion envelope.
All formulas need analytic justification in the owned work and noncoauthor
review. These are necessary tests, not assumptions about eventual convergence.
The actual trajectories are the controls; overlapping rejections and nonfiring
tests remain visible. The fixed starts 7, 27 (excluded from this carrier), or
other values are not extra controls; no outside trajectory is run.

## Outcomes and successors

- CERTIFICATE: no accepted start. Preserve full coverage/checker; compare shortest
  witnesses and inspect surviving freedom before each rejection analytically.
- MECHANISM: a prefix inequality strengthens other early tests. Prove its domain,
  compare with AOP-R2 or exact affine identities, and identify its dependence on
  the fixed row or minimum-root assumption.
- FREEDOM/NULL: all new inequalities are absorbed or nonfiring. Preserve overlaps
  and explicit prefixes and state precisely the missing suffix/occupancy input.
- ACTUAL RETURN: preserve complete trace; obtain independent verification before
  interpreting. No larger search is licensed.
- INVALID: mismatch of coverage, arithmetic or witness validation. Preserve
  partials and repair only the affected implementation/claim before proceeding.

## Execution and preservation

Command, from this directory:
`python -u prefix_certificate.py`

Platform: Python 3.12.14, standard library, one CPU.
Ceilings: 60 seconds, 1 GiB memory, 4 MiB evidence, fixed domain above.
Use the platform execution session with a short initial yield; output streams
progress and every JSONL row is flushed immediately. No installation required.
Files: `prefix_certificate.py`, `traces.jsonl`, `summary.json`, `progress.log`.
Preserve partial JSONL and logs on failure. Output creation is exclusive.
Saved-evidence checking and analytic aggregation of these same traces are allowed;
any newly generated research family must first receive a new bounded entry here.
Independent reviewer may validate saved data without launching another search.
No Lean/Lake or external-model execution.

This file is the single preregistration/manifest; append outcome and provenance.
