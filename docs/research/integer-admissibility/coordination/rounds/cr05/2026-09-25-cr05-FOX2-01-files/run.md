# FOX2 CR-05 /01 — bounded weighted-language audit

Owner: FOX2; parent [FOX2/01](../2026-09-25-cr05-FOX2-01-work.md).  
Preregistered after analytic partial `307f39a3f4be1e6a210bcb489a8438bdf0e4b0f0`, before research execution.  
Status: preregistered; execution outcomes pending.  
Authority: explicit CR-05 invocation and coordination AGENTS' bounded-code permission.

## Domain and predicates

One standard-library Python invocation, without dependency installation, external services, root search, LP optimization or expanded census.

1. For every binary height word on q+1 sites, q=0,...,15, count the number s of consecutive rise pairs at distance 2,3,4,5. Compare the complete integer histogram in s against an independently generated renewal convolution from W1-GF, not merely its value at one weight. At most 131070 words.
2. Evaluate the generating-function constants exactly at z=3/5, t=1/8 using Fraction. Check F=2952/3125, G=1196095/2768<512 and the coefficient bound at all q in the preceding range. Report the elementary asymptotic density constant numerically for illustration only; no floating-point decision supports a theorem.
3. For all cyclic binary words of lengths 2 through 12 and every 1<=q<u, directly sum the contained short-rise-pair counts over all temporal q-windows and compare with sum_d (q-d)_+ S_d. Preserve cyclic seam and two-rise boundary cases. At most 8188 cyclic words.
4. For all cyclic ternary words of lengths 3 through 7, restrict to cyclic steps with upward increment at most one. For each q<u, select windows of height range at most one; check that their normalized binary short-pair counts are bounded by the same complete-record incidence sum, using only equal-base consecutive rises. At most 3267 words before filtering. This checks the mixed-height and subset-of-starts boundary; it does not certify R1 admission.
5. Construct one fixed height-one greedy long-gap profile on each row (65,41), (485,306), (24727,15601): select the first available mechanical rise at or after 1, then at or after eight edges beyond the preceding rise, stopping at u-10. Use high plateaus of length two. Check core arithmetic, profile legality, exact zero short count S, and absence of the certified five-gap motif containing a gap seven. Retain any failure. These are geometric countercontrols only; no global-screen, integer-root or full R1 success is claimed. No replacement rows or parameters are allowed.

## Execution and resource contract

Command, from a local mirror of this owned files directory:

`python code/weighted_gap_audit.py > data/weighted-gap-audit.json`

Python 3 standard library; fractions, itertools, math, json, hashlib, platform, time and pathlib only. One invocation; timeout at most 45 seconds; no unbounded searches. Code must reject optimized execution with assertions disabled. Report environment, source SHA-256, phase counters, exact constants, any failures, and `full_R1_survivor=false`. The complete output and exact executed code will be published here.

The infinite-parameter theorem is analytic. This bounded audit checks combinatorial identities and scope controls; it is neither independent mathematical review nor proof of an empirical extrapolation. No inherited RR-R50 certificate is replayed.

## Outcomes

Pending. No research execution at this publication.
