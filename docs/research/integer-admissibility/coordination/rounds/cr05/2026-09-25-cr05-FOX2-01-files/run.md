# FOX2 CR-05 /01 — bounded weighted-language audit

Owner: FOX2; parent [FOX2/01](../2026-09-25-cr05-FOX2-01-work.md).  
Preregistered after analytic partial `307f39a3f4be1e6a210bcb489a8438bdf0e4b0f0`, before research execution.  
Status: completed; original registration retained below and outcomes appended.  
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

The initial publication said: Pending. No research execution at this publication.

### Completed single execution

Registration commit: `44dff3560f586bcd3b9eb1d4c9602626df4b828e`. Executed with Python 3.13.5, assertions enabled, in the local mirror `/mnt/data/fox2_cr05/`. Elapsed wall time reported by the checker: 1.533312049 seconds. No failed invocation, domain enlargement, replacement control or repeated run.

* Binary-word audit: 131070 words; all 16 complete polynomials in the short-pair count agree with the independent renewal convolution.
* Exact constants: F=2952/3125, G=1196095/2768<512. All tested coefficient bounds hold.
* Cyclic binary audit: 8188 words, 81924 word/horizon pairs, 917496 overlapping windows; exact incidence equality throughout.
* Mixed-height audit: 3267 candidates, 1353 upward-step-legal cyclic words, 48198 windows, 29151 eligible unit-slab windows; the subset incidence inequality holds throughout.
* Three fixed geometric controls are legal and have S=0 and no five-gap motif. Their rise counts are 4, 35 and 1824. No global-screen or integer-admission test was performed, and all are explicitly marked `full_R1_survivor=false`.

Zero discrepancies. The implementation also used the Python standard-library `collections.Counter` for integer histograms and `sys` for two stderr checkpoints; these were omitted from the registration's module list. No dependency, mathematical domain or resource expansion resulted. Executed bytes are retained unchanged rather than silently editing that discrepancy away.

[Exact executed code](code/weighted_gap_audit.py), published at `e51fba2d04486092c2fadcbc47ef2c08b9711672`: SHA-256 `532dfcabb4123c3fa8e99bb37f22197b7da822e4d8104d1cdf81ef84bfe1374e`, Git blob `3fbdb86629032764c2bc08efa73a5a675cc6e4c0`.

[Complete output](data/weighted-gap-audit.json), published at `c33c273293dd1e6a5ff4fc90ff19c43bf0b527e1`: Git blob `5f0ac6970e0ee9583a879cdb29719c25b16ca667`. Both GitHub blob SHAs were fetched after publication and match the SHA-1 Git blob hashes of the actual local executed code and output bytes.

The proof's unbounded parameter claims remain analytic. RABT3's separate semantic review of W1–W3 is recorded in its own contribution; the numerical audit does not self-certify that review or any later mixed-height extension.
